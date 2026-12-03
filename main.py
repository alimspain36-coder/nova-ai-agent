from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from ai_engine import ask_ai
from task_manager import NovaTaskManager

app = FastAPI(
    title="NOVA AI",
    description="NOVA Cloud AI Assistant",
    version="2.0.0"
)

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

tasks = NovaTaskManager()


class CommandRequest(BaseModel):
    command: str
    source: str = "text"


class TaskRequest(BaseModel):
    task: str


@app.get("/")
def home():
    return {
        "assistant": "NOVA AI",
        "status": "online",
        "brain": "Gemini AI"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/command")
def receive_command(data: CommandRequest):
    command = data.command.strip()

    if not command:
        raise HTTPException(
            status_code=400,
            detail="Command cannot be empty"
        )

    try:
        response = ask_ai(command)

        return {
            "success": True,
            "assistant": "NOVA",
            "command": command,
            "source": data.source,
            "response": response
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="NOVA could not process the command"
        )


@app.post("/tasks")
def create_task(data: TaskRequest):
    task = data.task.strip()

    if not task:
        raise HTTPException(
            status_code=400,
            detail="Task cannot be empty"
        )

    return tasks.create_task(task)


@app.get("/tasks")
def get_tasks():
    return tasks.get_tasks()
    
