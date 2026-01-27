from fastapi import FastAPI, WebSocket, WebSocketDisconnect, HTTPException, status
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Dict, Optional
import json
import uvicorn
import asyncio
import os
import config as config_module
from shared_state import state as system_state

# --- Models ---

class ScraperSettings(BaseModel):
    min_delay: Optional[float] = Field(None, ge=0, le=3600)
    max_delay: Optional[float] = Field(None, ge=0, le=3600)
    abuseipdb_key: Optional[str] = None
    default_max_withdraw: Optional[float] = Field(None, ge=0)

class ConfigUpdate(BaseModel):
    SETTINGS: Optional[ScraperSettings] = None

# --- Configuration ---

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Connection Management ---

class ConnectionManager:
    """Manages active WebSocket connections for the dashboard."""
    def __init__(self):
        self.active_connections = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)

    async def broadcast(self, message: str):
        for connection in self.active_connections:
            try:
                await connection.send_text(message)
            except:
                pass

manager = ConnectionManager()

# --- Endpoints ---

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """Public WebSocket endpoint for real-time data."""
    await manager.connect(websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)

@app.post("/update")
async def update_dashboard_data(data: dict):
    """Internal endpoint for pushing real-time updates."""
    data['is_paused'] = system_state.is_paused
    data['is_stopped'] = system_state.is_stopped
    await manager.broadcast(json.dumps(data))
    return {"status": "ok"}

@app.post("/api/control/pause")
async def pause_scraper():
    system_state.pause()
    return {"status": "paused"}

@app.post("/api/control/resume")
async def resume_scraper():
    system_state.resume()
    return {"status": "running"}

@app.post("/api/control/stop")
async def stop_scraper():
    system_state.stop()
    return {"status": "stopping"}

@app.get("/api/control/status")
async def get_system_status():
    return {
        "is_paused": system_state.is_paused,
        "is_stopped": system_state.is_stopped
    }

@app.get("/api/config")
async def get_current_config():
    import configparser
    cp = configparser.ConfigParser()
    cp.read('in/config.ini')
    return {section: dict(cp.items(section)) for section in cp.sections()}

@app.post("/api/config")
async def update_config(new_config: ConfigUpdate):
    """Updates config.ini with validated settings."""
    import configparser
    cp = configparser.ConfigParser()
    cp.read('in/config.ini')
    
    if new_config.SETTINGS:
        if not cp.has_section('SETTINGS'):
            cp.add_section('SETTINGS')
        
        updates = new_config.SETTINGS.dict(exclude_unset=True)
        for key, value in updates.items():
            cp.set('SETTINGS', key, str(value))
            
    with open('in/config.ini', 'w', encoding='utf-8') as f:
        cp.write(f)
        
    return {"status": "updated"}

@app.get("/")
async def get_dashboard():
    with open("templates/index.html", "r") as f:
        return HTMLResponse(f.read())

def start_server():
    print(f"[*] Dashboard active at: http://127.0.0.1:8000 (No Authentication Required)")
    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="error")
