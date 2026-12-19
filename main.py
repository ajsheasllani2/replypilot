from fastapi import FastAPI
from pydantic import BaseModel
from ai_service import analyze_message

app = FastAPI(title="ReplyPilot")


@app.get("/")
def home():
    return {"message": "Welcome to ReplyPilot"}

class CustomerMessage(BaseModel):
    message: str


@app.post("/analyze")
def analyze(data: CustomerMessage):
    result = analyze_message(data.message)

    return {"ai_response": result}