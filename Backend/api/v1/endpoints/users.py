# /api/api/v1/endpoints/users.py

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from core.database import get_db
from models.user import User
from core.security import hash_password, verify_password
from sqlalchemy.exc import IntegrityError
from schemas.user import UserCreate, UserLogin


router = APIRouter()

@router.post("/register", tags=["Users"])
def register_user(user: UserCreate, db: Session = Depends(get_db)):
    try:
        hashed_pwd = hash_password(user.password)
        db_user = User(username=user.username, email=user.email, hashed_password=hashed_pwd)
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return {"msg": "✅ User registered successfully", "user_id": db_user.id}
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="User already exists.")

@router.post("/login", tags=["Users"])
def login_user(credentials: UserLogin, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.username == credentials.username).first()
    if not db_user or not verify_password(credentials.password, db_user.hashed_password):
        raise HTTPException(status_code=401, detail="❌ Invalid credentials")
    return {"msg": "✅ Login successful", "user_id": db_user.id}
