from fastapi import APIRouter
from app.services.todo_service import TodoService
from app.schemas.todo_schema import TodoCreate, TodoUpdate, TodoResponse

router = APIRouter(prefix="/todos", tags=["Todos"])
service = TodoService()

# Create todo
@router.post("/", response_model=TodoResponse)
def create_todo(data: TodoCreate):
    return service.create_todo(data)

# List all todos
@router.get("/", response_model=list[TodoResponse])
def get_todos():
    return service.get_todos()

# List todos by user ID
@router.get("/user/{user_id}", response_model=list[TodoResponse])
def get_todos_by_user(user_id: int):
    return service.get_todos_by_user(user_id)

# Get single todo by UUID
@router.get("/{todo_uuid}", response_model=TodoResponse)
def get_todo(todo_uuid: str):
    return service.get_todo(todo_uuid)

# Update todo by UUID
@router.put("/{todo_uuid}", response_model=TodoResponse)
def update_todo(todo_uuid: str, data: TodoUpdate):
    return service.update_todo(todo_uuid, data)

# Delete todo by UUID
@router.delete("/{todo_uuid}")
def delete_todo(todo_uuid: str):
    return service.delete_todo(todo_uuid)
