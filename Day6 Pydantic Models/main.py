from fastapi import FastAPI
from pydantic import BaseModel;

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello Kunal, Welcome to FastAPI!"}

class User(BaseModel):
    name:str
    age: int
    email:str

@app.post("/create-user")

def crate_user(user: User):
    return {
        "message" : "User Created sucssFully",
        "user" : user
    }

class contracterAddress(BaseModel):
    city: str
    pinCode:int
    state:str


class ContractorDetails(BaseModel):
    name: str
    age: int
    salary:int
    work: str
    address :contracterAddress


@app.post("/createContractor")
def create_contractor(details: ContractorDetails):
    return {
        "message": "User created successfully",
        "detail": details
    }