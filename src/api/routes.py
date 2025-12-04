"""API routes for GitSage Web UI."""

from fastapi import APIRouter, HTTPException, BackgroundTasks
from fastapi.responses import FileResponse, PlainTextResponse
from pydantic import HttpUrl
import uuid
import asyncio
from typing import Optional
import os
from pathlib import Path

from src.api.models import (
    ProcessRepoRequest,
    ProcessRepoResponse,
    TaskStatusResponse,
    DownloadResponse,
    ErrorResponse,
    AvailableModelsResponse,
    ProcessingStatus
)
from src.api.services.git_service import git_service
from src.api.services.gitsage_service import gitsage_service

# Create router
api_router = APIRouter()

# In-memory task storage (use Redis or database in production)
tasks = {}

class TaskManager:
    """Simple in-memory task manager."""

    def __init__(self):
        self.tasks = {}

    def create_task(self, request_data: dict) -> str:
        """Create a new task and return task ID."""
        task_id = str(uuid.uuid4())
        self.tasks[task_id] = {
            "id": task_id,
            "status": ProcessingStatus.PENDING,
            "message": "Task created",
            "repo_url": request_data.get("repo_url", ""),
            "created_at": None,
            "started_at": None,
            "completed_at": None,
            "progress": 0,
            "error_message": None,
            "result": None,
            "repo_path": None
        }
        return task_id

    def get_task(self, task_id: str) -> Optional[dict]:
        """Get task by ID."""
        return self.tasks.get(task_id)

    def update_task(self, task_id: str, **updates):
        """Update task with new data."""
        if task_id in self.tasks:
            self.tasks[task_id].update(updates)

    def cleanup_old_tasks(self, max_age_hours: int = 24):
        """Clean up old tasks to prevent memory leaks."""
        import time
        current_time = time.time()
        cutoff_time = current_time - (max_age_hours * 3600)

        tasks_to_remove = []
        for task_id, task in self.tasks.items():
            if task.get("created_at"):
                task_time = task["created_at"].timestamp()
                if task_time < cutoff_time:
                    tasks_to_remove.append(task_id)

        for task_id in tasks_to_remove:
            del self.tasks[task_id]

# Global task manager
task_manager = TaskManager()

@api_router.post(
    "/process-repo",
    response_model=ProcessRepoResponse,
    status_code=202,
    summary="Start processing a GitHub repository",
    description="Clone a GitHub repository and generate release notes using GitSage"
)
async def process_repository(
    request: ProcessRepoRequest,
    background_tasks: BackgroundTasks
):
    """Start processing a GitHub repository."""
    try:
        # Create task
        task_id = task_manager.create_task({
            "repo_url": str(request.repo_url),
            "commit_count": request.commit_count,
            "model_id": request.model_id,
            "output_format": request.output_format
        })

        # Update task creation time
        task_manager.update_task(
            task_id,
            created_at=__import__('datetime').datetime.now(),
            status=ProcessingStatus.PENDING,
            message="Repository processing started"
        )

        # Start background processing
        background_tasks.add_task(
            process_repository_background,
            task_id,
            str(request.repo_url),
            request.commit_count,
            request.model_id,
            request.output_format
        )

        return ProcessRepoResponse(
            task_id=task_id,
            status=ProcessingStatus.PENDING,
            message="Repository processing started",
            repo_url=str(request.repo_url),
            created_at=task_manager.get_task(task_id)["created_at"]
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to start repository processing: {str(e)}"
        )

@api_router.get(
    "/status/{task_id}",
    response_model=TaskStatusResponse,
    summary="Get processing status for a task",
    description="Check the current status and progress of repository processing"
)
async def get_task_status(task_id: str):
    """Get the status of a processing task."""
    task = task_manager.get_task(task_id)

    if not task:
        raise HTTPException(
            status_code=404,
            detail=f"Task {task_id} not found"
        )

    return TaskStatusResponse(
        task_id=task["id"],
        status=task["status"],
        progress=task.get("progress", 0),
        message=task["message"],
        created_at=task["created_at"],
        started_at=task.get("started_at"),
        completed_at=task.get("completed_at"),
        error_message=task.get("error_message"),
        result=task.get("result")
    )

