
from fastapi import FastAPI

app = FastAPI(title="NOVA AI")

@app.get("/")
def home():
    return {
        "assistant": "NOVA AI",
        "status": "Online",
        "message": "Hello! I am ready."
    }

@app.post("/command")
def command(data: dict):
    user_command = data.get("command", "")

    return {
        "received": user_command,
        "status": "Command received"
    }
