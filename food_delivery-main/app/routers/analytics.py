from fastapi import APIRouter
from sqlalchemy import text
from app.database import SessionLocal

router = APIRouter(prefix="/analytics", tags=["Analytics"])

# ✅ AVG DELIVERY TIME
@router.get("/avg-delivery-time")
def avg_delivery_time():
    db = SessionLocal()
    try:
        result = db.execute(
            text("""
                SELECT AVG(
                    TIMESTAMPDIFF(MINUTE, created_at, delivered_at)
                ) AS avg_minutes
                FROM orders
                WHERE delivered_at IS NOT NULL
            """)
        ).scalar()

        return {
            "avg_delivery_time_minutes": round(result, 2) if result else 0
        }
    finally:
        db.close()


# ✅ PEAK ORDER HOURS
@router.get("/peak-hours")
def peak_hours():
    db = SessionLocal()
    try:
        rows = db.execute(
            text("""
                SELECT HOUR(created_at) AS hour, COUNT(*) AS orders
                FROM orders
                GROUP BY hour
                ORDER BY orders DESC
            """)
        ).fetchall()

        return [
            {"hour": row.hour, "orders": row.orders}
            for row in rows
        ]
    finally:
        db.close()


# ✅ BEST RESTAURANTS
@router.get("/best-restaurants")
def best_restaurants():
    db = SessionLocal()
    try:
        rows = db.execute(
            text("""
                SELECT r.name AS restaurant,
                       AVG(rt.rating) AS avg_rating
                FROM restaurants r
                JOIN orders o ON r.id = o.restaurant_id
                JOIN ratings rt ON o.id = rt.order_id
                GROUP BY r.id
                ORDER BY avg_rating DESC
                LIMIT 10
            """)
        ).fetchall()

        return [
            {
                "restaurant": row.restaurant,
                "avg_rating": round(row.avg_rating, 2)
            }
            for row in rows
        ]
    finally:
        db.close()
