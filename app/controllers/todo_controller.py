from fastapi import APIRouter
from app.services.todo_service import TodoService
from app.schemas.todo_schema import TodoCreate, TodoUpdate, TodoResponse

router = APIRouter(prefix="/todos", tags=["Todos"])
service = TodoService()


@router.post("/", response_model=TodoResponse)
def create(data: TodoCreate):
    """
    Create a new Todo item.

    Args:
        data (TodoCreate): Request body containing todo details.

    Returns:
        TodoResponse: Newly created todo record.
    """
    return service.create_todo(data)


@router.get("/", response_model=list[TodoResponse])
def all():
    """
    Fetch all Todo records.

    Returns:
        list[TodoResponse]: List of all todo items.
    """
    return service.get_todos()


@router.get("/{todo_id}", response_model=TodoResponse)
def single(todo_id: int):
    """
    Fetch a single Todo by ID.

    Args:
        todo_id (int): ID of the todo to fetch.

    Returns:
        TodoResponse: Todo record if found.
    """
    return service.get_todo(todo_id)


@router.put("/{todo_id}", response_model=TodoResponse)
def update(todo_id: int, data: TodoUpdate):
    """
    Update an existing Todo item.

    Args:
        todo_id (int): ID of the todo to update.
        data (TodoUpdate): Updated fields for the todo.

    Returns:
        TodoResponse: Updated todo record.
    """
    return service.update_todo(todo_id, data)


@router.delete("/{todo_id}")
def delete(todo_id: int):
    """
    Delete a Todo item by ID.

    Args:
        todo_id (int): ID of the todo to delete.

    Returns:
        dict: Success message.
    """
    return service.delete_todo(todo_id)
