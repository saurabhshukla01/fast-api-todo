from fastapi import FastAPI
from app.controllers import user_controller, todo_controller

app = FastAPI()

app.include_router(user_controller.router)
app.include_router(todo_controller.router)
