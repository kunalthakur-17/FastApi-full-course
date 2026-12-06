from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"This is day to and i learn multipal route in fastapi"}


@app.get("/about")
def about():
    return {
        "message": "This is about page"
    }

@app.get("/users")
def users():
    return {
        "details" :{
            "name": "Kunal Thakur",
            "age": 27,
            "isStuding": True,
            "isMarried": True,
            "wifeName": "Arti Choudhary"
        }
    }