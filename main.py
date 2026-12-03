from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pathlib import Path
from pydantic import BaseModel

from ai_engine import ask_ai, generate_nova_image
from task_manager import NovaTaskManager

app = FastAPI(
    title="NOVA AI",
    description="NOVA Cloud AI Assistant",
    version="2.1.0"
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


class ImageRequest(BaseModel):
    prompt: str


@app.get("/")
def home():
    html_file = Path(__file__).resolve().parent / "index.html"

    if not html_file.is_file():
        raise HTTPException(
            status_code=404,
            detail="NOVA index.html file not found"
        )

    return FileResponse(
        path=str(html_file),
        media_type="text/html"
    )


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

    except Exception as error:
        print("NOVA Command Error:", str(error))
        raise HTTPException(
            status_code=500,
            detail="NOVA could not process the command"
        )


@app.post("/generate-image")
def create_image(data: ImageRequest):
    prompt = data.prompt.strip()

    if not prompt:
        raise HTTPException(
            status_code=400,
            detail="Image prompt cannot be empty"
        )

    try:
        result = generate_nova_image(prompt)

        if not result.get("success"):
            raise HTTPException(
                status_code=500,
                detail=result.get(
                    "error",
                    "Image generation failed"
                )
            )

        return {
            "success": True,
            "assistant": "NOVA",
            "prompt": prompt,
            "message": result.get("message"),
            "image_base64": result.get("image_base64"),
            "mime_type": result.get("mime_type")
        }

    except HTTPException:
        raise

    except Exception as error:
        print("NOVA Image API Error:", str(error))
        raise HTTPException(
            status_code=500,
            detail="NOVA image generation failed"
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
    
