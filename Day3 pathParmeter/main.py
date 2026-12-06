from fastapi import FastAPI
from users import users as user_data
app= FastAPI()

@app.get("/")
def home():
    return {"Today i learn about path parameter"}


@app.get("/users")
def get_users():
    return user_data

@app.get("/users/{user_id}")
def user(user_id: int):
    return {"user_id": user_id}

