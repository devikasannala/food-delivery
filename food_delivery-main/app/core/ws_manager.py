from fastapi import WebSocket
from typing import Dict, List

class ConnectionManager:
    def __init__(self):
        self.active_connections: Dict[int, List[WebSocket]] = {}

    async def connect(self, order_id: int, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.setdefault(order_id, []).append(websocket)

    def disconnect(self, order_id: int, websocket: WebSocket):
        self.active_connections[order_id].remove(websocket)
        if not self.active_connections[order_id]:
            del self.active_connections[order_id]

    async def broadcast(self, order_id: int, message: dict):
        for ws in self.active_connections.get(order_id, []):
            await ws.send_json(message)


manager = ConnectionManager()
