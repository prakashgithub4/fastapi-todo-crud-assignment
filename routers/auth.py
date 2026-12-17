from fastapi import APIRouter
from models.User import User

router = APIRouter()
@router.get("/login")
def login():
    return "hello world"