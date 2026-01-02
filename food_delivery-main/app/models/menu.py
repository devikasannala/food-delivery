from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey
from app.database import Base

class MenuItem(Base):
    __tablename__ = "menu_items"
    id = Column(Integer, primary_key=True)
    restaurant_id = Column(Integer, ForeignKey("restaurants.id"))
    name = Column(String(100))
    price = Column(Float)
    is_available = Column(Boolean, default=True)
