from fastapi import APIRouter, WebSocket
from app.database import SessionLocal
from app.models.order import Order
import asyncio

router = APIRouter()

@router.websocket("/ws/orders/{order_id}")
async def order_status_ws(ws: WebSocket, order_id: int):
    await ws.accept()
    db = SessionLocal()

    while True:
        order = db.query(Order).get(order_id)
        if not order:
            await ws.send_json({"error": "Order not found"})
            break

        await ws.send_json({
            "order_id": order.id,
            "status": order.status
        })

        await asyncio.sleep(2)
