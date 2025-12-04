"""Pydantic models for GitSage Web API."""

from pydantic import BaseModel, HttpUrl, Field
from typing import Optional, Dict, Any
from datetime import datetime
from enum import Enum

class ProcessingStatus(str, Enum):
    """Processing status enum."""
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"

class ProcessRepoRequest(BaseModel):
    """Request model for processing a repository."""
    repo_url: HttpUrl = Field(..., description="GitHub repository URL")
    commit_count: int = Field(default=20, ge=1, le=100, description="Number of commits to analyze")
    model_id: Optional[str] = Field(default=None, description="Bedrock model ID to use")
    output_format: str = Field(default="markdown", description="Output format (markdown only for now)")

    class Config:
        json_schema_extra = {
            "example": {
                "repo_url": "https://github.com/PatrickKalkman/gitsage",
                "commit_count": 20,
                "model_id": "arn:aws:bedrock:us-east-1:557690592597:inference-profile/us.meta.llama3-1-8b-instruct-v1:0",
                "output_format": "markdown"
            }
        }

class ProcessRepoResponse(BaseModel):
    """Response model for processing repository request."""
    task_id: str = Field(..., description="Unique task identifier")
    status: ProcessingStatus = Field(..., description="Current processing status")
    message: str = Field(..., description="Status message")
    repo_url: str = Field(..., description="Repository URL")
    created_at: datetime = Field(..., description="Task creation timestamp")

    class Config:
        json_schema_extra = {
            "example": {
                "task_id": "task_12345",
                "status": "pending",
                "message": "Repository processing started",
                "repo_url": "https://github.com/PatrickKalkman/gitsage",
                "created_at": "2025-01-08T10:30:00"
            }
        }

class TaskStatusResponse(BaseModel):
    """Response model for task status."""
    task_id: str = Field(..., description="Task ID")
    status: ProcessingStatus = Field(..., description="Current status")
    progress: int = Field(default=0, ge=0, le=100, description="Progress percentage")
    message: str = Field(..., description="Status message")
    created_at: datetime = Field(..., description="Task creation time")
    started_at: Optional[datetime] = Field(None, description="Processing start time")
    completed_at: Optional[datetime] = Field(None, description="Processing completion time")
    error_message: Optional[str] = Field(None, description="Error message if failed")
    result: Optional[Dict[str, Any]] = Field(None, description="Result data when completed")

    class Config:
        json_schema_extra = {
            "example": {
                "task_id": "task_12345",
                "status": "completed",
                "progress": 100,
                "message": "Release notes generated successfully",
                "created_at": "2025-01-08T10:30:00",
                "started_at": "2025-01-08T10:30:01",
                "completed_at": "2025-01-08T10:32:15",
                "result": {
                    "release_notes": "# Gitsage Release Notes...",
                    "file_path": "/downloads/task_12345.md",
                    "commit_count": 20,
                    "model_used": "meta.llama3-1-8b-instruct-v1:0"
                }
            }
        }

class DownloadResponse(BaseModel):
    """Response model for download endpoint."""
    filename: str = Field(..., description="Download filename")
    content: str = Field(..., description="File content")
    content_type: str = Field(..., description="Content type")

class ErrorResponse(BaseModel):
    """Error response model."""
    error: str = Field(..., description="Error type")
    message: str = Field(..., description="Error message")
    detail: Optional[str] = Field(None, description="Additional error details")

class AvailableModelsResponse(BaseModel):
    """Response model for available models."""
    models: list[Dict[str, str]] = Field(..., description="List of available models")

    class Config:
        json_schema_extra = {
            "example": {
                "models": [
                    {
                        "id": "arn:aws:bedrock:us-east-1:557690592597:inference-profile/us.meta.llama3-2-3b-instruct-v1:0",
                        "name": "Meta Llama 3.2 3B (Fast)",
                        "provider": "meta",
                        "size": "3B"
                    },
                    {
                        "id": "arn:aws:bedrock:us-east-1:557690592597:inference-profile/us.meta.llama3-1-8b-instruct-v1:0",
                        "name": "Meta Llama 3.1 8B (Balanced)",
                        "provider": "meta",
                        "size": "8B"
                    }
                ]
            }
        }
