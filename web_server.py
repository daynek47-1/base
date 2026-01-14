from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
import json
import uvicorn
import asyncio
from shared_state import state

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ConnectionManager:
    def __init__(self):
        self.active_connections: list[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def broadcast(self, message: str):
        for connection in self.active_connections:
            await connection.send_text(message)

manager = ConnectionManager()

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)

@app.post("/update")
async def update_data(data: dict):
    # Inject current state into the update payload so the UI knows
    data['is_paused'] = state.is_paused
    data['is_stopped'] = state.is_stopped
    await manager.broadcast(json.dumps(data))
    return {"status": "ok"}

@app.post("/api/control/pause")
async def pause_system():
    state.pause()
    return {"status": "paused"}

@app.post("/api/control/resume")
async def resume_system():
    state.resume()
    return {"status": "running"}

@app.post("/api/control/stop")
async def stop_system():
    state.stop()
    return {"status": "stopping"}

@app.get("/api/control/status")
async def get_status():
    return {
        "is_paused": state.is_paused,
        "is_stopped": state.is_stopped
    }

@app.get("/api/config")
async def get_config():
    import configparser
    config = configparser.ConfigParser()
    config.read('in/config.ini')
    return {section: dict(config.items(section)) for section in config.sections()}

@app.post("/api/config")
async def update_config(new_config: dict):
    import configparser
    config = configparser.ConfigParser()
    config.read('in/config.ini')
    for section, values in new_config.items():
        if not config.has_section(section):
            config.add_section(section)
        for key, value in values.items():
            config.set(section, key, str(value))
    with open('in/config.ini', 'w') as f:
        config.write(f)
    return {"status": "updated"}

@app.get("/")
async def get():
    with open("templates/index.html", "r") as f:
        return HTMLResponse(f.read())

def start_server():
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="error")
