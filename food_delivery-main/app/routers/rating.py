from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy import func
from app.database import SessionLocal
from app.models.rating import Rating
from app.models.order import Order
from app.models.restaurant import Restaurant
from app.core.deps import get_current_user
from app.models.user import User

router = APIRouter(prefix="/ratings", tags=["Ratings"])

@router.post("/")
def rate_order(
    order_id: int,
    rating: int,
    review: str | None = None,
    user: User = Depends(get_current_user)
):
    if rating < 1 or rating > 5:
        raise HTTPException(400, "Rating must be between 1 and 5")

    db = SessionLocal()
    try:
        order = db.query(Order).get(order_id)
        if not order:
            raise HTTPException(404, "Order not found")

        if order.user_id != user.id:
            raise HTTPException(403, "Not your order")

        if order.status != "DELIVERED":
            raise HTTPException(400, "Order not delivered yet")

        # ❌ Prevent duplicate rating
        existing = db.query(Rating).filter_by(order_id=order_id).first()
        if existing:
            raise HTTPException(400, "Order already rated")

        # 1️⃣ Create rating
        new_rating = Rating(
            order_id=order_id,
            rating=rating,
            review=review
        )
        db.add(new_rating)
        db.commit()

        # 2️⃣ UPDATE RESTAURANT AVG RATING (EXPLICIT JOIN)
        avg_rating = (
            db.query(func.avg(Rating.rating))
            .select_from(Rating)
            .join(Order, Rating.order_id == Order.id)
            .filter(Order.restaurant_id == order.restaurant_id)
            .scalar()
        )

        restaurant = db.query(Restaurant).get(order.restaurant_id)
        restaurant.rating = round(avg_rating, 2)

        db.commit()

        return {
            "message": "Rating submitted",
            "restaurant_avg_rating": restaurant.rating
        }

    finally:
        db.close()
