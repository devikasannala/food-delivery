from sqlalchemy import Column, Integer, String, Float, ForeignKey
from app.database import Base

class Restaurant(Base):
    __tablename__ = "restaurants"

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    location = Column(String(100))
    rating = Column(Float, default=0)

    # 🔐 OWNER
    owner_id = Column(Integer, ForeignKey("users.id"))
