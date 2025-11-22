from fastapi import APIRouter
from app.services.todo_service import TodoService
from app.schemas.todo_schema import TodoCreate, TodoUpdate, TodoResponse

router = APIRouter(prefix="/todos", tags=["ToDos"])
service = TodoService()


@router.post("/", response_model=TodoResponse)
def create_todo(data: TodoCreate):
    return service.create_todo(data)


@router.get("/", response_model=list[TodoResponse])
def get_todos():
    return service.get_todos()


@router.get("/{todo_id}", response_model=TodoResponse)
def get_todo(todo_id: int):
    return service.get_todo(todo_id)


@router.put("/{todo_id}", response_model=TodoResponse)
def update_todo(todo_id: int, data: TodoUpdate):
    return service.update_todo(todo_id, data)


@router.delete("/{todo_id}")
def delete_todo(todo_id: int):
    return service.delete_todo(todo_id)


@router.get("/user/{user_id}", response_model=list[TodoResponse])
def get_todos_by_user(user_id: int):
    return service.get_todos_by_user(user_id)
