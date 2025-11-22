from fastapi import APIRouter
from app.services.user_service import UserService
from app.schemas.user_schema import UserCreate, UserUpdate, UserResponse

router = APIRouter(prefix="/users", tags=["Users"])
service = UserService()

# Create user
@router.post("/", response_model=UserResponse)
def create_user(data: UserCreate):
    return service.create_user(data)

# List users
@router.get("/", response_model=list[UserResponse])
def get_users():
    return service.get_users()

# Show single user by UUID
@router.get("/{user_uuid}", response_model=UserResponse)
def get_user(user_uuid: str):
    return service.get_user(user_uuid)

# Update user by UUID
@router.put("/{user_uuid}", response_model=UserResponse)
def update_user(user_uuid: str, data: UserUpdate):
    return service.update_user(user_uuid, data)

# Delete user by UUID
@router.delete("/{user_uuid}")
def delete_user(user_uuid: str):
    return service.delete_user(user_uuid)
