from fastapi import FastAPI
from database.db import create_table
from routers.todo import router as todo_routers
from routers.auth import router as auth_routers 
app = FastAPI(title="We are learning", description="Learning", version="1.0.0")

app.include_router(auth_routers)
app.include_router(todo_routers)

@app.on_event("startup")
def on_startup():
    create_table()