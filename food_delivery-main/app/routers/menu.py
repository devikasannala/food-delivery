from fastapi import APIRouter, Depends, HTTPException
from app.database import SessionLocal
from app.models.menu import MenuItem
from app.models.restaurant import Restaurant
from app.core.deps import role_required
from app.models.user import Role, User

router = APIRouter(prefix="/menu", tags=["Menu"])

@router.post("/")
def add_menu_item(
    restaurant_id: int,
    name: str,
    price: float,
    user: User = Depends(role_required(Role.RESTAURANT))
):
    db = SessionLocal()

    restaurant = db.query(Restaurant).get(restaurant_id)
    if restaurant.owner_id != user.id:
        raise HTTPException(403, "Not your restaurant")

    item = MenuItem(
        restaurant_id=restaurant_id,
        name=name,
        price=price
    )
    db.add(item)
    db.commit()
    return item


@router.put("/{menu_id}")
def update_menu_item(
    menu_id: int,
    price: float,
    is_available: bool,
    user: User = Depends(role_required(Role.RESTAURANT))
):
    db = SessionLocal()

    item = db.query(MenuItem).get(menu_id)
    restaurant = db.query(Restaurant).get(item.restaurant_id)

    if restaurant.owner_id != user.id:
        raise HTTPException(403, "Not your restaurant")

    item.price = price
    item.is_available = is_available
    db.commit()
    return item
