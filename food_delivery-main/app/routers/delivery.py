from fastapi import APIRouter
from app.database import SessionLocal
from app.models.delivery import DeliveryPartner

router = APIRouter(prefix="/delivery", tags=["Delivery"])

@router.post("/")
def add_delivery_partner(name: str):
    db = SessionLocal()
    partner = DeliveryPartner(
        name=name,
        is_available=True
    )
    db.add(partner)
    db.commit()
    return partner
