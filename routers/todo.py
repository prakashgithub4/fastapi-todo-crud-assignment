from typing import Annotated

from fastapi import APIRouter, Depends, Path, status, HTTPException, Query
from sqlmodel import select
from CommonResponse import CommonResponse
from RequestModel.TodoRequest import TodoRequest
from ResponseModel.TodoResponse import TodoResponse
from database.db import sessionDependency
from models.Todo import Todo
# Import to ensure metadata is registered for FK validation
from utility.auth import authenticateUser


router = APIRouter(
    prefix="/todo",
    tags=["Todo"],
)


@router.post(
    "/create",
    response_model=TodoResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_todo(
    TodoReq: TodoRequest,
    user: Annotated[str, Depends(authenticateUser)],
    session: sessionDependency,
):
    
    todo = Todo.model_validate(TodoReq)
    todo.user_id = int(user)
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return todo


@router.get(
    "/all",
    response_model=CommonResponse[list[TodoResponse]],
    status_code=status.HTTP_200_OK,
)
def getTodos(
    session: sessionDependency,
    user: Annotated[str, Depends(authenticateUser)],
):
    query = select(Todo).where(Todo.user_id == int(user))
    result = session.exec(query).all()

    return CommonResponse(
        success=True,
        message="Todos Fetch Successfully",
        data=result,
    )


@router.get("/status", response_model=CommonResponse[list[TodoResponse]])
def getFilteredStatus(
    session: sessionDependency,
    user: Annotated[str, Depends(authenticateUser)],
    status: bool | None = Query(default=None),
):
    query = select(Todo)
    if status is not None:
        query = query.where(Todo.is_complete == bool(status), Todo.user_id == int(user))
    else:
        query = query.where(Todo.user_id == int(user))
    result = session.exec(query).all()

    return CommonResponse(
        success=True,
        message="Todos Fetch Successfully",
        data=result,
    )


@router.get("/{id}", response_model=CommonResponse[TodoResponse])
def getTodo(
    session: sessionDependency,
    user: Annotated[str, Depends(authenticateUser)],
    id: int = Path(ge=1),
):
    todo = session.exec(
        select(Todo).where(Todo.id == id, Todo.user_id == int(user))
    ).first()
    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Id not Found",
        )
    else:
        return CommonResponse(
            success=True,
            message="Todos Fetch Successfully",
            data=todo,
        )


@router.put("/{id}", response_model=CommonResponse[TodoResponse])
def update(
    session: sessionDependency,
    todoReq: TodoRequest,
    user: Annotated[str, Depends(authenticateUser)],
    id: int = Path(ge=1),
):
    todo = session.get(Todo, id)
    if not todo or todo.user_id != int(user):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Id not Found",
        )
    else:
        todo.name = todoReq.name
        todo.description = todoReq.description
        todo.is_complete = todoReq.is_complete
        todo.priority = todoReq.priority
        session.add(todo)
        session.commit()
        session.refresh(todo)
        return CommonResponse(
            success=True,
            message="Todos Updated Successfully",
            data=todo,
        )


@router.delete(
    "/{id}",
    response_model=CommonResponse,
    status_code=status.HTTP_200_OK,
)
def deleteTodo(
    session: sessionDependency,
    user: Annotated[str, Depends(authenticateUser)],
    id: int = Path(ge=1),
):
    todo = session.get(Todo, id)
    user_id = int(user)
    if not todo or todo.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Id not Found",
        )
    else:
        session.delete(todo)
        session.commit()
        return CommonResponse(
            success=True,
            message="Todo Deleted Successfully",
            data=None,
        )
