from sqlalchemy.orm import Session, joinedload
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

    # -----------------------------------------
    # CREATE TODO
    # -----------------------------------------
    def create_todo(self, data: TodoCreate):
        db = self.get_db()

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

    # -----------------------------------------
    # GET ALL TODOS (WITH USER RELATION)
    # -----------------------------------------
    def get_todos(self):
        db = self.get_db()

        return (
            db.query(ToDo)
            .options(joinedload(ToDo.user))   # Load user details
            .order_by(ToDo.created_at.desc())
            .all()
        )

    # -----------------------------------------
    # GET TODOS BY USER UUID
    # -----------------------------------------
    def get_todos_by_user_uuid(self, user_uuid: str):
        db = self.get_db()

        # validate user UUID
        user = db.query(User).filter(User.uuid == user_uuid).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        todos = (
            db.query(ToDo)
            .options(joinedload(ToDo.user))   # load user in each todo
            .filter(ToDo.user_id == user.id)
            .order_by(ToDo.created_at.desc())
            .all()
        )

        return todos

    # -----------------------------------------
    # GET SINGLE TODO BY UUID
    # -----------------------------------------
    def get_todo(self, todo_uuid: str):
        db = self.get_db()

        todo = (
            db.query(ToDo)
            .options(joinedload(ToDo.user))  # include user object
            .filter(ToDo.uuid == todo_uuid)
            .first()
        )

        if not todo:
            raise HTTPException(status_code=404, detail="Todo not found")

        return todo

    # -----------------------------------------
    # UPDATE TODO
    # -----------------------------------------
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

    # -----------------------------------------
    # DELETE TODO
    # -----------------------------------------
    def delete_todo(self, todo_uuid: str):
        db = self.get_db()

        todo = db.query(ToDo).filter(ToDo.uuid == todo_uuid).first()
        if not todo:
            raise HTTPException(status_code=404, detail="Todo not found")

        db.delete(todo)
        db.commit()

        return {"message": "Todo deleted successfully"}


    # -----------------------------------------
    # Get TODO by UserUUid
    # -----------------------------------------
    def get_todos_by_user(self, user_uuid: str):
        db = self.get_db()

        # 1) Find user by UUID
        user = db.query(User).filter(User.uuid == user_uuid).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        # 2) Fetch all todos for this user
        todos = (
            db.query(ToDo)
            .filter(ToDo.user_id == user.id)
            .order_by(ToDo.created_at.desc())
            .all()
        )

        return todos

