from sqlalchemy import Column, Integer, String
from app.database import Base

class Rating(Base):
    __tablename__ = "ratings"
    id = Column(Integer, primary_key=True)
    order_id = Column(Integer)
    rating = Column(Integer)
    review = Column(String(255))
