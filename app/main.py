from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware
from app.controllers import user_controller, todo_controller

app = FastAPI()

# Define allowed origins (e.g., your Preact dev server)
origins = [
    "http://localhost:3000",
    # add other origins if needed
]

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(user_controller.router)
app.include_router(todo_controller.router)






