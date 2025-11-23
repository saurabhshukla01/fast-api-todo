from fastapi import APIRouter
from app.services.user_service import UserService
from app.services.todo_service import TodoService
from app.schemas.user_schema import UserCreate, UserUpdate, UserResponse
from app.schemas.todo_schema import TodoResponse

router = APIRouter(prefix="/users", tags=["Users"])

user_service = UserService()
todo_service = TodoService()

# Create user
@router.post("/", response_model=UserResponse)
def create_user(data: UserCreate):
    return user_service.create_user(data)

# List users
@router.get("/", response_model=list[UserResponse])
def get_users():
    return user_service.get_users()

# Show single user by UUID
@router.get("/{user_uuid}", response_model=UserResponse)
def get_user(user_uuid: str):
    return user_service.get_user(user_uuid)

# Update user by UUID
@router.put("/{user_uuid}", response_model=UserResponse)
def update_user(user_uuid: str, data: UserUpdate):
    return user_service.update_user(user_uuid, data)

# Delete user by UUID
@router.delete("/{user_uuid}")
def delete_user(user_uuid: str):
    return user_service.delete_user(user_uuid)

# ✅ NEW METHOD: Get all todos for a user
@router.get("/{user_uuid}/todos", response_model=list[TodoResponse])
def get_user_todos(user_uuid: str):
    return todo_service.get_todos_by_user(user_uuid)

