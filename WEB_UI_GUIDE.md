# GitSage Web UI - Complete Usage Guide

## Overview

The GitSage Web UI provides a user-friendly interface for generating release notes from GitHub repositories. Instead of using the command-line interface, you can now input repository URLs through a web browser and get beautifully formatted release notes.

## Quick Start

### 1. Setup (One-time)

1. **Install Docker and Docker Compose**:
   ```bash
   # Docker: https://docs.docker.com/get-docker/
   # Docker Compose: https://docs.docker.com/compose/install/
   ```

2. **Configure AWS Credentials**:
   ```bash
   # Edit .env file with your AWS Bedrock credentials
   AWS_ACCESS_KEY_ID=your-access-key
   AWS_SECRET_ACCESS_KEY=your-secret-key
   AWS_DEFAULT_REGION=us-east-1
   BEDROCK_MODEL_ID=arn:aws:bedrock:us-east-1:557690592597:inference-profile/us.meta.llama3-1-8b-instruct-v1:0
   ```

3. **Start the Application**:
   ```bash
   # Make startup script executable and run
   chmod +x start.sh
   ./start.sh
   ```

### 2. Access the Web Interface

Once running, access these URLs:
- **Web UI**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

## How to Use

### Step 1: Enter Repository URL

1. Open http://localhost:8000 in your browser
2. You'll see the GitSage input form
3. Enter a GitHub repository URL, for example:
   ```
   https://github.com/PatrickKalkman/gitsage
   https://github.com/microsoft/vscode
   https://github.com/facebook/react
   ```

### Step 2: Configure Settings

- **Number of Commits**: Choose how many recent commits to analyze (1-100, default: 20)
- **AI Model**: Select from available models:
  - **Meta Llama 3.2 3B (Fast)**: Quick processing, good for testing
  - **Meta Llama 3.1 8B (Balanced)**: Recommended - good balance of speed and quality
  - **Meta Llama 3.1 70B (High Quality)**: Best results but slower

### Step 3: Generate Release Notes

1. Click "Generate Release Notes"
2. The system will:
   - Clone the repository (if under 200MB)
   - Extract the last N commits
   - Analyze code changes using AI
   - Generate professional release notes

### Step 4: View and Download Results

Once processing completes, you can:
- **Preview**: See formatted release notes in the browser
- **Download**: Get the markdown file for your release notes
- **Copy**: Copy content to clipboard
- **Statistics**: View analysis breakdown (commits, API changes, etc.)

## Features

### Web Interface Features
- ✅ **Clean UI**: Modern, responsive design
- ✅ **Real-time Progress**: See processing status in real-time
- ✅ **Multiple Models**: Choose from different AI models
- ✅ **Download Options**: Download as Markdown file
- ✅ **Responsive Design**: Works on desktop and mobile
- ✅ **Error Handling**: Clear error messages and recovery options

### Security Features
- ✅ **Rate Limiting**: 10 requests per hour to prevent abuse
- ✅ **URL Validation**: Only GitHub URLs accepted
- ✅ **Repository Size Limits**: 200MB maximum to prevent resource exhaustion
- ✅ **Temporary Storage**: Repositories are cleaned up after processing
- ✅ **Input Sanitization**: Protects against malicious inputs

### Supported Repository Types
- ✅ **Public GitHub Repositories**: Any public repository on github.com
- ✅ **Large Repositories**: Up to 200MB (larger ones are rejected)
- ✅ **Multiple Languages**: Works with any programming language
- ✅ **Any Structure**: No specific repository structure required

## API Endpoints

The Web UI uses these REST API endpoints:

### POST /api/process-repo
Start processing a repository.

**Request:**
```json
{
  "repo_url": "https://github.com/owner/repo",
  "commit_count": 20,
  "model_id": "arn:aws:bedrock:us-east-1:557690592597:inference-profile/us.meta.llama3-1-8b-instruct-v1:0",
  "output_format": "markdown"
}
```

**Response:**
```json
{
  "task_id": "uuid-string",
  "status": "pending",
  "message": "Repository processing started",
  "repo_url": "https://github.com/owner/repo",
  "created_at": "2025-01-08T10:30:00"
}
```

### GET /api/status/{task_id}
Check processing status.

**Response:**
```json
{
  "task_id": "uuid-string",
  "status": "completed",
  "progress": 100,
  "message": "Release notes generated successfully",
  "result": {
    "release_notes": "# Release Notes...",
    "statistics": {
      "commits_analyzed": 20,
      "api_changes_found": 3,
      "breaking_changes_count": 0
    }
  }
}
```

### GET /api/download/{task_id}
Download generated release notes as Markdown.

### GET /api/models
List available AI models.

### GET /api/health
Health check endpoint.

## Command Line Usage

You can also use the API directly with curl:

```bash
# Start processing
curl -X POST http://localhost:8000/api/process-repo \
  -H "Content-Type: application/json" \
  -d '{"repo_url": "https://github.com/owner/repo"}'

# Check status (replace with actual task_id)
curl http://localhost:8000/api/status/{task_id}

# Download results
curl http://localhost:8000/api/download/{task_id} -o release-notes.md
```

