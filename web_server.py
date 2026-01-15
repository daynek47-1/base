from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
import json
import uvicorn
import asyncio
from shared_state import st

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class CM:
    def __init__(self):
        self.ac = []

    async def connect(self, ws: WebSocket):
        await ws.accept()
        self.ac.append(ws)

    def disconnect(self, ws: WebSocket):
        self.ac.remove(ws)

    async def broadcast(self, m: str):
        for c in self.ac:
            await c.send_text(m)

m = CM()

@app.websocket("/ws")
async def ws_ep(ws: WebSocket):
    await m.connect(ws)
    try:
        while True:
            await ws.receive_text()
    except WebSocketDisconnect:
        m.disconnect(ws)

@app.post("/update")
async def ud(d: dict):
    d['is_paused'] = st.ip
    d['is_stopped'] = st.ist
    await m.broadcast(json.dumps(d))
    return {"status": "ok"}

@app.post("/api/control/pause")
async def p_sys():
    st.p()
    return {"status": "paused"}

@app.post("/api/control/resume")
async def r_sys():
    st.r()
    return {"status": "running"}

@app.post("/api/control/stop")
async def s_sys():
    st.s()
    return {"status": "stopping"}

@app.get("/api/control/status")
async def g_stat():
    return {
        "is_paused": st.ip,
        "is_stopped": st.ist
    }

@app.get("/api/config")
async def g_cfg():
    import configparser
    c = configparser.ConfigParser()
    c.read('in/config.ini')
    return {s: dict(c.items(s)) for s in c.sections()}

@app.post("/api/config")
async def u_cfg(nc: dict):
    import configparser
    c = configparser.ConfigParser()
    c.read('in/config.ini')
    for s, v in nc.items():
        if not c.has_section(s):
            c.add_section(s)
        for k, val in v.items():
            c.set(s, k, str(val))
    with open('in/config.ini', 'w') as f:
        c.write(f)
    return {"status": "updated"}

@app.get("/")
async def get():
    with open("templates/index.html", "r") as f:
        return HTMLResponse(f.read())

def start_server():
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="error")