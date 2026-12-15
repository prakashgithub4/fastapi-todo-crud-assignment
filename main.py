from fastapi import FastAPI, HTTPException
from Todo import Todo
from TodoRequest import TodoRequest

app = FastAPI(
    title="We are learning",
    description="Learning",
    version="1.0.0"
)

todos = [
    {
        "id": 1,
        "title": "Learn FastAPI",
        "description": "Understand routing and request validation",
    },
    {
        "id": 2,
        "title": "Practice Pydantic",
        "description": "Learn BaseModel and Field validation",
    },
]


@app.get("/")
def getAll():
    return [Todo(**todo) for todo in todos]


@app.get("/todo/{id}")
def getTodos(id: int):
    todo = next((todo for todo in todos if todo["id"] == id), None)

    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")

    return Todo(**todo)


@app.post("/todo")
def create(payload: TodoRequest):
    data = payload.model_dump()
    data["id"] = increment()

    res = Todo(**data)

    todos.append({"id": res.id, "title": res.title, "description": res.description})

    return res


@app.put("/update/{id}")
def update(id: int, payload: TodoRequest):

    todo = next((item for item in todos if item["id"] == id), None)
    if todo is None:
        raise HTTPException(status_code=404, detail="not found")

    # Update the dictionary values
    todo.update(payload.model_dump())

    return Todo(**todo)


@app.delete("/todo/{id}")
def remove(id: int):
    todo = next(filter(lambda item: item["id"] == id, todos), None)
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not Found")
    else:
        todos.remove(todo)
    return Todo(**todo)


def increment():
    if len(todos) == 0:
        return 1
    else:
        return len(todos) + 1
