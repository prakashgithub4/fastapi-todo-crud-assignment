from fastapi import FastAPI
from fastapi.security import OAuth2PasswordBearer
from database.db import create_table
from routers.todo import router as todo_routers
from routers.auth import router as auth_routers
from fastapi.staticfiles import StaticFiles

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

app = FastAPI(
    title="We are learning",
    description="Learning API with JWT Authentication. Use the 'Authorize' button in the top right to authenticate with your email and password at the /auth/login endpoint.",
    version="1.0.0",
    openapi_tags=[
        {
            "name": "Auth",
            "description": "Authentication endpoints: signup, login, and profile",
        },
        {
            "name": "Todo",
            "description": "Todo management operations",
        }
    ]
)
app.mount(
    "/uploads",
    StaticFiles(directory="uploads"),
    name="uploads"
)
app.include_router(auth_routers)
app.include_router(todo_routers)


@app.on_event("startup")
def on_startup():
    create_table()