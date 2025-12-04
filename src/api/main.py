"""FastAPI application for GitSage Web UI."""

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles
import uvicorn
import os
from pathlib import Path
from dotenv import load_dotenv

from src.api.routes import api_router
from src.api.middleware.security import RateLimitMiddleware
from src.api.middleware.security import SecurityMiddleware

# Load environment variables
load_dotenv()

# Create FastAPI application
app = FastAPI(
    title="GitSage Web API",
    description="API for generating release notes from GitHub repositories using GitSage",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],  # React dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add custom middleware
app.add_middleware(RateLimitMiddleware)
app.add_middleware(SecurityMiddleware)

# Include API routes
app.include_router(api_router, prefix="/api")

# Mount static files (React build)
static_path = Path("/app/static/static")
if static_path.exists():
    app.mount("/static", StaticFiles(directory=str(static_path)), name="static")

@app.get("/")
async def root():
    """Serve React app."""
    index_path = Path("/app/static/index.html")
    if index_path.exists():
        return FileResponse(index_path)
    return {
        "message": "GitSage Web UI",
        "status": "running"
    }

@app.get("/{full_path:path}")
async def serve_react_app(full_path: str):
    """Serve React app for all non-API routes (SPA support)."""
    # Don't handle API routes
    if full_path.startswith("api/"):
        raise HTTPException(status_code=404, detail="API route not found")

    # Serve React app
    index_path = Path("/app/static/index.html")
    if index_path.exists():
        return FileResponse(index_path)
    raise HTTPException(status_code=404, detail="Page not found")

@app.get("/health")
async def health_check():
    """Detailed health check."""
    return {
        "status": "healthy",
        "service": "gitsage-web",
        "version": "1.0.0",
        "features": {
            "github_cloning": True,
            "commit_extraction": True,
            "release_generation": True,
            "markdown_output": True
        }
    }

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Global exception handler."""
    print(f"Global exception: {exc}")
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "detail": str(exc) if os.getenv("DEBUG") else "Something went wrong"
        }
    )

if __name__ == "__main__":
    uvicorn.run(
        "src.api.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
