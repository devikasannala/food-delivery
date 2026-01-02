from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.database import Base

class Order(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    restaurant_id = Column(Integer)
    delivery_partner_id = Column(Integer, nullable=True)
    status = Column(String(30), default="PLACED")
    created_at = Column(DateTime, default=datetime.utcnow)
    delivered_at = Column(DateTime, nullable=True)
