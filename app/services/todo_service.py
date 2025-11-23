from sqlalchemy.orm import Session
from fastapi import HTTPException
from datetime import datetime
import uuid

from app.database.connection import SessionLocal
from app.models.todo import ToDo
from app.models.user import User
from app.schemas.todo_schema import TodoCreate, TodoUpdate


class TodoService:

    def get_db(self) -> Session:
        return SessionLocal()

    # ----------------------------
    # Create Todo
    # ----------------------------
    def create_todo(self, data: TodoCreate):
        db = self.get_db()
        # Check user exists
        user = db.query(User).filter(User.id == data.user_id).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        todo = ToDo(
            uuid=str(uuid.uuid4()),
            user_id=data.user_id,
            title=data.title,
            priority=data.priority,
            status=data.status,
            description=data.description,
            scheduled_date=data.scheduled_date,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        db.add(todo)
        db.commit()
        db.refresh(todo)
        return todo

    # ----------------------------
    # Get all todos
    # ----------------------------
    def get_todos(self):
        db = self.get_db()
        return db.query(ToDo).all()

    # ----------------------------
    # Get todos by user
    # ----------------------------
    def get_todos_by_user(self, user_id: int):
        db = self.get_db()
        return db.query(ToDo).filter(ToDo.user_id == user_id).all()

    # ----------------------------
    # Get single todo by UUID
    # ----------------------------
    def get_todo(self, todo_uuid: str):
        db = self.get_db()
        todo = db.query(ToDo).filter(ToDo.uuid == todo_uuid).first()
        if not todo:
            raise HTTPException(status_code=404, detail="Todo not found")
        return todo

    # ----------------------------
    # Update todo by UUID
    # ----------------------------
    def update_todo(self, todo_uuid: str, data: TodoUpdate):
        db = self.get_db()
        todo = db.query(ToDo).filter(ToDo.uuid == todo_uuid).first()
        if not todo:
            raise HTTPException(status_code=404, detail="Todo not found")

        todo.title = data.title or todo.title
        todo.priority = data.priority or todo.priority
        todo.status = data.status or todo.status
        todo.description = data.description or todo.description
        todo.scheduled_date = data.scheduled_date or todo.scheduled_date
        todo.updated_at = datetime.now()

        db.commit()
        db.refresh(todo)
        return todo

    # ----------------------------
    # Delete todo by UUID
    # ----------------------------
    def delete_todo(self, todo_uuid: str):
        db = self.get_db()
        todo = db.query(ToDo).filter(ToDo.uuid == todo_uuid).first()
        if not todo:
            raise HTTPException(status_code=404, detail="Todo not found")

        db.delete(todo)
        db.commit()
        return {"message": "Todo deleted successfully"}

    # --------------------------------------
    # Get todos list based on User UUID
    # --------------------------------------
    def get_todos_by_user(self, user_uuid: str):
        db = self.get_db()

        # 1) Find user by UUID
        user = db.query(User).filter(User.uuid == user_uuid).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        # 2) Fetch todos using user.id
        todos = (
            db.query(ToDo)
            .filter(ToDo.user_id == user.id)
            .order_by(ToDo.created_at.desc())
            .all()
        )

        return todos


