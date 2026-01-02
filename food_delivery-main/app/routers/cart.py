from fastapi import APIRouter
from app.database import SessionLocal
from app.models.cart import Cart, CartItem

router = APIRouter(prefix="/cart")

@router.post("/")
def add(user_id: int, menu_item_id: int, qty: int):
    db = SessionLocal()
    cart = db.query(Cart).filter_by(user_id=user_id).first()
    if not cart:
        cart = Cart(user_id=user_id)
        db.add(cart)
        db.commit()
    item = CartItem(cart_id=cart.id, menu_item_id=menu_item_id, quantity=qty)
    db.add(item)
    db.commit()
    return {"msg": "added"}