@api_router.get(
    "/download/{task_id}",
    response_class=PlainTextResponse,
    summary="Download generated release notes",
    description="Download the generated release notes as a Markdown file"
)
async def download_release_notes(task_id: str):
    """Download the generated release notes for a task."""
    task = task_manager.get_task(task_id)

    if not task:
        raise HTTPException(
            status_code=404,
            detail=f"Task {task_id} not found"
        )

    if task["status"] != ProcessingStatus.COMPLETED:
        raise HTTPException(
            status_code=400,
            detail=f"Task {task_id} is not completed. Current status: {task['status']}"
        )

    if not task.get("result") or not task["result"].get("file_path"):
        raise HTTPException(
            status_code=404,
            detail="Release notes file not found"
        )

    file_path = Path(task["result"]["file_path"])

    if not file_path.exists():
        raise HTTPException(
            status_code=404,
            detail="Release notes file does not exist"
        )

    # Generate filename
    filename = f"release_notes_{task_id}.md"

    return FileResponse(
        path=str(file_path),
        media_type="text/markdown",
        filename=filename
    )

@api_router.get(
    "/models",
    response_model=AvailableModelsResponse,
    summary="Get available Bedrock models",
    description="List all available AWS Bedrock models for release note generation"
)
async def get_available_models():
    """Get list of available Bedrock models."""
    models = gitsage_service.get_available_models()
    return AvailableModelsResponse(models=models)

@api_router.get(
    "/health",
    summary="Health check",
    description="Check if the API is healthy and operational"
)
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "service": "gitsage-web-api",
        "version": "1.0.0",
        "timestamp": __import__('datetime').datetime.now().isoformat(),
        "features": {
            "github_cloning": True,
            "commit_extraction": True,
            "release_generation": True,
            "markdown_output": True
        },
        "models_available": len(gitsage_service.get_available_models())
    }

async def process_repository_background(
    task_id: str,
    repo_url: str,
    commit_count: int,
    model_id: Optional[str],
    output_format: str
):
    """Background task to process repository."""
    import time
    from datetime import datetime

    try:
        # Update task status
        task_manager.update_task(
            task_id,
            status=ProcessingStatus.PROCESSING,
            message="Validating repository URL",
            started_at=datetime.now(),
            progress=5
        )

        # Validate and clone repository
        success, message, repo_path = await git_service.clone_repository(repo_url, task_id)

        if not success:
            raise Exception(message)

        # Store repo path for cleanup
        task_manager.update_task(task_id, repo_path=str(repo_path))

        # Get repository info
        task_manager.update_task(
            task_id,
            message="Extracting commit information",
            progress=20
        )

        repo_info = await git_service.get_repository_info(repo_path)

        # Extract commits
        success, message, commits_data = await git_service.extract_last_commits(repo_path, commit_count)

        if not success:
            raise Exception(message)

        task_manager.update_task(
            task_id,
            message=f"Found {len(commits_data) if commits_data else 0} commits",
            progress=40
        )

        # Generate release notes using GitSage
        task_manager.update_task(
            task_id,
            message="Generating release notes with GitSage...",
            progress=50
        )

        success, message, result = await gitsage_service.generate_release_notes(
            repo_path=repo_path,
            task_id=task_id,
            commit_count=commit_count,
            model_id=model_id,
            output_format=output_format
        )

        if not success:
            raise Exception(message)

        # Update task with success
        task_manager.update_task(
            task_id,
            status=ProcessingStatus.COMPLETED,
            message="Release notes generated successfully",
            progress=100,
            completed_at=datetime.now(),
            result=result
        )

    except Exception as e:
        # Update task with error
        task_manager.update_task(
            task_id,
            status=ProcessingStatus.FAILED,
            message="Processing failed",
            completed_at=datetime.now(),
            error_message=str(e),
            progress=0
        )

    finally:
        # Cleanup repository regardless of success/failure
        task = task_manager.get_task(task_id)
        if task and task.get("repo_path"):
            await git_service.cleanup_repository(Path(task["repo_path"]))

        # Schedule output cleanup (can be done later)
        # You might want to keep files for some time before cleanup
        # gitsage_service.cleanup_output(task_id)
