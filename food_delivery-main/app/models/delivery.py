from sqlalchemy import Column, Integer, String, Boolean
from app.database import Base

class DeliveryPartner(Base):
    __tablename__ = "delivery_partners"
    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    is_available = Column(Boolean, default=True)
