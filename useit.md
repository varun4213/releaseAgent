# GitSage Web UI - Complete User Guide

## 🎯 Table of Contents

1. [What is GitSage Web UI?](#what-is-gitsage-web-ui)
2. [What Does It Achieve?](#what-does-it-achieve)
3. [Quick Start Guide](#quick-start-guide)
4. [Detailed Setup Instructions](#detailed-setup-instructions)
5. [How to Use the Web Interface](#how-to-use-the-web-interface)
6. [Architecture Overview](#architecture-overview)
7. [API Documentation](#api-documentation)
8. [Docker Configuration](#docker-configuration)
9. [AWS Bedrock Configuration](#aws-bedrock-configuration)
10. [Troubleshooting](#troubleshooting)
11. [Advanced Usage](#advanced-usage)
12. [Security Features](#security-features)
13. [Performance Considerations](#performance-considerations)
14. [Development Guide](#development-guide)

---

## What is GitSage Web UI?

GitSage Web UI is a **full-stack web application** that transforms the command-line GitSage tool into a user-friendly web interface. It allows users to generate professional release notes from any GitHub repository using advanced AI, without needing to use the command line.

### Key Components

1. **Frontend**: React + TypeScript web interface
2. **Backend**: FastAPI Python server
3. **AI Engine**: AWS Bedrock integration with Meta Llama models
4. **Git Operations**: Repository cloning and commit extraction
5. **Containerization**: Docker deployment

---

## What Does It Achieve?

### ✅ Complete Feature Set

#### For End Users
- **No Command Line Required**: Complete web-based interface
- **One-Click Processing**: Just paste a GitHub URL and generate release notes
- **Real-Time Updates**: Watch progress as your release notes are generated
- **Professional Output**: High-quality markdown release notes with statistics
- **Multiple Download Options**: View in browser, download as markdown, copy to clipboard
- **Mobile Responsive**: Works on desktop, tablet, and mobile devices

#### For Developers
- **Easy Deployment**: Single Docker command deployment
- **Production Ready**: Health checks, monitoring, security middleware
- **Scalable Architecture**: Designed for single-user with potential for multi-user expansion
- **Comprehensive API**: RESTful API with auto-generated documentation
- **Extensible**: Modular design for easy feature additions

### 🎨 User Experience

**Before (Command Line)**:
```bash
# Requires technical knowledge
git clone https://github.com/owner/repo
cd repo
gitsage generate --commits 20 --model llama-3-8b
# Navigate file system to find output
```

**After (Web Interface)**:
1. Open browser → http://localhost:8000
2. Paste URL → Select options
3. Click "Generate"
4. Download result

### 📊 Technical Achievements

| Feature | Status | Details |
|---------|--------|---------|
| Web Interface | ✅ Complete | React + TypeScript |
| GitHub Integration | ✅ Complete | Clone any public repository |
| Commit Extraction | ✅ Complete | Extract last N commits (1-100) |
| AI Processing | ✅ Complete | AWS Bedrock Meta Llama models |
| Release Notes Generation | ✅ Complete | Professional markdown output |
| Real-Time Progress | ✅ Complete | WebSocket-like polling |
| Download Functionality | ✅ Complete | Multiple formats |
| Docker Deployment | ✅ Complete | Single container |
| Health Monitoring | ✅ Complete | Health check endpoints |
| Security Middleware | ✅ Complete | Rate limiting + validation |
| API Documentation | ✅ Complete | Auto-generated at /docs |

---

## Quick Start Guide

### Prerequisites

1. **Docker** and **Docker Compose** installed
2. **AWS Account** with Bedrock access
3. **GitHub Account** (for public repositories)

### 3-Step Setup

#### Step 1: Configure AWS Credentials

Edit the `.env` file:

```bash
AWS_ACCESS_KEY_ID=your-access-key-id
AWS_SECRET_ACCESS_KEY=your-secret-access-key
AWS_DEFAULT_REGION=us-east-1
BEDROCK_MODEL_ID=arn:aws:bedrock:us-east-1:557690592597:inference-profile/us.meta.llama3-1-8b-instruct-v1:0
```

#### Step 2: Start the Application

```bash
./start.sh
```

#### Step 3: Open Browser

Navigate to: **http://localhost:8000**

### That's It! 🎉

The application is now running and ready to use.

---

## Detailed Setup Instructions

### System Requirements

#### Minimum Requirements
- **OS**: Linux, macOS, or Windows 10/11
- **RAM**: 2GB available
- **Storage**: 5GB free space
- **Network**: Internet connection for GitHub and AWS

#### Recommended Requirements
- **OS**: Ubuntu 22.04, macOS 13+, or Windows 11
- **RAM**: 4GB+ available
- **Storage**: 10GB+ free space
- **Network**: High-speed internet

### Software Installation

#### 1. Install Docker

**Ubuntu/Debian**:
```bash
sudo apt-get update
sudo apt-get install docker.io docker-compose
sudo usermod -aG docker $USER
# Log out and back in for group changes to take effect
```

**macOS**:
```bash
# Download Docker Desktop from https://docker.com
# Or use Homebrew:
brew install --cask docker
```

**Windows**:
- Download Docker Desktop from https://docker.com
- Install and enable WSL 2 backend

#### 2. Verify Installation

```bash
docker --version
# Should output: Docker version 20.x.x or higher

docker-compose --version
# Should output: docker-compose version 2.x.x or higher
```

### AWS Bedrock Configuration

#### Step 1: Create AWS Account

If you don't have an AWS account:
1. Go to https://aws.amazon.com
2. Click "Create an AWS Account"
3. Follow the registration process
4. Add a payment method

#### Step 2: Enable Bedrock Service

1. Log into AWS Console: https://console.aws.amazon.com
2. Navigate to **Bedrock** (or search "Bedrock")
3. Click **"Get started"** or **"Enable Bedrock"**
4. Accept terms and conditions

#### Step 3: Request Model Access

Bedrock models require explicit access:

1. In AWS Bedrock Console, go to **"Model access"**
2. Find the model you want to use:
   - **Meta Llama 3.2 3B** (Fast, good for testing)
   - **Meta Llama 3.1 8B** (Recommended - balanced)
   - **Meta Llama 3.1 70B** (High quality, slower)
3. Click **"Request access"**
4. Fill out the form (usually just acknowledge usage)
5. Wait for approval (usually instant)

#### Step 4: Create IAM User

For production, create an IAM user with limited permissions:

```bash
# AWS CLI (if installed)
aws iam create-user --user-name gitsage-user

# Or use AWS Console:
# 1. IAM → Users → "Create user"
# 2. Set user name: gitsage-user
# 3. Attach policy: AmazonBedrockServiceRolePolicy
```

#### Step 5: Create Access Keys

```bash
# AWS CLI
aws iam create-access-key --user-name gitsage-user

# Or AWS Console:
# 1. IAM → Users → gitsage-user
# 2. Security credentials → "Create access key"
# 3. Save Access Key ID and Secret Access Key
```

⚠️ **Important**: Save these credentials securely. You'll need them for the `.env` file.

### Environment Configuration

#### Create .env File

Copy the template and edit it:

```bash
# If .env doesn't exist, start.sh will create it
# Or manually create it:

cat > .env << 'EOF'
# AWS Bedrock Configuration
AWS_ACCESS_KEY_ID=your-access-key-id
AWS_SECRET_ACCESS_KEY=your-secret-access-key
AWS_SESSION_TOKEN=
AWS_DEFAULT_REGION=us-east-1

# Bedrock Model Configuration
BEDROCK_MODEL_ID=arn:aws:bedrock:us-east-1:557690592597:inference-profile/us.meta.llama3-1-8b-instruct-v1:0
BEDROCK_REGION=us-east-1

# Application Configuration
DEBUG=false
LOG_LEVEL=info
EOF
```

#### Environment Variables Explained

| Variable | Required | Description | Example |
|----------|----------|-------------|---------|
| `AWS_ACCESS_KEY_ID` | Yes | AWS access key | `AKIA...` |
| `AWS_SECRET_ACCESS_KEY` | Yes | AWS secret key | `abcd...` |
| `AWS_SESSION_TOKEN` | No | Temporary session token | Empty for long-term keys |
| `AWS_DEFAULT_REGION` | Yes | AWS region | `us-east-1` |
| `BEDROCK_MODEL_ID` | Yes | Model ARN | See models below |
| `BEDROCK_REGION` | Yes | Bedrock region | `us-east-1` |
| `DEBUG` | No | Enable debug mode | `false` |
| `LOG_LEVEL` | No | Logging level | `info` |

#### Available Bedrock Models

| Model ID | Name | Speed | Quality | Use Case |
|----------|------|-------|---------|----------|
| `arn:aws:bedrock:us-east-1:557690592597:inference-profile/us.meta.llama3-2-3b-instruct-v1:0` | Meta Llama 3.2 3B | ⚡⚡⚡ | ⭐⭐ | Testing, quick results |
| `arn:aws:bedrock:us-east-1:557690592597:inference-profile/us.meta.llama3-1-8b-instruct-v1:0` | Meta Llama 3.1 8B | ⚡⚡ | ⭐⭐⭐ | **Recommended** - Balanced |
| `arn:aws:bedrock:us-east-1:557690592597:inference-profile/us.meta.llama3-1-70b-instruct-v1:0` | Meta Llama 3.1 70B | ⚡ | ⭐⭐⭐⭐ | High-quality results |

---

## How to Use the Web Interface

### Opening the Application

1. Ensure Docker container is running
2. Open web browser (Chrome, Firefox, Safari, Edge)
3. Navigate to: `http://localhost:8000`
4. You should see the GitSage loading screen, then the main interface

### Main Interface Layout

```
┌─────────────────────────────────────────────────────────────┐
│  GitSage - AI Release Notes Generator                       │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  [GitHub Repository URL Input Field]                       │
│                                                             │
│  Number of Commits: [20 ▼]                                 │
│  AI Model: [Meta Llama 3.1 8B (Balanced) ▼]               │
│                                                             │
│  [Generate Release Notes Button]                           │
│                                                             │
│  Status: Ready                                             │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Step-by-Step Usage

#### Step 1: Enter Repository URL

In the **"GitHub Repository URL"** field, enter any public GitHub repository URL.

**Valid Examples**:
- `https://github.com/microsoft/vscode`
- `https://github.com/facebook/react`
- `https://github.com/PatrickKalkman/gitsage`
- `https://github.com/python/cpython`

**Invalid Examples** (will be rejected):
- `https://github.com/private-repo` (private repositories not supported)
- `https://gitlab.com/microsoft/vscode` (only GitHub supported)
- `https://github.com/microsoft` (must be a repository, not a user)

#### Step 2: Configure Options

**Number of Commits**
- Range: 1-100
- Default: 20
- Recommendation: 10-50 for best results
- Larger values take longer to process

**AI Model Selection**
- Choose from available Bedrock models
- See "Available Bedrock Models" section above
- **Recommendation**: Meta Llama 3.1 8B for balanced speed and quality

#### Step 3: Generate Release Notes

Click the **"Generate Release Notes"** button.

The system will:
1. Validate the repository URL
2. Clone the repository
3. Extract commits
4. Analyze with AI
5. Generate release notes

#### Step 4: Monitor Progress

You'll see real-time updates:

```
Processing Status
┌─────────────────────────────────────────┐
│ ✓ Repository URL validated              │
│ ⏳ Cloning repository...               │
│ ⏳ Extracting commits...               │
│ ⏳ Analyzing with AI...                │
│ ⏳ Generating release notes...         │
│                                        │
│ Progress: 75%                          │
└─────────────────────────────────────────┘
```

#### Step 5: View Results

Once complete, you'll see:

```
Generated Release Notes
┌─────────────────────────────────────────┐
│ # Release Notes for vscode             │
│                                         │
│ ## Summary                             │
│ This release includes 20 new features  │
│ and improvements...                    │
│                                         │
│ [Download] [Copy] [View Raw]           │
│                                         │
│ Statistics:                            │
│ - Commits analyzed: 20                 │
│ - API changes: 3                       │
│ - Breaking changes: 0                  │
│                                         │
│ [Generate New Release Notes]           │
└─────────────────────────────────────────┘
```

#### Step 6: Download or Share

**Download as Markdown**
- Click **"Download"** button
- File saved as `release_notes_<timestamp>.md`

**Copy to Clipboard**
- Click **"Copy"** button
- Paste anywhere (GitHub, Slack, email)

**View Raw Markdown**
- Click **"View Raw"** to see unformatted markdown
- Useful for debugging or manual editing

### Workflow Example

Let's walk through generating release notes for the `microsoft/vscode` repository:

1. **Enter URL**: `https://github.com/microsoft/vscode`
2. **Commits**: 20 (default)
3. **Model**: Meta Llama 3.1 8B (recommended)
4. **Click**: "Generate Release Notes"
5. **Wait**: 2-3 minutes for processing
6. **Result**: Professional release notes with:
   - Summary of changes
   - Categorized features
   - Statistics and metrics
   - Breaking changes (if any)
   - Recommended actions

---

## Architecture Overview

### System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Client (Browser)                        │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  React + TypeScript Frontend                        │    │
│  │  - Repository URL Form                              │    │
│  │  - Real-time Status Updates                         │    │
│  │  - Results Display                                  │    │
│  │  - Download Functionality                           │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────┬───────────────────────────────────────┘
                      │ HTTP/WebSocket
┌─────────────────────▼───────────────────────────────────────┐
│                 FastAPI Backend                             │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  API Endpoints                                      │    │
│  │  - POST /api/process-repo                           │    │
│  │  - GET /api/status/{task_id}                        │    │
│  │  - GET /api/download/{task_id}                      │    │
│  │  - GET /api/models                                  │    │
│  └─────────────────────────────────────────────────────┘    │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Middleware                                         │    │
│  │  - CORS                                             │    │
│  │  - Security (Input Validation)                      │    │
│  │  - Rate Limiting                                    │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────┬───────────────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────────────┐
│                Services Layer                               │
│  ┌─────────────────────┐  ┌──────────────────────────┐      │
│  │  Git Service        │  │  GitSage Service         │      │
│  │                     │  │                          │      │
│  │  - Clone repos      │  │  - AWS Bedrock client    │      │
│  │  - Extract commits  │  │  - Meta Llama models     │      │
│  │  - Cleanup          │  │  - Release note gen      │      │
│  └─────────────────────┘  └──────────────────────────┘      │
└─────────────────────┬───────────────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────────────┐
│              External Services                              │
│  ┌─────────────────────┐  ┌──────────────────────────┐      │
│  │  GitHub.com         │  │  AWS Bedrock             │      │
│  │                     │  │                          │      │
│  │  - Repository data  │  │  - AI inference          │      │
│  │  - Git operations   │  │  - LLM processing        │      │
│  └─────────────────────┘  └──────────────────────────┘      │
└─────────────────────────────────────────────────────────────┘
```

### Component Details

#### Frontend (React + TypeScript)

**Location**: `src/ui/src/`

**Key Files**:
- `App.tsx` - Main application component
- `components/RepoInputForm.tsx` - Repository input form
- `components/ProcessingStatus.tsx` - Real-time status display
- `components/ReleaseNotesDisplay.tsx` - Results viewer
- `services/api.ts` - API client
- `types/api.ts` - TypeScript definitions

**Features**:
- Responsive design (mobile + desktop)
- Real-time updates via polling
- Form validation
- Error handling
- Download functionality

#### Backend (FastAPI + Python)

**Location**: `src/api/`

**Key Files**:
- `main.py` - Application entry point, static file serving
- `routes.py` - REST API endpoints
- `models.py` - Pydantic data models
- `middleware/security.py` - Security + rate limiting
- `services/git_service.py` - GitHub integration
- `services/gitsage_service.py` - AI integration

**Features**:
- Async/await support
- Automatic API documentation
- Background task processing
- In-memory task storage
- Health checks
- Security middleware

#### Git Service

**Responsibilities**:
- Clone GitHub repositories
- Extract commit information
- Calculate repository size
- Cleanup temporary files

**Key Functions**:
```python
async def clone_repository(url: str, task_id: str) -> Tuple[bool, str, Path]
async def extract_last_commits(path: Path, count: int) -> Tuple[bool, str, List[dict]]
async def get_repository_info(path: Path) -> dict
async def cleanup_repository(path: Path) -> None
```

#### GitSage Service

**Responsibilities**:
- Integrate with AWS Bedrock
- Generate release notes using AI
- Manage AI model configurations
- Format output

**Key Functions**```python
async def generate_release_notes(repo_path: Path, task_id: str, ...) -> Tuple[bool, str, dict]
def get_available_models() -> List[dict]
```

### Data Flow

```
User Input
    ↓
1. URL Validation
    ↓
2. Git Clone
    ↓
3. Commit Extraction
    ↓
4. AI Analysis (Bedrock)
    ↓
5. Result Generation
    ↓
6. Display to User
```

### Storage

**Temporary Storage** (auto-cleaned):
- Cloned repositories: `/tmp/gitsage-{task_id}/`
- Deleted after processing completes

**Output Storage** (persistent):
- Generated release notes: `/app/output/`
- Kept for downloads

**Container Volumes**:
- `./temp` → `/tmp` (repository clones)
- `./output` → `/app/output` (generated files)
- `./.env` → `/app/.env` (configuration)

---

## API Documentation

### Base URL

```
http://localhost:8000
```

### Authentication

Currently, no authentication is required. The API is designed for single-user local use.

### Endpoints

#### 1. Process Repository

**Endpoint**: `POST /api/process-repo`

**Description**: Start processing a GitHub repository

**Request Body**:
```json
{
  "repo_url": "https://github.com/owner/repo",
  "commit_count": 20,
  "model_id": "arn:aws:bedrock:us-east-1:557690592597:inference-profile/us.meta.llama3-1-8b-instruct-v1:0",
  "output_format": "markdown"
}
```

**Response**:
```json
{
  "task_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "status": "pending",
  "message": "Repository processing started",
  "repo_url": "https://github.com/owner/repo",
  "created_at": "2025-12-04T12:00:00Z"
}
```

**Example**:
```bash
curl -X POST http://localhost:8000/api/process-repo \
  -H "Content-Type: application/json" \
  -d '{
    "repo_url": "https://github.com/microsoft/vscode",
    "commit_count": 20,
    "model_id": "arn:aws:bedrock:us-east-1:557690592597:inference-profile/us.meta.llama3-1-8b-instruct-v1:0",
    "output_format": "markdown"
  }'
```

#### 2. Get Task Status

**Endpoint**: `GET /api/status/{task_id}`

**Description**: Check the status of a processing task

**Response**:
```json
{
  "task_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "status": "processing",
  "progress": 50,
  "message": "Generating release notes with GitSage...",
  "created_at": "2025-12-04T12:00:00Z",
  "started_at": "2025-12-04T12:00:05Z",
  "completed_at": null,
  "error_message": null,
  "result": null
}
```

**Status Values**:
- `pending` - Task created, waiting to start
- `processing` - Currently executing
- `completed` - Successfully finished
- `failed` - Error occurred

**Example**:
```bash
curl http://localhost:8000/api/status/a1b2c3d4-e5f6-7890-abcd-ef1234567890
```

#### 3. Download Release Notes

**Endpoint**: `GET /api/download/{task_id}`

**Description**: Download generated release notes as Markdown file

**Response**: Markdown file (text/markdown)

**Example**:
```bash
curl http://localhost:8000/api/download/a1b2c3d4-e5f6-7890-abcd-ef1234567890 \
  -o release-notes.md
```

#### 4. Get Available Models

**Endpoint**: `GET /api/models`

**Description**: List all available AI models

**Response**:
```json
{
  "models": [
    {
      "id": "arn:aws:bedrock:us-east-1:557690592597:inference-profile/us.meta.llama3-2-3b-instruct-v1:0",
      "name": "Meta Llama 3.2 3B (Fast)",
      "provider": "meta",
      "size": "3B",
      "description": "Fastest option, good for testing"
    },
    {
      "id": "arn:aws:bedrock:us-east-1:557690592597:inference-profile/us.meta.llama3-1-8b-instruct-v1:0",
      "name": "Meta Llama 3.1 8B (Balanced)",
      "provider": "meta",
      "size": "8B",
      "description": "Good balance of speed and quality"
    }
  ]
}
```

**Example**:
```bash
curl http://localhost:8000/api/models | jq
```

#### 5. Health Check

**Endpoint**: `GET /health`

**Description**: Check if the API is healthy

**Response**:
```json
{
  "status": "healthy",
  "service": "gitsage-web",
  "version": "1.0.0",
  "features": {
    "github_cloning": true,
    "commit_extraction": true,
    "release_generation": true,
    "markdown_output": true
  }
}
```

**Example**:
```bash
curl http://localhost:8000/health
```

### Interactive API Documentation

FastAPI provides auto-generated interactive documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

These pages allow you to:
- View all endpoints
- Test endpoints directly in browser
- See request/response schemas
- Generate client code

---

## Docker Configuration

### Dockerfile Overview

**Location**: `Dockerfile`

**Base Image**: `ubuntu:22.04`

**Multi-Stage Build**:
1. **Base stage**: System dependencies (Python, Node.js, Git)
2. **Python stage**: Dependencies and package installation
3. **Frontend stage**: React build
4. **Final stage**: Production-ready image

### Build Process

```dockerfile
# Stage 1: Base system
FROM ubuntu:22.04
→ Install Python 3.10, Node.js 18, Git

# Stage 2: Python environment
→ Set up virtual environment
→ Install UV package manager
→ Install Python dependencies

# Stage 3: Frontend build
→ Install npm dependencies
→ Build React application

# Stage 4: Final assembly
→ Copy built files
→ Configure user
→ Set health checks
```

### Key Configuration

**Environment Variables**:
- `PYTHONUNBUFFERED=1` - Real-time log output
- `PYTHONPATH=/app/src` - Python module path
- `PATH` - Includes virtual environment and UV

**Exposed Ports**:
- `8000` - HTTP server

**Health Check**:
```dockerfile
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
  CMD curl -f http://localhost:8000/health || exit 1
```

**User**:
- Runs as non-root user `app`
- User ID: 1000+

### Docker Compose

**Location**: `docker-compose.yml`

**Services**:
- `gitsage-web` - Main application container

**Ports**:
- `8000:8000` - HTTP

**Volumes**:
- `./.env:/app/.env:ro` - Configuration (read-only)
- `./temp:/tmp` - Temporary files
- `./output:/app/output` - Generated files

**Resource Limits**:
- Memory: 512MB - 2GB
- CPU: 0.25 - 1.0 cores

### Build Commands

**Build the image**:
```bash
docker-compose build
```

**Build with no cache**:
```bash
docker-compose build --no-cache
```

**Build specific service**:
```bash
docker-compose build gitsage-web
```

### Run Commands

**Start in background**:
```bash
docker-compose up -d
```

**Start in foreground** (see logs):
```bash
docker-compose up
```

**Start with rebuild**:
```bash
docker-compose up --build
```

**Restart**:
```bash
docker-compose restart
```

**Stop**:
```bash
docker-compose down
```

**Stop and remove volumes**:
```bash
docker-compose down -v
```

### Viewing Logs

**All logs**:
```bash
docker-compose logs
```

**Follow logs** (real-time):
```bash
docker-compose logs -f
```

**Last N lines**:
```bash
docker-compose logs --tail=100
```

**Specific service**:
```bash
docker-compose logs gitsage-web
```

**Logs with timestamps**:
```bash
docker-compose logs -t
```

### Container Management

**Check status**:
```bash
docker-compose ps
```

**Check resource usage**:
```bash
docker stats
```

**Execute command in container**:
```bash
docker-compose exec gitsage-web bash
```

**Check running processes**:
```bash
docker-compose exec gitsage-web ps aux
```

### Troubleshooting Docker

**Container won't start**:
```bash
# Check logs
docker-compose logs

# Check port conflicts
netstat -tulpn | grep 8000

# Check disk space
df -h
```

**Build fails**:
```bash
# Clean build cache
docker system prune -a

# Rebuild without cache
docker-compose build --no-cache
```

**Out of memory**:
```bash
# Check memory usage
docker stats --no-stream

# Increase Docker Desktop memory limit
# Settings → Resources → Memory → Increase to 4GB+
```

---

## AWS Bedrock Configuration

### Understanding AWS Bedrock

AWS Bedrock is a fully managed service that provides access to foundation models (FMs) from various AI companies, including Meta, Anthropic, and others. GitSage Web UI uses Bedrock to access Meta's Llama models for generating release notes.

### Pricing

**Important**: AWS Bedrock usage incurs costs. As of 2024:

- **Input tokens**: ~$0.0003 per 1K tokens
- **Output tokens**: ~$0.0004 per 1K tokens
- **Average request**: $0.01 - $0.10 per repository

**Cost Estimation**:
- Small repo (20 commits): ~$0.02
- Medium repo (50 commits): ~$0.05
- Large repo (100 commits): ~$0.10

**Cost Control**:
- Limit commit count (default: 20)
- Use smaller models (3B) for testing
- Monitor AWS billing dashboard

### Setting Up Bedrock

#### Method 1: AWS Console (Recommended)

**Step 1: Access Bedrock**

1. Log into AWS Console: https://console.aws.amazon.com
2. Search for "Bedrock" in services
3. Click on "Amazon Bedrock"

**Step 2: Enable Bedrock**

If not already enabled:
1. Click "Get started" or "Enable Amazon Bedrock"
2. Review and accept AWS terms
3. Click "Enable model access"

**Step 3: Request Model Access**

1. Click "Model access" in left sidebar
2. Find the model you want:
   - Amazon Titan Text G1 - Lite
   - Meta Llama 3.2 3B Instruct
   - Meta Llama 3.1 8B Instruct
   - Meta Llama 3.1 70B Instruct
3. Click "Request access"
4. Fill out the form:
   - Intended use: "Generating release notes from code commits"
   - No sensitive data: Yes
5. Click "Submit"
6. **Approval is usually instant**

**Step 4: Verify Access**

1. Go to "Chat" in Bedrock console
2. Select a model from dropdown
3. If you can chat with it, access is granted

#### Method 2: AWS CLI

**Install AWS CLI**:
```bash
# Linux/macOS
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
unzip awscliv2.zip
sudo ./aws/install

# macOS
brew install awscli

# Verify
aws --version
```

**Configure Credentials**:
```bash
aws configure
# AWS Access Key ID: YOUR_KEY
# AWS Secret Access Key: YOUR_SECRET
# Default region name: us-east-1
# Default output format: json
```

**Enable Bedrock**:
```bash
# Enable Bedrock (requires permissions)
aws bedrock create-model-access --region us-east-1

# Note: Full CLI support for Bedrock is limited
# Use console for model access requests
```

### IAM Permissions

#### Required Permissions

For the IAM user running GitSage:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "bedrock:InvokeModel",
        "bedrock:InvokeModelWithResponseStream"
      ],
      "Resource": [
        "arn:aws:bedrock:us-east-1::foundation-model/meta.llama3-2-3b-instruct-v1:0",
        "arn:aws:bedrock:us-east-1::foundation-model/meta.llama3-1-8b-instruct-v1:0",
        "arn:aws:bedrock:us-east-1::foundation-model/meta.llama3-1-70b-instruct-v1:0"
      ]
    },
    {
      "Effect": "Allow",
      "Action": [
        "bedrock:GetFoundationModel"
      ],
      "Resource": "*"
    }
  ]
}
```

**Attach Policy**:

AWS Console:
1. IAM → Users → Your User
2. Permissions → Add permissions → Attach policies
3. Create policy → JSON → Paste above
4. Name: `GitSage-Bedrock-Access`
5. Create
6. Attach to user

### Model Configuration

#### Model IDs

**Meta Llama 3.2 3B Instruct**:
```
arn:aws:bedrock:us-east-1::foundation-model/meta.llama3-2-3b-instruct-v1:0
```

**Meta Llama 3.1 8B Instruct** (Recommended):
```
arn:aws:bedrock:us-east-1::foundation-model/meta.llama3-1-8b-instruct-v1:0
```

**Meta Llama 3.1 70B Instruct**:
```
arn:aws:bedrock:us-east-1::foundation-model/meta.llama3-1-70b-instruct-v1:0
```

#### Model Comparison

| Feature | Llama 3.2 3B | Llama 3.1 8B | Llama 3.1 70B |
|---------|--------------|--------------|---------------|
| Speed | ⚡⚡⚡ Very Fast | ⚡⚡ Fast | ⚡ Moderate |
| Quality | ⭐⭐ Good | ⭐⭐⭐ Very Good | ⭐⭐⭐⭐ Excellent |
| Context Window | 128K tokens | 128K tokens | 128K tokens |
| Cost | $ | $$ | $$$ |
| Best For | Testing, Demos | Production Use | High Quality |
| Commits/day* | ~1000 | ~500 | ~200 |

*Approximate, depends on commit count and repository size

#### Choosing the Right Model

**For Testing/Development**:
- Use: **Llama 3.2 3B**
- Benefits: Fast, low cost
- Drawbacks: Lower quality

**For Production Use** (Recommended):
- Use: **Llama 3.1 8B**
- Benefits: Good balance of speed and quality
- Recommended for most use cases

**For High-Quality Results**:
- Use: **Llama 3.1 70B**
- Benefits: Best output quality
- Drawbacks: Slower, more expensive

### Environment Configuration

**Required Variables in .env**:

```bash
# AWS Credentials
AWS_ACCESS_KEY_ID=AKIA...
AWS_SECRET_ACCESS_KEY=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
AWS_DEFAULT_REGION=us-east-1

# Model Configuration
BEDROCK_MODEL_ID=arn:aws:bedrock:us-east-1::foundation-model/meta.llama3-1-8b-instruct-v1:0
BEDROCK_REGION=us-east-1
```

**Using Profiles**:

If you have multiple AWS profiles:

```bash
# In .env
AWS_ACCESS_KEY_ID=your-key
AWS_SECRET_ACCESS_KEY=your-secret
AWS_DEFAULT_REGION=us-east-1
AWS_PROFILE=gitsage  # Optional
```

**Using IAM Roles** (EC2/ECS):

```bash
# No credentials needed in .env
# Attach IAM role to instance/container
AWS_DEFAULT_REGION=us-east-1
```

### Troubleshooting Bedrock

#### Common Issues

**"Access Denied" Error**:
- Model not requested/approved
- **Fix**: Request model access in console

**"Credentials Error"**:
- Invalid or missing AWS credentials
- **Fix**: Check .env file, verify credentials

**"Region Not Supported"**:
- Bedrock not available in region
- **Fix**: Use us-east-1 or us-west-2

**"Model Not Found"**:
- Incorrect model ID
- **Fix**: Use exact model IDs from above

**High Costs**:
- Using large models unnecessarily
- **Fix**: Switch to 3B or 8B model

**Slow Performance**:
- Large model selected
- **Fix**: Use smaller model (3B/8B)

#### Debugging Commands

**Test AWS Credentials**:
```bash
aws sts get-caller-identity
```

**List Available Models**:
```bash
aws bedrock list-foundation-models --region us-east-1
```

**Test Model Access**:
```bash
# Use AWS Console chat interface
# Or check with CLI (limited support)
```

#### Monitoring Costs

**AWS Billing Dashboard**:
1. AWS Console → Billing
2. Cost and Usage Reports
3. Filter by Service: "Amazon Bedrock"

**CloudWatch Metrics**:
1. CloudWatch → Metrics → AWS/Bedrock
2. View invocation counts and costs

**Set Up Billing Alerts**:
1. Billing → Budgets
2. Create budget → Set amount threshold
3. Set alert at 80% of budget

### Security Best Practices

**Credentials**:
- Never commit .env to version control
- Use IAM with minimal permissions
- Rotate credentials regularly

**Model Access**:
- Only request access to needed models
- Monitor usage in CloudWatch
- Set up cost budgets

**Network**:
- Use HTTPS only (automatic with AWS)
- Consider VPC endpoints for production

---

## Troubleshooting

### Common Issues and Solutions

#### 1. Application Won't Start

**Symptoms**:
- Docker container exits immediately
- Port 8000 not responding
- `docker-compose up` fails

**Solutions**:

**Check Docker is running**:
```bash
docker info
# Should show Docker information

# If not, start Docker
# Windows/macOS: Start Docker Desktop
# Linux: sudo systemctl start docker
```

**Check port availability**:
```bash
# Linux/macOS
lsof -i :8000
netstat -tulpn | grep 8000

# Windows
netstat -ano | findstr :8000
```

**View container logs**:
```bash
docker-compose logs
```

**Check .env file**:
```bash
cat .env
# Verify AWS credentials are set
```

**Restart with clean state**:
```bash
docker-compose down -v
docker-compose up --build
```

#### 2. Web Interface Shows Loading Forever

**Symptoms**:
- Page loads but shows spinner
- Static files (CSS/JS) return 404
- Console shows network errors

**Solutions**:

**Check static files exist**:
```bash
docker exec -i gitsage-gitsage-web-1 ls -la /app/static/static/js/
# Should show main.XXX.js file
```

**Verify mount path**:
```bash
docker-compose exec -i gitsage-gitsage-web-1 ls -la /static/
# Should show js/ and css/ directories
```

**Check permissions**:
```bash
docker-compose exec -i gitsage-gitsage-web-1 ls -la /app/static/static/
# Files should be readable
```

**Force rebuild**:
```bash
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

#### 3. Repository Processing Fails

**Symptoms**:
- Error: "Repository not found"
- Error: "Git clone failed"
- Processing stops at "Cloning repository"

**Solutions**:

**Check repository URL**:
- Must be public
- Must be on github.com
- Must be valid format: `https://github.com/owner/repo`

**Test repository accessibility**:
```bash
curl -I https://github.com/owner/repo
# Should return 200 OK
```

**Check repository size**:
- GitSage has 200MB limit
- Large repositories (>200MB) will be rejected
- Try with smaller commits count

**Network connectivity**:
```bash
# Test GitHub access
curl -L https://github.com
```

**View detailed logs**:
```bash
docker-compose logs gitsage-web | grep -i error
```

#### 4. AWS Bedrock Errors

**Symptoms**:
- "Access Denied"
- "Model not found"
- "Credentials invalid"
- AI processing fails

**Solutions**:

**Check model access**:
1. AWS Console → Bedrock → Model access
2. Verify model is "Available" (not "Pending")
3. If "Pending", click "Request access"

**Verify credentials**:
```bash
# In container
docker-compose exec gitsage-web bash
python3 -c "
import boto3
import os
print('AWS Access Key ID:', os.getenv('AWS_ACCESS_KEY_ID')[:10] + '...')
print('Region:', os.getenv('AWS_DEFAULT_REGION'))
"

# Test AWS credentials
aws sts get-caller-identity
```

**Check region**:
- Bedrock is only in certain regions
- Use: `us-east-1` or `us-west-2`
- Verify region in AWS Console

**Review IAM permissions**:
- User must have `bedrock:InvokeModel` permission
- See "IAM Permissions" section

**Test model directly**:
1. AWS Console → Bedrock → Chat
2. Select model
3. Try sending a message
4. If it works, credentials are OK

#### 5. Slow Performance

**Symptoms**:
- Processing takes >10 minutes
- Application responds slowly
- High CPU/memory usage

**Solutions**:

**Choose smaller model**:
- Use Llama 3.2 3B instead of 70B
- See "Model Comparison" section

**Reduce commit count**:
- Use 10-20 commits instead of 100
- Processing time scales linearly

**Check resources**:
```bash
docker stats
# Check CPU and memory usage
```

**Increase Docker resources**:
- Docker Desktop → Settings → Resources
- Increase Memory to 4GB+
- Increase CPU to 2+ cores

**Monitor network**:
- Slow GitHub clones indicate network issues
- Check internet connection speed

#### 6. Out of Memory

**Symptoms**:
- Container restarts unexpectedly
- "Out of memory" in logs
- System becomes slow

**Solutions**:

**Increase Docker memory**:
- Settings → Resources → Memory → 4GB or higher

**Reduce model size**:
- Use smaller AI models
- Process fewer commits

**Monitor usage**:
```bash
docker stats --no-stream
# Watch memory column
```

**Clean up**:
```bash
docker system prune -a
# Remove unused containers and images
```

#### 7. Download Fails

**Symptoms**:
- Download button does nothing
- 404 error on download endpoint
- File not found

**Solutions**:

**Check task status**:
```bash
curl http://localhost:8000/api/status/{task_id}
# Must show status: "completed"
```

**Verify output directory**:
```bash
ls -la ./output/
# Should contain generated files
```

**Check file permissions**:
```bash
chmod 644 ./output/*.md
```

**View download logs**:
```bash
docker-compose logs gitsage-web | grep download
```

### Log Analysis

**Where to Find Logs**:

**Docker Compose Logs**:
```bash
# All services
docker-compose logs

# Specific service
docker-compose logs gitsage-web

# Follow mode (real-time)
docker-compose logs -f

# Last N lines
docker-compose logs --tail=100
```

**Inside Container**:
```bash
# Execute shell
docker-compose exec gitsage-web bash

# View application logs
tail -f /app/logs/app.log

# Check uvicorn access logs
tail -f /var/log/uvicorn/access.log
```

**Common Log Patterns**:

**Successfully Started**:
```
INFO: Started server process [1]
INFO: Uvicorn running on http://0.0.0.0:8000
```

**Processing Repository**:
```
INFO: Processing repository: https://github.com/owner/repo
INFO: Cloning repository...
INFO: Extracting commits...
INFO: Generating release notes...
```

**Errors**:
```
ERROR: Exception in ASGI application
ERROR: Task failed: Repository not found
ERROR: AWS credentials not found
```

### Getting Help

**Check Documentation**:
- README.md - Basic setup
- WEB_UI_GUIDE.md - Detailed usage
- PROJECT_SUMMARY.md - Architecture
- API Docs - http://localhost:8000/docs

**View Logs**:
```bash
docker-compose logs > logs.txt
# Send logs.txt if asking for help
```

**Debug Mode**:
Set in `.env`:
```bash
DEBUG=true
LOG_LEVEL=debug
```

Then restart:
```bash
docker-compose down
docker-compose up -d
```

**Community Support**:
- GitHub Issues: Report bugs
- Stack Overflow: Tag with `gitsage`, `fastapi`, `react`

---

## Advanced Usage

### Using the API Programmatically

#### Python Example

```python
import requests
import time

# Start processing
response = requests.post('http://localhost:8000/api/process-repo', json={
    'repo_url': 'https://github.com/microsoft/vscode',
    'commit_count': 20,
    'model_id': 'arn:aws:bedrock:us-east-1::foundation-model/meta.llama3-1-8b-instruct-v1:0',
    'output_format': 'markdown'
})

task_id = response.json()['task_id']

# Poll for completion
while True:
    status = requests.get(f'http://localhost:8000/api/status/{task_id}').json()

    if status['status'] == 'completed':
        print("Release notes generated!")
        break
    elif status['status'] == 'failed':
        print(f"Error: {status['error_message']}")
        break

    time.sleep(2)

# Download results
download = requests.get(f'http://localhost:8000/api/download/{task_id}')
with open('release-notes.md', 'w') as f:
    f.write(download.text)
```

#### JavaScript/Node.js Example

```javascript
const fetch = require('node-fetch');

// Start processing
const response = await fetch('http://localhost:8000/api/process-repo', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({
        repo_url: 'https://github.com/facebook/react',
        commit_count: 20,
        model_id: 'arn:aws:bedrock:us-east-1::foundation-model/meta.llama3-1-8b-instruct-v1:0',
        output_format: 'markdown'
    })
});

const {task_id} = await response.json();

// Poll for completion
let status;
do {
    const statusResponse = await fetch(`http://localhost:8000/api/status/${task_id}`);
    status = await statusResponse.json();

    if (status.status === 'completed') {
        console.log('Release notes generated!');
        break;
    } else if (status.status === 'failed') {
        console.log(`Error: ${status.error_message}`);
        break;
    }

    await new Promise(resolve => setTimeout(resolve, 2000));
} while (status.status === 'processing');

// Download results
const downloadResponse = await fetch(`http://localhost:8000/api/download/${task_id}`);
const releaseNotes = await downloadResponse.text();
console.log(releaseNotes);
```

#### Bash/Curl Example

```bash
#!/bin/bash

# Start processing
TASK_ID=$(curl -s -X POST http://localhost:8000/api/process-repo \
  -H "Content-Type: application/json" \
  -d '{"repo_url":"https://github.com/owner/repo","commit_count":20,"model_id":"arn:aws:bedrock:us-east-1::foundation-model/meta.llama3-1-8b-instruct-v1:0","output_format":"markdown"}' | jq -r '.task_id')

echo "Task ID: $TASK_ID"

# Poll for completion
while true; do
  STATUS=$(curl -s http://localhost:8000/api/status/$TASK_ID | jq -r '.status')
  echo "Status: $STATUS"

  if [ "$STATUS" = "completed" ]; then
    echo "Release notes generated!"
    break
  elif [ "$STATUS" = "failed" ]; then
    echo "Failed!"
    exit 1
  fi

  sleep 2
done

# Download
curl -s http://localhost:8000/api/download/$TASK_ID -o release-notes.md
echo "Downloaded to release-notes.md"
```

### Batch Processing

Process multiple repositories:

```python
import requests
from concurrent.futures import ThreadPoolExecutor
import time

def process_repo(repo_url):
    # Start processing
    response = requests.post('http://localhost:8000/api/process-repo', json={
        'repo_url': repo_url,
        'commit_count': 20,
        'model_id': '...',
        'output_format': 'markdown'
    })
    task_id = response.json()['task_id']

    # Wait for completion
    while True:
        status = requests.get(f'http://localhost:8000/api/status/{task_id}').json()
        if status['status'] == 'completed':
            # Download
            download = requests.get(f'http://localhost:8000/api/download/{task_id}')
            filename = repo_url.split('/')[-1] + '.md'
            with open(filename, 'w') as f:
                f.write(download.text)
            return f"✓ {repo_url}"
        elif status['status'] == 'failed':
            return f"✗ {repo_url}: {status['error_message']}"
        time.sleep(2)

# List of repositories
repos = [
    'https://github.com/microsoft/vscode',
    'https://github.com/facebook/react',
    'https://github.com/python/cpython'
]

# Process with limited concurrency
with ThreadPoolExecutor(max_workers=3) as executor:
    results = list(executor.map(process_repo, repos))

for result in results:
    print(result)
```

### Custom Model Configuration

Add custom models to `src/api/services/gitsage_service.py`:

```python
AVAILABLE_MODELS = [
    {
        "id": "arn:aws:bedrock:us-east-1::foundation-model/meta.llama3-2-3b-instruct-v1:0",
        "name": "Meta Llama 3.2 3B (Fast)",
        "provider": "meta",
        "size": "3B",
        "description": "Fastest option, good for testing",
        "max_tokens": 4096,
        "temperature": 0.7
    },
    {
        "id": "arn:aws:bedrock:us-east-1::foundation-model/meta.llama3-1-8b-instruct-v1:0",
        "name": "Meta Llama 3.1 8B (Balanced)",
        "provider": "meta",
        "size": "8B",
        "description": "Good balance of speed and quality",
        "max_tokens": 8192,
        "temperature": 0.7
    },
    # Add custom models here
    {
        "id": "arn:aws:bedrock:us-east-1::foundation-model/anthropic.claude-3-sonnet-20240229-v1:0",
        "name": "Anthropic Claude 3 Sonnet",
        "provider": "anthropic",
        "size": "70B",
        "description": "High quality, Anthropic model",
        "max_tokens": 8192,
        "temperature": 0.7
    }
]
```

### Database Integration

For production, replace in-memory storage with a database:

**SQLite Example**:

```python
# In routes.py
import sqlite3
from pathlib import Path

DB_PATH = '/app/data/tasks.db'

def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            task_id TEXT PRIMARY KEY,
            status TEXT,
            repo_url TEXT,
            created_at TIMESTAMP,
            completed_at TIMESTAMP,
            result TEXT
        )
    ''')
    conn.commit()
    conn.close()

def create_task(request_data):
    task_id = str(uuid.uuid4())
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        'INSERT INTO tasks (task_id, status, repo_url, created_at) VALUES (?, ?, ?, ?)',
        (task_id, 'pending', request_data['repo_url'], datetime.now())
    )
    conn.commit()
    conn.close()
    return task_id

def update_task(task_id, **updates):
    conn = sqlite3.connect(DB_PATH)
    for key, value in updates.items():
        conn.execute(f'UPDATE tasks SET {key} = ? WHERE task_id = ?', (value, task_id))
    conn.commit()
    conn.close()
```

### Adding WebSocket Support

For real-time updates instead of polling:

```python
# In main.py
from fastapi import WebSocket

@app.websocket("/ws/{task_id}")
async def websocket_endpoint(websocket: WebSocket, task_id: str):
    await websocket.accept()
    while True:
        status = task_manager.get_task(task_id)
        await websocket.send_json(status)
        if status['status'] in ['completed', 'failed']:
            break
        await asyncio.sleep(1)
```

```javascript
// In React
const ws = new WebSocket('ws://localhost:8000/ws/' + task_id);
ws.onmessage = (event) => {
  const status = JSON.parse(event.data);
  setTaskStatus(status);
};
```

### Integrating with CI/CD

**GitHub Actions Example**:

```yaml
name: Generate Release Notes

on:
  push:
    tags:
      - 'v*'

jobs:
  release-notes:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2

      - name: Generate Release Notes
        run: |
          REPO_URL="https://github.com/${{ github.repository }}"
          curl -X POST http://localhost:8000/api/process-repo \
            -H "Content-Type: application/json" \
            -d "{\"repo_url\":\"$REPO_URL\",\"commit_count\":20}" > task.json

          TASK_ID=$(cat task.json | jq -r '.task_id')

          # Wait for completion
          while true; do
            STATUS=$(curl -s http://localhost:8000/api/status/$TASK_ID | jq -r '.status')
            [ "$STATUS" = "completed" ] && break
            sleep 5
          done

          # Download
          curl -s http://localhost:8000/api/download/$TASK_ID -o RELEASE_NOTES.md

      - name: Create Release
        uses: actions/create-release@v1
        with:
          tag_name: ${{ github.ref }}
          release_name: Release ${{ github.ref }}
          body_path: RELEASE_NOTES.md
```

### Custom Prompts

Modify AI prompts in `src/gitsage/nodes/planning_node.py`:

```python
CUSTOM_PROMPT = """
You are a professional release notes writer. Analyze the following commits and create comprehensive release notes.

Repository: {repo_name}
Commits to analyze:
{commits}

Write release notes that include:
1. Executive summary
2. Major features and improvements
3. Bug fixes
4. Breaking changes (if any)
5. Migration guide (if breaking changes)

Format the output as markdown.
"""
```

### Adding Authentication

**Simple API Key Auth**:

```python
# In main.py
from fastapi import Header, HTTPException

async def verify_api_key(x_api_key: str = Header(None)):
    if x_api_key != os.getenv('API_KEY'):
        raise HTTPException(status_code=401, detail="Invalid API key")

@app.post("/api/process-repo")
async def process_repository(
    request: ProcessRepoRequest,
    _: None = Depends(verify_api_key)
):
    # ... existing code
```

**OAuth2 Example**:

```python
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

async def get_current_user(token: str = Depends(oauth2_scheme)):
    # Verify JWT token
    # Return user
    pass
```

### Monitoring and Alerting

**Health Check Script**:

```bash
#!/bin/bash
# health-check.sh

HEALTH_URL="http://localhost:8000/health"

# Check if service is healthy
response=$(curl -s -o /dev/null -w "%{http_code}" $HEALTH_URL)

if [ $response -eq 200 ]; then
    echo "✓ Service is healthy"
    exit 0
else
    echo "✗ Service is unhealthy (HTTP $response)"
    # Send alert (email, Slack, etc.)
    exit 1
fi
```

**Prometheus Metrics**:

```python
# In main.py
from prometheus_client import Counter, Histogram, generate_latest

REQUESTS = Counter('http_requests_total', 'Total HTTP requests', ['method', 'endpoint'])
DURATION = Histogram('http_request_duration_seconds', 'HTTP request duration')

@app.get("/metrics")
async def metrics():
    return Response(generate_latest(), media_type="text/plain")
```

### Performance Optimization

**Caching Results**:

```python
import hashlib
import pickle

CACHE_DIR = Path('/app/cache')

def get_cache_key(repo_url: str, commit_count: int, model_id: str) -> str:
    data = f"{repo_url}:{commit_count}:{model_id}"
    return hashlib.md5(data.encode()).hexdigest()

def get_cached_result(key: str):
    cache_file = CACHE_DIR / f"{key}.pkl"
    if cache_file.exists():
        with open(cache_file, 'rb') as f:
            return pickle.load(f)
    return None

def cache_result(key: str, result):
    cache_file = CACHE_DIR / f"{key}.pkl"
    with open(cache_file, 'wb') as f:
        pickle.dump(result, f)
```

**Background Workers**:

```python
# Using Celery
from celery import Celery

celery_app = Celery('gitsage')

@celery_app.task
def process_repository_async(task_id: str, repo_url: str, commit_count: int):
    # Background processing
    pass

# In API endpoint
def process_repository(request):
    task = create_task()
    process_repository_async.delay(task.id, request.repo_url, request.commit_count)
    return task
```

---

## Security Features

### Overview

GitSage Web UI includes multiple layers of security to protect against common threats:

1. **Input Validation** - Sanitizes all user inputs
2. **Rate Limiting** - Prevents API abuse
3. **Repository Validation** - Ensures only valid GitHub repos
4. **Size Limits** - Prevents resource exhaustion
5. **Security Headers** - Protects against common attacks
6. **Non-Root Execution** - Container runs as unprivileged user

### Input Validation

**Location**: `src/api/middleware/security.py`

**Checks Performed**:
- URL format validation
- Path traversal prevention (blocks `../`)
- Invalid filename characters
- IP address blocking (prevents SSRF)

**Example Blocked Patterns**:
```python
blocked_patterns = [
    r'\.\./',           # Path traversal
    r'[<>:"|?*]',       # Invalid filename chars
    r'^(?:\d{1,3}\.){3}\d{1,3}$',  # IP addresses
]
```

**Custom Validation**:
```python
def validate_github_url(url: str) -> bool:
    # Must be https://github.com
    # Must have owner/repo format
    # Cannot be IP address
    # Additional checks as needed
    pass
```

### Rate Limiting

**Implementation**: `src/api/middleware/security.py`

**Configuration**:
```python
class RateLimitMiddleware:
    MAX_REQUESTS_PER_HOUR = 10
    WINDOW_SIZE = 3600  # 1 hour

    def __init__(self, app):
        self.requests = {}  # IP -> [timestamps]
```

**Limits**:
- 10 requests per hour per IP address
- Reset every hour
- Applies to all `/api/*` endpoints

**Customize Limits**:
```python
# In security.py
MAX_REQUESTS_PER_HOUR = 10  # Adjust as needed
```

### Repository Validation

**Rules**:
1. **Public Repositories Only** - Private repos not supported
2. **GitHub Only** - GitLab, Bitbucket not supported
3. **Maximum Size** - 200MB repository limit
4. **Valid Format** - Must match `https://github.com/owner/repo`

**Size Check**:
```python
def check_repository_size(repo_path: Path) -> bool:
    size_mb = sum(f.stat().st_size for f in repo_path.rglob('*')) / (1024 * 1024)
    return size_mb <= MAX_REPO_SIZE_MB  # 200MB
```

**Bypass Validation** (Not Recommended):
```python
# Set in .env
SKIP_REPO_VALIDATION=true
```

### Security Headers

**Implemented Headers**:
- `X-Content-Type-Options: nosniff`
- `X-Frame-Options: DENY`
- `X-XSS-Protection: 1; mode=block`
- `Strict-Transport-Security` (when using HTTPS)

**Custom Headers**:
```python
@app.middleware("http")
async def add_security_headers(request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    return response
```

### CORS Configuration

**Default Settings**:
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

**Production CORS**:
```python
# For production, specify exact origins
allow_origins=[
    "https://yourdomain.com",
    "https://www.yourdomain.com"
]
```

### Container Security

**Non-Root User**:
```dockerfile
# Create and use non-root user
RUN useradd --create-home --shell /bin/bash app && \
    chown -R app:app /app

USER app  # Switch to non-root user
```

**Read-Only Root Filesystem**:
```yaml
# In docker-compose.yml
services:
  gitsage-web:
    read_only: true
    # Note: requires tmpfs for temp files
    tmpfs:
      - /tmp:exec,nosuid,size=100m
```

**Resource Limits**:
```yaml
deploy:
  resources:
    limits:
      memory: 2G
      cpus: '1.0'
    reservations:
      memory: 512M
      cpus: '0.25'
```

### Secrets Management

**Environment Variables**:
- AWS credentials stored in `.env` file
- Not committed to version control
- Loaded at runtime

**Docker Secrets** (Production):
```yaml
# docker-compose.prod.yml
services:
  gitsage-web:
    secrets:
      - aws_access_key_id
      - aws_secret_access_key

secrets:
  aws_access_key_id:
    file: ./secrets/aws_access_key_id.txt
  aws_secret_access_key:
    file: ./secrets/aws_secret_access_key.txt
```

**AWS Secrets Manager**:
```python
import boto3
from botocore.exceptions import ClientError

def get_secret(secret_name):
    client = boto3.client('secretsmanager')
    try:
        response = client.get_secret_value(SecretId=secret_name)
        return response['SecretString']
    except ClientError as e:
        raise e
```

### Network Security

**Internal Network**:
- Docker containers run on isolated network
- Only port 8000 exposed externally
- No direct database access from outside

**Firewall Rules**:
```bash
# Allow only port 8000
sudo ufw allow 8000/tcp
sudo ufw enable

# Or using iptables
iptables -A INPUT -p tcp --dport 8000 -j ACCEPT
iptables -A INPUT -p tcp --dport 22 -j DROP
```

### Security Best Practices

**For Development**:
1. Never commit `.env` file
2. Use strong AWS credentials
3. Enable MFA on AWS account
4. Regular security updates

**For Production**:
1. Use HTTPS with SSL/TLS certificates
2. Implement proper authentication (OAuth2, JWT)
3. Use AWS IAM roles instead of access keys
4. Enable AWS CloudTrail logging
5. Set up AWS Config rules
6. Use VPC with private subnets
7. Implement WAF (Web Application Firewall)
8. Regular penetration testing
9. Monitor CloudWatch logs
10. Set up intrusion detection

**Security Checklist**:
- [ ] AWS credentials not in code
- [ ] `.env` in `.gitignore`
- [ ] Container runs as non-root
- [ ] Rate limiting enabled
- [ ] Input validation implemented
- [ ] HTTPS in production
- [ ] Security headers set
- [ ] CORS properly configured
- [ ] Regular updates
- [ ] Monitoring enabled

---

## Performance Considerations

### Benchmarks

**Processing Times** (Approximate):

| Repository Size | Commits | 3B Model | 8B Model | 70B Model |
|----------------|---------|----------|----------|-----------|
| Small (<50MB) | 10 | 30s | 45s | 2m |
| Small (<50MB) | 20 | 45s | 1m | 3m |
| Medium (50-150MB) | 20 | 1m | 2m | 5m |
| Medium (50-150MB) | 50 | 2m | 4m | 10m |
| Large (150-200MB) | 50 | 4m | 7m | 15m |

**Resource Usage**:

| Resource | Minimum | Recommended |
|----------|---------|-------------|
| RAM | 2GB | 4GB |
| CPU | 1 core | 2 cores |
| Storage | 5GB | 10GB |
| Network | 10 Mbps | 50 Mbps |

### Optimization Strategies

#### 1. Model Selection

**Trade-offs**:
- **3B Model**: Fastest, lowest cost, lowest quality
- **8B Model**: Balanced (Recommended)
- **70B Model**: Highest quality, slowest, expensive

**Recommendation**: Use 8B model for most cases

```python
# In web UI
DEFAULT_MODEL = "arn:aws:bedrock:us-east-1::foundation-model/meta.llama3-1-8b-instruct-v1:0"
```

#### 2. Commit Count

**Impact**:
- Processing time scales linearly
- 20 commits = ~1-2 minutes
- 100 commits = ~5-10 minutes

**Recommendation**: 10-30 commits for good results

```python
# In web UI
DEFAULT_COMMIT_COUNT = 20
MAX_COMMIT_COUNT = 100
```

#### 3. Repository Size

**Limits**:
- Maximum: 200MB
- Larger repos take longer to clone

**Optimization**:
- Use shallow clone: `git clone --depth 1`
- Filter by date: `git log --since="2024-01-01"`

```python
# In git_service.py
async def clone_repository(url: str, depth: int = 1):
    # Shallow clone for faster processing
    repo = Repo.clone_from(url, path, depth=depth)
```

#### 4. Caching

**Cache Frequently Used Repos**:

```python
import hashlib
from pathlib import Path

CACHE_DIR = Path("/app/cache")

def get_repo_cache_key(repo_url: str) -> str:
    return hashlib.md5(repo_url.encode()).hexdigest()

def is_cached(repo_url: str, commit_count: int) -> bool:
    key = get_repo_cache_key(repo_url)
    cache_file = CACHE_DIR / f"{key}_{commit_count}.pkl"
    return cache_file.exists()
```

#### 5. Concurrent Processing

**Limit Parallel Requests**:

```python
# In routes.py
import asyncio
from asyncio import Semaphore

MAX_CONCURRENT_TASKS = 3
semaphore = Semaphore(MAX_CONCURRENT_TASKS)

async def process_repository_background(task_id: str, ...):
    async with semaphore:
        # Processing logic
        pass
```

#### 6. Database Integration

**Replace In-Memory Storage**:

```python
# Use Redis for task queue
import redis

redis_client = redis.Redis(host='redis', port=6379)

def create_task(request_data):
    task_id = str(uuid.uuid4())
    redis_client.hset(f"task:{task_id}", mapping={
        "status": "pending",
        "repo_url": request_data['repo_url'],
        "created_at": datetime.now().isoformat()
    })
    return task_id
```

### Monitoring Performance

#### Application Metrics

**Track Processing Times**:

```python
import time
from prometheus_client import Histogram

PROCESSING_TIME = Histogram('repository_processing_seconds',
                            'Time spent processing repository')

async def process_repository_background(task_id: str, ...):
    start_time = time.time()

    try:
        # ... processing logic ...
    finally:
        duration = time.time() - start_time
        PROCESSING_TIME.observe(duration)
```

**Track Success/Failure Rates**:

```python
from prometheus_client import Counter

TASKS_TOTAL = Counter('tasks_total', 'Total tasks', ['status'])
TASKS_TOTAL.labels(status='pending').inc()
TASKS_TOTAL.labels(status='completed').inc()
TASKS_TOTAL.labels(status='failed').inc()
```

#### System Metrics

**Monitor Container Resources**:

```bash
docker stats
# Watch CPU and memory usage

# Set up alerts
# Docker Desktop → Settings → Resources → Memory limit
```

**Monitor Bedrock Usage**:

AWS Console → CloudWatch → Metrics → AWS/Bedrock:
- `InvocationCount`
- `Invocation4XXErrors`
- `Invocation5XXErrors`
- `InvocationLatency`

#### Performance Testing

**Load Testing with Artillery**:

```yaml
# load-test.yml
config:
  target: 'http://localhost:8000'
  phases:
    - duration: 60
      arrivalRate: 1
scenarios:
  - name: "Process repository"
    weight: 100
    flow:
      - post:
          url: "/api/process-repo"
          json:
            repo_url: "https://github.com/microsoft/vscode"
            commit_count: 20
            model_id: "..."
          capture:
            - json: "$.task_id"
              as: "task_id"
      - get:
          url: "/api/status/{{ task_id }}"
          expect:
            - statusCode: 200
```

**Run Test**:

```bash
npm install -g artillery
artillery run load-test.yml
```

### Scaling

#### Vertical Scaling

**Increase Resources**:

```yaml
# docker-compose.yml
services:
  gitsage-web:
    deploy:
      resources:
        limits:
          memory: 4G
          cpus: '2.0'
```

#### Horizontal Scaling

**Multiple Instances**:

```yaml
# docker-compose.prod.yml
services:
  gitsage-web:
    image: gitsage-web:latest
    deploy:
      replicas: 3

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
```

**Load Balancer Config**:

```nginx
# nginx.conf
upstream gitsage {
    server gitsage-web-1:8000;
    server gitsage-web-2:8000;
    server gitsage-web-3:8000;
}

server {
    listen 80;
    location / {
        proxy_pass http://gitsage;
    }
}
```

#### Queue-Based Architecture

**Add Redis + Celery**:

```yaml
# docker-compose.yml
services:
  redis:
    image: redis:7-alpine

  worker:
    image: gitsage-web:latest
    command: celery -A src.api.celery worker --loglevel=info
    depends_on:
      - redis
    environment:
      - REDIS_URL=redis://redis:6379
```

### Cost Optimization

#### AWS Bedrock Costs

**Estimate Costs**:

```python
def estimate_cost(commit_count: int, model_size: str) -> float:
    # Approximate costs per commit
    costs = {
        "3B": 0.001,  # $0.001 per commit
        "8B": 0.002,
        "70B": 0.005
    }
    return costs[model_size] * commit_count

# Examples:
print(estimate_cost(20, "8B"))  # ~$0.04
print(estimate_cost(100, "8B")) # ~$0.20
```

**Cost Control Tips**:
1. Use smaller models (3B/8B) for testing
2. Limit commit count
3. Implement usage quotas
4. Monitor AWS billing
5. Set up budget alerts

**Budget Alerts**:
AWS Console → Billing → Budgets → Create budget:
- Monthly budget: $10
- Alert at 80% ($8)
- Alert at 100% ($10)

### Performance Tuning Checklist

- [ ] Use appropriate model size (8B recommended)
- [ ] Limit commit count (10-30)
- [ ] Check repository size (<200MB)
- [ ] Enable caching for repeated repos
- [ ] Monitor resource usage
- [ ] Set up alerting
- [ ] Load test before production
- [ ] Use horizontal scaling if needed
- [ ] Monitor AWS costs
- [ ] Optimize database if used

---

## Development Guide

### Local Development Setup

#### Without Docker

**Backend Development**:

```bash
# Create virtual environment
python3.10 -m venv venv
source venv/bin/activate  # Linux/macOS
# venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements-web.txt
pip install -e .

# Set environment variables
export AWS_ACCESS_KEY_ID=your-key
export AWS_SECRET_ACCESS_KEY=your-secret
export AWS_DEFAULT_REGION=us-east-1

# Run backend
uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000
```

**Frontend Development**:

```bash
# Install dependencies
cd src/ui
npm install

# Set API URL
# In src/ui/src/services/api.ts
const API_BASE_URL = 'http://localhost:8000/api';

# Start development server
npm start
# Runs on http://localhost:3000
```

**With Hot Reload**:

```bash
# Terminal 1 - Backend
uvicorn src.api.main:app --reload

# Terminal 2 - Frontend
cd src/ui && npm start

# Access UI at http://localhost:3000
# API at http://localhost:8000
```

#### With Docker (Development)

**Development Docker Compose**:

```yaml
# docker-compose.dev.yml
version: '3.8'
services:
  gitsage-web:
    build:
      target: development
    ports:
      - "8000:8000"
    volumes:
      - ./src:/app/src
      - ./static:/app/static
      - ./.env:/app/.env:ro
    environment:
      - DEBUG=true
      - LOG_LEVEL=debug
    command: ["uvicorn", "src.api.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
```

**Start Development Environment**:

```bash
docker-compose -f docker-compose.yml -f docker-compose.dev.yml up
```

### Project Structure

```
gitsage/
├── src/
│   ├── api/                    # FastAPI backend
│   │   ├── main.py            # Application entry point
│   │   ├── routes.py          # API endpoints
│   │   ├── models.py          # Pydantic models
│   │   ├── middleware/        # Security & rate limiting
│   │   └── services/          # Business logic
│   │       ├── git_service.py # GitHub integration
│   │       └── gitsage_service.py # AI integration
│   ├── gitsage/               # Original GitSage package
│   │   ├── workflow.py        # Main workflow
│   │   ├── nodes/             # Workflow nodes
│   │   ├── models/            # Data models
│   │   └── __about__.py       # Version info
│   └── ui/                    # React frontend
│       ├── public/            # Static assets
│       ├── src/
│       │   ├── components/    # React components
│       │   ├── services/      # API client
│       │   ├── types/         # TypeScript types
│       │   └── App.tsx        # Main app
│       └── package.json       # Node dependencies
├── Dockerfile                 # Container config
├── docker-compose.yml         # Orchestration
├── requirements-web.txt       # Python dependencies
├── .env                       # Environment variables
└── useit.md                   # This guide
```

### Code Style

#### Python (Backend)

**PEP 8 Compliance**:

```bash
# Install linting tools
pip install ruff black

# Format code
black src/

# Lint code
ruff src/
```

**Type Hints**:

```python
from typing import List, Dict, Optional

def process_repository(
    repo_url: str,
    commit_count: int,
    model_id: Optional[str] = None
) -> Dict[str, str]:
    """Process repository with type hints."""
    pass
```

**Docstrings**:

```python
def clone_repository(url: str, task_id: str) -> tuple[bool, str, Path]:
    """
    Clone a GitHub repository.

    Args:
        url: GitHub repository URL
        task_id: Unique task identifier

    Returns:
        Tuple of (success, message, path)

    Raises:
        ValueError: If URL is invalid
        RuntimeError: If cloning fails
    """
    pass
```

#### TypeScript/React (Frontend)

**ESLint + Prettier**:

```json
// .eslintrc.json
{
  "extends": [
    "react-app",
    "react-app/jest"
  ],
  "rules": {
    "no-unused-vars": "error",
    "no-console": "warn"
  }
}
```

**Component Structure**:

```typescript
import React from 'react';

interface Props {
  onSubmit: (data: FormData) => void;
  isLoading: boolean;
}

const RepoInputForm: React.FC<Props> = ({ onSubmit, isLoading }) => {
  // Component logic
  return <form>{/* JSX */}</form>;
};

export default RepoInputForm;
```

### Testing

#### Backend Tests

**Install Testing Dependencies**:

```bash
pip install pytest pytest-asyncio httpx
```

**Example Test**:

```python
# tests/test_api.py
import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_process_repo():
    response = client.post("/api/process-repo", json={
        "repo_url": "https://github.com/microsoft/vscode",
        "commit_count": 20
    })
    assert response.status_code == 202
    assert "task_id" in response.json()
```

**Run Tests**:

```bash
pytest tests/ -v
```

#### Frontend Tests

**Install Testing Dependencies**:

```bash
cd src/ui
npm install --save-dev @testing-library/react @testing-library/jest-dom
```

**Example Test**:

```typescript
// src/components/RepoInputForm.test.tsx
import { render, screen, fireEvent } from '@testing-library/react';
import RepoInputForm from './RepoInputForm';

test('renders form', () => {
  render(<RepoInputForm onSubmit={jest.fn()} isLoading={false} />);
  expect(screen.getByLabelText(/repository url/i)).toBeInTheDocument();
});

test('submits form', () => {
  const onSubmit = jest.fn();
  render(<RepoInputForm onSubmit={onSubmit} isLoading={false} />);

  const input = screen.getByLabelText(/repository url/i);
  const button = screen.getByRole('button', { name: /generate/i });

  fireEvent.change(input, { target: { value: 'https://github.com/test/repo' } });
  fireEvent.click(button);

  expect(onSubmit).toHaveBeenCalled();
});
```

**Run Tests**:

```bash
cd src/ui
npm test
```

#### Integration Tests

```python
# tests/test_end_to_end.py
import pytest
from fastapi.testclient import TestClient

client = TestClient(app)

def test_full_workflow():
    # Start processing
    response = client.post("/api/process-repo", json={
        "repo_url": "https://github.com/microsoft/vscode",
        "commit_count": 10
    })
    task_id = response.json()["task_id"]

    # Poll for completion
    import time
    for _ in range(30):  # Wait up to 60 seconds
        status = client.get(f"/api/status/{task_id}").json()
        if status["status"] == "completed":
            break
        time.sleep(2)

    assert status["status"] == "completed"
    assert "result" in status
```

### Debugging

#### Backend Debugging

**Enable Debug Mode**:

```python
# In .env
DEBUG=true
LOG_LEVEL=debug
```

**Use Python Debugger**:

```python
import pdb; pdb.set_trace()  # Set breakpoint

# Or
def process_data():
    breakpoint()  # Python 3.7+
    # Debug here
```

**Logging**:

```python
from loguru import logger

logger.debug("Debug message")
logger.info("Info message")
logger.warning("Warning message")
logger.error("Error message")
```

**IPython Console**:

```python
from IPython import embed; embed()
# Interactive console at this point
```

#### Frontend Debugging

**Chrome DevTools**:
- Press F12 to open
- Console tab: View logs
- Network tab: Check API calls
- Sources tab: Set breakpoints

**React DevTools**:
- Install browser extension
- Inspect component tree
- View props and state

**VS Code Debugger**:

```json
// .vscode/launch.json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug React",
      "type": "node",
      "request": "launch",
      "program": "${workspaceFolder}/src/ui/node_modules/.bin/react-scripts",
      "args": ["start"],
      "env": { "BROWSER": "none" }
    }
  ]
}
```

### Contributing

#### Workflow

1. **Fork** the repository
2. **Create** a feature branch
3. **Make** changes
4. **Test** thoroughly
5. **Commit** with clear messages
6. **Push** to your fork
7. **Create** Pull Request

#### Commit Messages

**Format**: `type: description`

**Types**:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `refactor`: Code refactoring
- `test`: Tests
- `chore`: Maintenance

**Examples**:
```
feat: add repository size validation
fix: resolve static file serving issue
docs: update API documentation
refactor: simplify error handling
test: add unit tests for git service
```

#### Pull Request Guidelines

**Include**:
- Clear description of changes
- Screenshots (if UI changes)
- Tests for new features
- Documentation updates

**Before Submitting**:
- [ ] Code passes linting
- [ ] All tests pass
- [ ] No console errors
- [ ] Self-review completed

### Deployment

#### Build Production Image

```bash
# Build without dev dependencies
docker-compose -f docker-compose.prod.yml build

# Tag with version
docker tag gitsage-web:latest gitsage-web:1.0.0

# Push to registry
docker push registry.example.com/gitsage-web:1.0.0
```

#### Deploy to Production

**Using Docker Compose** (Production):

```yaml
# docker-compose.prod.yml
version: '3.8'
services:
  gitsage-web:
    image: registry.example.com/gitsage-web:latest
    restart: unless-stopped
    ports:
      - "8000:8000"
    env_file:
      - .env.prod
    volumes:
      - ./logs:/app/logs
      - ./data:/app/data
    deploy:
      replicas: 2
      resources:
        limits:
          memory: 4G
          cpus: '2.0'
```

**Deploy**:
```bash
docker-compose -f docker-compose.prod.yml up -d
```

#### CI/CD Pipeline

**GitHub Actions Example**:

```yaml
# .github/workflows/deploy.yml
name: Deploy

on:
  push:
    tags:
      - 'v*'

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2

      - name: Build Docker image
        run: docker-compose build

      - name: Run tests
        run: pytest tests/

      - name: Push to registry
        if: github.ref == 'refs/heads/main'
        run: |
          docker tag gitsage-web:latest registry.example.com/gitsage-web:${{ github.sha }}
          docker push registry.example.com/gitsage-web:${{ github.sha }}

      - name: Deploy
        if: github.ref == 'refs/heads/main'
        run: |
          ssh production-server "cd /opt/gitsage && docker-compose pull && docker-compose up -d"
```

### Release Process

#### Versioning

**Semantic Versioning**: `MAJOR.MINOR.PATCH`

- **MAJOR**: Breaking changes
- **MINOR**: New features (backward compatible)
- **PATCH**: Bug fixes

**Update Version**:

```python
# src/gitsage/__about__.py
__version__ = "1.0.0"
```

#### Create Release

```bash
# Create tag
git tag v1.0.0
git push origin v1.0.0

# GitHub will trigger CI/CD
# Create release notes manually
```

---

## Conclusion

This guide provides comprehensive documentation for the GitSage Web UI application. Whether you're a user wanting to generate release notes, a developer contributing to the project, or an administrator deploying it in production, you'll find the information you need here.

### Quick Reference Links

- **Web Interface**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health
- **Available Models**: GET /api/models

### Support

For additional help:
1. Check this guide (useit.md)
2. Review the project documentation
3. Check Docker logs: `docker-compose logs`
4. Open an issue on GitHub

### What's Next?

The GitSage Web UI is now ready for use! Start by:
1. Opening http://localhost:8000
2. Entering a GitHub repository URL
3. Generating your first set of release notes

**Happy coding! 🎉**

---

**Document Version**: 1.0.0
**Last Updated**: December 2024
**Maintained By**: GitSage Development Team
