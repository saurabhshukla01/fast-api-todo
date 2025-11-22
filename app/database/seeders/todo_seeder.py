from sqlalchemy.orm import Session
from app.models.todo import ToDo
from datetime import date, datetime
import uuid

class TodoSeeder:
    @staticmethod
    def run(db: Session, users: list):
        """Seed todos for all users dynamically"""

        todos = [
            "Complete FastAPI project",
            "Fix API bugs",
            "Optimize database",
            "Prepare admin panel UI",
            "Write documentation",
            "Test API endpoints",
            "Create frontend screens",
            "Refactor folder structure (Laravel Style)"
        ]

        todo_priority = ["high", "medium", "low"]

        for user in users:
            for index, title in enumerate(todos):
                db_todo = ToDo(
                    uuid=str(uuid.uuid4()),
                    user_id=user.id,
                    title=title,
                    scheduled_date=date.today(),
                    priority=todo_priority[index % 3],
                    status="pending",
                    description=f"Auto-generated todo for {user.username}",
                    created_at=datetime.now(),
                    updated_at=datetime.now()
                )
                db.add(db_todo)

        db.commit()
        print(f"✔ TodoSeeder completed successfully for {len(users)} users")
