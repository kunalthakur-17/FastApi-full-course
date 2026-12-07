from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
class userModel(BaseModel):
    name: str
    age: int
    status: bool
    alwaysLogin: bool

@app.get("/")
def home():
    return {"message": "Hello Kunal, Welcome to FastAPI!"}

@app.get("/user")
def user(name,age = int  ,status= bool ):
    return {"detail":{
        "name": name,
        "age":age,
        "status": status
    }}


@app.get("/products")
def products(name: str = None,price: int = 100, status : bool = True):
    return {"detail":{
        "name": name,
        "price":price,
        "status": status
    }}


@app.post("/create-user")
def createUser(firstName: str ,lastName : str , age : int , status : bool):
    return{
        "details":{
            "firstName": firstName,
            "lastName": lastName,
            "age": age,
            "status": status
        }
    }

@app.post("/create-users")
def createUsers(user: user):
    return{
        "details":{
           "message": "User Created",
           "user":user
        }
    }

@app.post("/create-product")
def createProduct(user: userModel):
    return{
        "details":{
           "message": "User Created",
           "user":user
        }
    }