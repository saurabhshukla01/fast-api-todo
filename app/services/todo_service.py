from sqlalchemy.orm import Session
from fastapi import HTTPException
from datetime import datetime
import uuid

from app.database.connection import SessionLocal
from app.models.todo import ToDo
from app.models.user import User
from app.schemas.todo_schema import TodoCreate, TodoUpdate


class TodoService:
    """
    Service layer for handling Todo operations.
    Laravel-style structure:
    - create_todo()
    - get_todos()
    - get_todo()
    - update_todo()
    - delete_todo()
    - get_todos_by_user()
    """

    def get_db(self) -> Session:
        """
        Get a new database session.
        Returns:
            Session: SQLAlchemy Session
        """
        return SessionLocal()

    # ---------------------------------------------------
    # Create Todo
    # ---------------------------------------------------
    def create_todo(self, data: TodoCreate):
        """
        Create a new todo item.

        Args:
            data (TodoCreate): Validated Pydantic request body

        Returns:
            ToDo: Newly created todo object
        """
        db = self.get_db()

        # Check if the user exists
        user = db.query(User).filter(User.id == data.user_id).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        todo = ToDo(
            uuid=str(uuid.uuid4()),
            user_id=data.user_id,
            title=data.title,
            scheduled_date=data.scheduled_date,
            priority=data.priority,
            status=data.status,
            description=data.description,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )

        db.add(todo)
        db.commit()
        db.refresh(todo)

        return todo

    # ---------------------------------------------------
    # Get All Todos
    # ---------------------------------------------------
    def get_todos(self):
        """
        Fetch all todo records.

        Returns:
            list[ToDo]: List of all todos
        """
        db = self.get_db()
        return db.query(ToDo).all()

    # ---------------------------------------------------
    # Get Single Todo
    # ---------------------------------------------------
    def get_todo(self, todo_id: int):
        """
        Fetch a single todo item by ID.

        Args:
            todo_id (int): Todo ID

        Raises:
            HTTPException: If todo not found

        Returns:
            ToDo: Todo object
        """
        db = self.get_db()
        todo = db.query(ToDo).filter(ToDo.id == todo_id).first()

        if not todo:
            raise HTTPException(status_code=404, detail="Todo not found")

        return todo

    # ---------------------------------------------------
    # Update Todo
    # ---------------------------------------------------
    def update_todo(self, todo_id: int, data: TodoUpdate):
        """
        Update an existing todo record.

        Args:
            todo_id (int): Todo ID
            data (TodoUpdate): Validated update data

        Raises:
            HTTPException: If todo not found

        Returns:
            ToDo: Updated todo object
        """
        db = self.get_db()
        todo = db.query(ToDo).filter(ToDo.id == todo_id).first()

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

    # ---------------------------------------------------
    # Delete Todo
    # ---------------------------------------------------
    def delete_todo(self, todo_id: int):
        """
        Delete a todo record.

        Args:
            todo_id (int): Todo ID

        Raises:
            HTTPException: If todo not found

        Returns:
            dict: Success message
        """
        db = self.get_db()
        todo = db.query(ToDo).filter(ToDo.id == todo_id).first()

        if not todo:
            raise HTTPException(status_code=404, detail="Todo not found")

        db.delete(todo)
        db.commit()

        return {"message": "Todo deleted successfully"}

    # ---------------------------------------------------
    # Get Todos by User ID
    # ---------------------------------------------------
    def get_todos_by_user(self, user_id: int):
        """
        Fetch all todos for a specific user.

        Args:
            user_id (int): User ID

        Returns:
            list[ToDo]: List of user's todos
        """
        db = self.get_db()
        return db.query(ToDo).filter(ToDo.user_id == user_id).all()

    # ---------------------------------------------------
    # Laravel-style alias
    # ---------------------------------------------------
    def all(self):
        """
        Laravel-style alias for get_todos()

        Returns:
            list[ToDo]: All todos
        """
        return self.get_todos()
