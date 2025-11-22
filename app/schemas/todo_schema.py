from pydantic import BaseModel
from datetime import date, datetime


class TodoBase(BaseModel):
    """
    Base model for Todo items containing common fields shared across create, update, and response models.
    """
    title: str
    """Title of the todo item."""
    
    priority: str
    """Priority level of the todo item (e.g., low, medium, high)."""
    
    status: str
    """Status of the todo item (e.g., pending, in-progress, completed)."""
    
    description: str | None = None
    """Optional detailed description of the todo item."""
    
    scheduled_date: date
    """Date scheduled for the todo item."""


class TodoCreate(TodoBase):
    """
    Model for creating a new Todo item.
    """
    user_id: int
    """ID of the user to whom the todo belongs."""


class TodoUpdate(BaseModel):
    """
    Model for updating an existing Todo item.
    Only the fields provided will be updated.
    """
    title: str | None = None
    """Updated title of the todo item."""
    
    priority: str | None = None
    """Updated priority level of the todo item."""
    
    status: str | None = None
    """Updated status of the todo item."""
    
    description: str | None = None
    """Updated description of the todo item."""
    
    scheduled_date: date | None = None
    """Updated scheduled date of the todo item."""


class TodoResponse(TodoBase):
    """
    Response model for a Todo item.
    Includes all fields of TodoBase along with metadata and identifiers.
    """
    id: int
    """Unique identifier of the todo item in the database."""
    
    uuid: str
    """UUID of the todo item for external reference."""
    
    user_id: int
    """ID of the user who owns this todo item."""
    
    created_at: datetime
    """Timestamp when the todo was created."""
    
    updated_at: datetime
    """Timestamp when the todo was last updated."""

    model_config = {
        "from_attributes": True
    }
    """Enable reading values directly from ORM objects (SQLAlchemy models)."""
