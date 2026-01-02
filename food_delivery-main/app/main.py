from fastapi import FastAPI
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.middleware import SlowAPIMiddleware
from slowapi.errors import RateLimitExceeded
from fastapi.responses import JSONResponse
from fastapi import Request

# ✅ IMPORTANT: create limiter here
limiter = Limiter(key_func=get_remote_address)

app = FastAPI(
    title="Food Delivery API",
    version="1.0.0"
)

# ✅ attach limiter
app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)

@app.exception_handler(RateLimitExceeded)
async def rate_limit_handler(request: Request, exc: RateLimitExceeded):
    return JSONResponse(
        status_code=429,
        content={"detail": "Too many requests"}
    )

from app.routers.delivery import router as delivery_router
from app.routers.auth import router as auth_router
from app.routers.restaurant import router as restaurant_router
from app.routers.menu import router as menu_router
from app.routers.cart import router as cart_router
from app.routers.order import router as order_router
from app.routers.rating import router as rating_router
from app.routers.analytics import router as analytics_router
from app.routers.websocket import router as ws_router
from app.routers.realtime import router as realtime_router

app.include_router(ws_router)
app.include_router(auth_router)
app.include_router(restaurant_router)
app.include_router(menu_router)
app.include_router(cart_router)
app.include_router(order_router)
app.include_router(delivery_router)
app.include_router(rating_router)
app.include_router(realtime_router)
app.include_router(analytics_router)
