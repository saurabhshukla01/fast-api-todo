from fastapi import APIRouter, HTTPException
from app.services.user_service import UserService
from app.schemas.user_schema import UserCreate, UserUpdate, UserResponse

router = APIRouter(prefix="/users", tags=["Users"])
service = UserService()


@router.post("/", response_model=UserResponse)
def create_user(data: UserCreate):
    return service.create_user(data)


@router.get("/", response_model=list[UserResponse])
def get_users():
    return service.get_users()


@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int):
    return service.get_user(user_id)


@router.put("/{user_id}", response_model=UserResponse)
def update_user(user_id: int, data: UserUpdate):
    return service.update_user(user_id, data)


@router.delete("/{user_id}")
def delete_user(user_id: int):
    return service.delete_user(user_id)
