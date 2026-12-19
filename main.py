from fastapi import FastAPI
from pydantic import BaseModel
from ai_service import analyze_message, AnalysisResult

app = FastAPI(title="ReplyPilot")


@app.get("/")
def home():
    return {"message": "Welcome to ReplyPilot"}

class CustomerMessage(BaseModel):
    message: str
    

@app.post("/analyze", response_model=AnalysisResult)
def analyze(data: CustomerMessage):
    return analyze_message(data.message)