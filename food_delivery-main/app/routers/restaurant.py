from fastapi import APIRouter, Depends
from app.database import SessionLocal
from app.models.restaurant import Restaurant
from app.models.menu import MenuItem
from app.core.deps import role_required
from app.models.user import Role, User

router = APIRouter(prefix="/restaurants", tags=["Restaurants"])

@router.post("/")
def create_restaurant(
    name: str,
    location: str,
    user: User = Depends(role_required(Role.RESTAURANT))
):
    db = SessionLocal()
    restaurant = Restaurant(
        name=name,
        location=location,
        owner_id=user.id
    )
    db.add(restaurant)
    db.commit()
    return restaurant

@router.get("/menus")
def get_restaurants_with_menus():
    db = SessionLocal()

    restaurants = db.query(Restaurant).all()
    result = []

    for r in restaurants:
        menus = db.query(MenuItem).filter(
            MenuItem.restaurant_id == r.id
        ).all()

        result.append({
            "id": r.id,
            "name": r.name,
            "location": r.location,
            "menus": [
                {
                    "id": m.id,
                    "name": m.name,
                    "price": m.price
                } for m in menus
            ]
        })

    db.close()
    return result