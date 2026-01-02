from fastapi import WebSocket, APIRouter
from app.database import SessionLocal
from app.models.order import Order
import asyncio

router = APIRouter()

@router.websocket("/ws/orders/{order_id}")
async def order_status(ws: WebSocket, order_id: int):
    await ws.accept()
    db = SessionLocal()

    while True:
        order = db.query(Order).get(order_id)
        await ws.send_json({"status": order.status})
        await asyncio.sleep(3)
