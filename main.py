from fastapi import FastAPI

app = FastAPI(title="ReplyPilot")


@app.get("/")
def home():
    return {"message": "Welcome to ReplyPilot"}