## Troubleshooting

### Common Issues

#### 1. "Repository size exceeds limit"
**Cause**: Repository is larger than 200MB
**Solution**: Choose a smaller repository or increase the size limit in the code

#### 2. "Git clone failed"
**Cause**: Repository is private, doesn't exist, or network issues
**Solution**: Ensure the repository is public and the URL is correct

#### 3. "AWS credentials not found"
**Cause**: AWS credentials not configured in .env file
**Solution**: Check your .env file and ensure AWS credentials are set

#### 4. "Model access denied"
**Cause**: AWS account doesn't have access to the selected model
**Solution**: Try a different model or check your AWS Bedrock permissions

#### 5. "Service not responding"
**Cause**: Docker container crashed or port already in use
**Solution**: Check logs with `docker-compose logs` and ensure port 8000 is available

### Viewing Logs

```bash
# View all logs
docker-compose logs

# Follow logs in real-time
docker-compose logs -f

# View specific service logs
docker-compose logs gitsage-web

# Last 100 lines
docker-compose logs --tail=100
```

### Restarting the Service

```bash
# Restart the application
docker-compose restart

# Stop and start fresh
docker-compose down
docker-compose up -d

# Rebuild and start (if code changes)
docker-compose build
docker-compose up -d
```

### Performance Tips

1. **Repository Size**: Smaller repositories process faster
2. **Commit Count**: Fewer commits = faster processing
3. **Model Choice**: Smaller models (3B, 8B) are faster than large models (70B)
4. **Network**: Stable internet connection helps with repository cloning

## Development

### Local Development (without Docker)

**Backend:**
```bash
cd src
uv run python -m src.api.main
```

**Frontend:**
```bash
cd src/ui
npm install
npm start
```

### Architecture

The application consists of:

1. **FastAPI Backend** (`src/api/`):
   - REST API endpoints
   - Git service for repository management
   - GitSage integration
   - Security middleware

2. **React Frontend** (`src/ui/src/`):
   - Input form for repository URL
   - Processing status display
   - Results viewer
   - Download functionality

3. **Docker Configuration**:
   - Single container with both frontend and backend
   - Automatic build and deployment
   - Health checks and monitoring

### File Structure

```
gitsage/
├── src/
│   ├── api/                    # FastAPI backend
│   │   ├── main.py            # Application entry point
│   │   ├── routes.py          # API endpoints
│   │   ├── models.py          # Pydantic models
│   │   ├── middleware/        # Security & rate limiting
│   │   └── services/          # Business logic
│   ├── gitsage/               # Original GitSage package
│   └── ui/                    # React frontend
│       ├── src/
│       │   ├── App.tsx        # Main React component
│       │   ├── components/    # UI components
│       │   └── services/      # API client
│       └── public/            # Static files
├── Dockerfile                 # Container configuration
├── docker-compose.yml         # Multi-container setup
├── start.sh                   # Startup script
├── .env                       # Environment variables
└── pyproject.toml             # Python dependencies
```

## Production Deployment

### Environment Variables for Production

```bash
# Required AWS credentials
AWS_ACCESS_KEY_ID=your-key
AWS_SECRET_ACCESS_KEY=your-secret
AWS_DEFAULT_REGION=us-east-1

# Model configuration
BEDROCK_MODEL_ID=arn:aws:bedrock:us-east-1:557690592597:inference-profile/us.meta.llama3-1-8b-instruct-v1:0
BEDROCK_REGION=us-east-1

# Application settings
DEBUG=false
LOG_LEVEL=info
```

### Security Considerations

1. **Use AWS IAM Roles** instead of access keys when possible
2. **Enable HTTPS** with a reverse proxy (nginx, Traefik)
3. **Set up monitoring** with health checks and logging
4. **Configure rate limiting** based on your usage patterns
5. **Use environment variables** for sensitive configuration

### Scaling

For higher usage:
1. Add Redis for task queuing
2. Use a proper database for task persistence
3. Scale horizontally with load balancers
4. Implement caching for frequently processed repos
5. Add background workers for long-running tasks

## Support

### Getting Help

1. **Check the logs**: `docker-compose logs`
2. **Health check**: http://localhost:8000/health
3. **API docs**: http://localhost:8000/docs
4. **GitHub issues**: Report bugs and feature requests

### Examples

Try these example repositories:
- `https://github.com/PatrickKalkman/gitsage`
- `https://github.com/microsoft/vscode`
- `https://github.com/facebook/react`
- `https://github.com/python/cpython`

### Performance Expectations

- **Small repos** (< 50MB, < 50 commits): 1-2 minutes
- **Medium repos** (50-150MB, 50-100 commits): 2-5 minutes
- **Large repos** (150-200MB, 100+ commits): 5-10 minutes

The GitSage Web UI makes it easy to generate professional release notes from any GitHub repository using the power of AI!
