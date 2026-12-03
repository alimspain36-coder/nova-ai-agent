
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from brain import ask_nova
from task_manager import NovaTaskManager

app = FastAPI(title="NOVA AI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

tasks = NovaTaskManager()

class CommandRequest(BaseModel):
    command: str
    source: str = "text"

@app.get("/")
def home():
    return {
        "assistant": "NOVA AI",
        "status": "online"
    }

@app.post("/command")
def receive_command(data: CommandRequest):

    command = data.command.strip()

    if not command:
        return {"error": "Empty command"}

    response = ask_nova(command)

    return {
        "success": True,
        "command": command,
        "response": response
    }

@app.post("/tasks")
def create_task(data: dict):
    task = data.get("task", "")

    if not task.strip():
        return {"error": "Task is empty"}

    return tasks.create_task(task)

@app.get("/tasks")
def get_tasks():
    return tasks.get_tasks()
