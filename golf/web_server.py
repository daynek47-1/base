from fastapi import FastAPI,WebSocket,WebSocketDisconnect;from fastapi.responses import HTMLResponse;import json as j,uvicorn as u
a=FastAPI();W=[]
@a.websocket("/ws")
async def w(s:WebSocket):await s.accept();W.append(s)
 try:
  while 1:await s.receive_text()
 except:W.remove(s)
@a.post("/update")
async def p(d:dict):[await c.send_text(j.dumps(d))for c in W];return{"status":"ok"}
@a.get("/")
async def g():return HTMLResponse(open("templates/index.html").read())
def start_server():u.run(a,host="0.0.0.0",port=8000,log_level="error")
