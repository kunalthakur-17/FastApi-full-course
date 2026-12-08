from fastapi import FastAPI
from pydantic import BaseModel;

app = FastAPI()
todos = []

class Todo(BaseModel):
    id: int
    title: str
    Subject: str
    completed: bool

@app.post("/todos")
def createTodo(todo: Todo):
    todos.append(todo)
    return {
        "message": "Todo create",
        "data": todo
    }

@app.get("/todos")
def getTodos():
    return {
        "message": "Get all todos",
        "data": todos
    }

@app.get("/todos/{id}")
def getTodoId(id: int):
    for todo in todos:
        if todo.id == id:
            return todo
    return {"error": "Todo not found"}


@app.put("/todos/{id}")
def update_todo(id: int, updated_todo: Todo):

    for index, todo in enumerate(todos):
        if todo.id == id:
            todos[index] = updated_todo

            return {
                "message": "Task Updated",
                "data": updated_todo
            }

    return {"message": "ID not found"}


@app.delete("/todos/{id}")
def deleteTodo(id: int):
    for index, todo in enumerate(todos):
        if todo.id == id:
            todos.pop(index)
            return {"message": "Data deleted"}
    return {"message": "ID not found"}
