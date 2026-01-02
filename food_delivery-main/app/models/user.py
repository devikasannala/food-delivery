import enum
from sqlalchemy import Column, Integer, String, Enum
from app.database import Base

class Role(str, enum.Enum):
    USER = "USER"
    RESTAURANT = "RESTAURANT"
    DELIVERY = "DELIVERY"

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    email = Column(String(100), unique=True)
    password_hash = Column(String(255))
    role = Column(Enum(Role))
