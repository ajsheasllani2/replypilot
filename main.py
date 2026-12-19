from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, StringConstraints, ValidationError
from typing import Annotated
from groq import APIError, RateLimitError
from fastapi.responses import FileResponse
from pathlib import Path
from ai_service import analyze_message, AnalysisResult

app = FastAPI(title="ReplyPilot")


@app.get("/")
def home():
    return {"message": "Welcome to ReplyPilot"}


@app.get("/app")
def interface():
    return FileResponse(
        Path(__file__).parent / "index.html"
    )


class CustomerMessage(BaseModel):
    message: Annotated[
        str,
        StringConstraints(
            strip_whitespace=True,
            min_length=1,
            max_length=1000
        )
    ]


@app.post("/analyze", response_model=AnalysisResult)
def analyze(data: CustomerMessage):
    try:
        return analyze_message(data.message)

    except RateLimitError:
        raise HTTPException(
            status_code=503,
            detail="AI service is busy. Please try again later."
        )

    except APIError:
        raise HTTPException(
            status_code=502,
            detail="Could not communicate with the AI service."
        )

    except ValidationError:
        raise HTTPException(
            status_code=502,
            detail="AI returned an invalid response."
        )