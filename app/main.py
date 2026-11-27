from fastapi import FastAPI
from pydantic import BaseModel

from app.agent import run_agent

app = FastAPI()


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def root():
    return {
        "message": "Enterprise IT Service Assistant Running"
    }


@app.get("/health")
def health():
    return {
        "status": "ok"
    }


@app.post("/api/chat")
def chat(req: ChatRequest):

    result = run_agent(req.message)

    return {
        "answer": result
    }
