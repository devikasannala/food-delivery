from app.database import Base, engine
from app.models import user, restaurant, menu, cart, order, delivery, rating

Base.metadata.create_all(bind=engine)
