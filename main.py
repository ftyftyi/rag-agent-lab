from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def hello():
    return {"message": "hello, llm-lab"}

@app.get("/add")
def add(a: int, b: int):
    return {"result": a + b}
