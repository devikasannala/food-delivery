from fastapi import APIRouter, HTTPException, Request, Depends
from fastapi.security import OAuth2PasswordRequestForm
from app.database import SessionLocal
from app.models.user import User, Role
from jose import jwt
from app.core.security import create_access_token, SECRET_KEY, ALGORITHM
from app.core.security import hash_password

from app.core.security import (
    verify_password,
    create_access_token,
    create_refresh_token
)
from app.main import limiter
router = APIRouter(prefix="/auth", tags=["Auth"])
@router.post("/register")
def register(
    name: str,
    email: str,
    password: str,
    role: Role  # USER / RESTAURANT / DELIVERY
):
    db = SessionLocal()

    # ❌ prevent duplicate users
    if db.query(User).filter_by(email=email).first():
        raise HTTPException(status_code=400, detail="Email already registered")

    user = User(
        name=name,
        email=email,
        password_hash=hash_password(password),
        role=role
    )
    db.add(user)
    db.commit()
    return {"message": "User registered successfully"}

@router.post("/login")
#@limiter.limit("50/minute")
def login(
    request: Request,
    form_data: OAuth2PasswordRequestForm = Depends()
):
    db = SessionLocal()

    # Swagger sends "username", not "email"
    user = db.query(User).filter_by(email=form_data.username).first()

    if not user or not verify_password(
        form_data.password, user.password_hash
    ):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    return {
    "access_token": create_access_token({
        "sub": user.email,
        "role": user.role.value
    }),
    "refresh_token": create_refresh_token({
        "sub": user.email,
        "role": user.role.value
    }),
    "token_type": "bearer"
}


@router.post("/refresh")
def refresh_token(refresh_token: str):
    payload = jwt.decode(refresh_token, SECRET_KEY, algorithms=[ALGORITHM])
    return {
        "access_token": create_access_token({"sub": payload["sub"]})
    }
