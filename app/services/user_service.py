from sqlalchemy.orm import Session
from app.database.connection import SessionLocal
from app.models.user import User
from app.schemas.user_schema import UserCreate, UserUpdate
from fastapi import HTTPException
import uuid
from datetime import datetime
from passlib.hash import scrypt

class UserService:

    def get_db(self) -> Session:
        return SessionLocal()

    # Create user
    def create_user(self, data: UserCreate):
        db = self.get_db()
        exists = db.query(User).filter(User.email == data.email).first()
        if exists:
            raise HTTPException(status_code=400, detail="Email already exists")

        new_user = User(
            uuid=str(uuid.uuid4()),
            username=data.username,
            email=data.email,
            password=scrypt.hash(data.password),
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user

    # List all users
    def get_users(self):
        db = self.get_db()
        return db.query(User).all()

    # Show user by UUID
    def get_user(self, user_uuid: str):
        db = self.get_db()
        user = db.query(User).filter(User.uuid == user_uuid).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user

    # Update user by UUID
    def update_user(self, user_uuid: str, data: UserUpdate):
        db = self.get_db()
        user = db.query(User).filter(User.uuid == user_uuid).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        user.username = data.username or user.username
        user.email = data.email or user.email
        user.updated_at = datetime.now()

        db.commit()
        db.refresh(user)
        return user

    # Delete user by UUID
    def delete_user(self, user_uuid: str):
        db = self.get_db()
        user = db.query(User).filter(User.uuid == user_uuid).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        db.delete(user)
        db.commit()
        return {"message": "User deleted successfully"}
