from fastapi import FastAPI, Path, status, HTTPException, Query
from sqlmodel import select
from CommonResponse import CommonResponse
from RequestModel.TodoRequest import TodoRequest
from ResponseModel.TodoResponse import TodoResponse
from database.db import create_table, sessionDependency
from models.Todo import Todo

app = FastAPI(title="We are learning", description="Learning", version="1.0.0")


@app.on_event("startup")
def on_startup():
    create_table()


@app.post(
    "/todo/create",
    response_model=TodoResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_todo(
    TodoReq: TodoRequest,
    session: sessionDependency,
):
    todo = Todo.model_validate(TodoReq)
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return todo


@app.get(
    "/todo/all",
    response_model=CommonResponse[list[TodoResponse]],
    status_code=status.HTTP_200_OK,
)
def getTodos(session: sessionDependency):
    query = select(Todo)
    result = session.exec(query).all()

    return CommonResponse(
        success=True,
        message="Todos Fetch Successfully",
        data=result,
    )


@app.get("/todo/status", response_model=CommonResponse[list[TodoResponse]])
def getFilteredStatus(
    session: sessionDependency,
    status: bool | None = Query(default=None),
):
    query = select(Todo)
    if status is not None:
        query = query.where(Todo.is_complete == status)
    result = session.exec(query).all()

    return CommonResponse(
        success=True,
        message="Todos Fetch Successfully",
        data=result,
    )


@app.get("/todo/{id}", response_model=CommonResponse[TodoResponse])
def getTodo(session: sessionDependency, id: int = Path(ge=1)):
    todo = session.get(Todo, id)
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


@app.put("/todo/{id}", response_model=CommonResponse[TodoResponse])
def update(
    session: sessionDependency,
    todoReq: TodoRequest,
    id: int = Path(ge=1),
):
    todo = session.get(Todo, id)
    if not todo:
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


@app.delete(
    "/todo/{id}",
    response_model=CommonResponse,
    status_code=status.HTTP_200_OK,
)
def deleteTodo(session: sessionDependency, id: int = Path(ge=1)):
    todo = session.get(Todo, id)
    if not todo:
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
