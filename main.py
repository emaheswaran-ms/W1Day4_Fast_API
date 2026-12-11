from fastapi import FastAPI

app = FastAPI(title="Greeting API")


@app.get("/")
def welcome():
    return {"message": "Welcome to FastAPI!"}


@app.get("/greet/{name}")
def greet(name: str):
    return {"message": f"Hello, {name}!", "name": name}