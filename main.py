from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="ReplyPilot")


@app.get("/")
def home():
    return {"message": "Welcome to ReplyPilot"}

class CustomerMessage(BaseModel):
    message: str


@app.post("/analyze")
def analyze(data: CustomerMessage):
    return {"received_message": data.message}