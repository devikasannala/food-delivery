from fastapi import APIRouter, BackgroundTasks, HTTPException, Depends
from app.core.deps import role_required, Role
from datetime import datetime
from app.database import SessionLocal
from app.models.order import Order
from app.models.delivery import DeliveryPartner
from anyio import from_thread
from app.core.ws_manager import manager

router = APIRouter(prefix="/orders")



@router.post("/")
def place_order(
    user_id: int,
    restaurant_id: int,
    bg: BackgroundTasks
):
    db = SessionLocal()

    order = Order(
        user_id=user_id,
        restaurant_id=restaurant_id,
        status="PLACED"
    )

    db.add(order)
    db.commit()
    db.refresh(order)

    bg.add_task(assign_delivery_partner, order.id)

    return {
        "order_id": order.id,
        "message": "Order placed, assigning delivery partner"
    }


def assign_delivery_partner(order_id: int):
    db = SessionLocal()

    partner = (
        db.query(DeliveryPartner)
        .filter(DeliveryPartner.is_available == True)
        .first()
    )

    if not partner:
        print("❌ No delivery partner available")
        return

    order = db.query(Order).get(order_id)

    if not order:
        print("❌ Order not found")
        return

    order.delivery_partner_id = partner.id
    order.status = "ASSIGNED"
    partner.is_available = False   # 🔒 lock partner

    db.commit()
    print(f"✅ Assigned partner {partner.name} to order {order_id}")
    # 🔥 REAL-TIME PUSH
    # ✅ SAFE ASYNC CALL FROM THREAD
    from_thread.run(
        manager.broadcast,
        order_id,
        {
            "order_id": order.id,
            "status": "ASSIGNED",
            "delivery_partner": partner.name
        }
    )


@router.put("/{order_id}/deliver")
def mark_delivered(
    order_id: int,
    user=Depends(role_required(Role.DELIVERY))
):
    db = SessionLocal()

    order = db.query(Order).get(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    if order.status == "DELIVERED":
        raise HTTPException(status_code=400, detail="Already delivered")

    # 1️⃣ Update order
    order.status = "DELIVERED"
    order.delivered_at = datetime.utcnow()

    # 2️⃣ FREE DELIVERY PARTNER
    if order.delivery_partner_id:
        partner = db.query(DeliveryPartner).get(order.delivery_partner_id)
        if partner:
            partner.is_available = True  # 🔄 FREE AGAIN

    db.commit()

    # 3️⃣ REAL-TIME PUSH
    from_thread.run(
        manager.broadcast,
        order_id,
        {
            "order_id": order.id,
            "status": "DELIVERED",
            "delivery_partner_freed": True
        }
    )

    return {
        "message": "Order delivered & delivery partner freed",
        "order_id": order.id
    }
