from fastapi import FastAPI

app = FastAPI()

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