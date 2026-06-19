"""FastAPI + WebSocket 실시간 모니터링 서버"""
import asyncio
import time
import os
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from system_monitor import SystemMonitor
from iot_simulator import IoTSimulator

app = FastAPI(title="Embedded Linux + IoT Monitor")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

system = SystemMonitor()
iot = IoTSimulator()

FRONTEND_DIR = os.path.join(os.path.dirname(__file__), "..", "frontend")

@app.get("/")
async def root():
    return FileResponse(os.path.join(FRONTEND_DIR, "index.html"))

@app.get("/api/health")
async def health():
    return {"status": "ok", "service": "embedded-monitor"}

@app.get("/api/snapshot")
async def snapshot():
    return {
        "timestamp": time.time(),
        "system": system.get_all(),
        "iot": iot.get_all(),
    }

@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()
    print("[ws] client connected")
    try:
        while True:
            payload = {
                "timestamp": time.time(),
                "system": system.get_all(),
                "iot": iot.get_all(),
            }
            await ws.send_json(payload)
            await asyncio.sleep(1)
    except WebSocketDisconnect:
        print("[ws] client disconnected")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
