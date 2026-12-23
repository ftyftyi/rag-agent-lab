import os
from dotenv import load_dotenv
from fastapi import FastAPI
from openai import OpenAI
from pydantic import BaseModel

load_dotenv()

app = FastAPI()

client = OpenAI(
    api_key=os.getenv("SILICONFLOW_API_KEY"),
    base_url="https://api.siliconflow.cn/v1",
)


class ChatRequest(BaseModel):
    question: str


@app.get("/")
def hello():
    return {"message": "hello, llm-lab"}


@app.get("/add")
def add(a: int, b: int):
    return {"result": a + b}


@app.post("/chat")
def chat(req: ChatRequest):
    response = client.chat.completions.create(
        model="THUDM/GLM-4-9B-0414",
        messages=[{"role": "user", "content": req.question}],
    )
    return {"answer": response.choices[0].message.content}
