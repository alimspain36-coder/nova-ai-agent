
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional

from brain import ask_nova
from task_manager import NovaTaskManager

app = FastAPI(
    title="NOVA AI",
    description="Multilingual Voice Controlled AI Assistant",
    version="1.0.0"
)

# Frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://alimspain36-coder.github.io",
        "http://localhost:3000",
        "http://127.0.0.1:5500"
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "Accept"]
)

# Initialize task manager
tasks = NovaTaskManager()


# Command request model
class CommandRequest(BaseModel):
    command: str
    source: str = "text"


# Task request model
class TaskRequest(BaseModel):
    task: str


# Home endpoint
@app.get("/")
def home():
    return {
        "assistant": "NOVA AI",
        "status": "online",
        "version": "1.0.0",
        "message": "NOVA is ready"
    }


# Health check
@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


# Receive text and voice commands
@app.post("/command")
def receive_command(data: CommandRequest):

    command = data.command.strip()

    if not command:
        raise HTTPException(
            status_code=400,
            detail="Command cannot be empty"
        )

    try:
        response = ask_nova(command)

        return {
            "success": True,
            "assistant": "NOVA",
            "command": command,
            "source": data.source,
            "response": response
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="NOVA could not process the command"
        )


# Create a task
@app.post("/tasks")
def create_task(data: TaskRequest):

    task = data.task.strip()

    if not task:
        raise HTTPException(
            status_code=400,
            detail="Task cannot be empty"
        )

    try:
        return tasks.create_task(task)

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to create task"
        )


# Get all tasks
@app.get("/tasks")
def get_tasks():

    try:
        return tasks.get_tasks()

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve tasks"
        )
