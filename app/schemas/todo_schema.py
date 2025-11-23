from pydantic import BaseModel
from datetime import date, datetime
from app.schemas.user_schema import UserResponse


class TodoBase(BaseModel):
    title: str
    priority: str
    status: str
    description: str | None = None
    scheduled_date: date


class TodoCreate(TodoBase):
    user_id: int


class TodoUpdate(BaseModel):
    title: str | None = None
    priority: str | None = None
    status: str | None = None
    description: str | None = None
    scheduled_date: date | None = None


class TodoResponse(TodoBase):
    id: int
    uuid: str
    user_id: int
    user: UserResponse   # 👈 ADD THIS !!
    created_at: datetime
    updated_at: datetime

    model_config = {
        "from_attributes": True
    }
