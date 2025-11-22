from sqlalchemy.orm import Session
from app.models.user import User
from datetime import datetime
from werkzeug.security import generate_password_hash
import uuid


class UserSeeder:
    @staticmethod
    def run(db: Session):
        """Seed default users with UUID support"""

        common_password = "password@123"

        users = [
            {
                "username": "Saurabh Shukla",
                "email": "saurabh.shukla@gmail.com",
            },
            {
                "username": "Devendra Kumar",
                "email": "devendra.kumar@gmail.com",
            },
            {
                "username": "Admin User",
                "email": "admin@example.com",
            },
            {
                "username": "Test User",
                "email": "test@example.com",
            },
            {
                "username": "Guest User",
                "email": "guest@example.com",
            }
        ]

        for user in users:

            # Skip if email already exists
            existing = db.query(User).filter(User.email == user["email"]).first()
            if existing:
                continue

            db_user = User(
                uuid=str(uuid.uuid4()),   # NEW field included
                username=user["username"],
                email=user["email"],
                password=generate_password_hash(common_password),
                created_at=datetime.now(),
                updated_at=datetime.now()
            )

            db.add(db_user)

        db.commit()
        print("✔ UserSeeder completed successfully with 5 users.")
