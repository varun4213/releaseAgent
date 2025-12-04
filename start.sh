#!/bin/bash

# GitSage Web UI Startup Script
# This script helps you run GitSage Web UI with Docker

set -e

echo "🚀 GitSage Web UI - AI Release Notes Generator"
echo "=============================================="

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    echo "Visit: https://docs.docker.com/get-docker/"
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    echo "Visit: https://docs.docker.com/compose/install/"
    exit 1
fi

# Check if .env file exists
if [ ! -f .env ]; then
    echo "⚠️  .env file not found!"
    echo "Creating .env file from template..."

    cat > .env << EOF
# AWS Bedrock Configuration
AWS_ACCESS_KEY_ID=your-access-key-id
AWS_SECRET_ACCESS_KEY=your-secret-access-key
AWS_DEFAULT_REGION=us-east-1
AWS_SESSION_TOKEN=

# Bedrock Model Configuration
BEDROCK_MODEL_ID=arn:aws:bedrock:us-east-1:557690592597:inference-profile/us.meta.llama3-1-8b-instruct-v1:0
BEDROCK_REGION=us-east-1

# Application Configuration
DEBUG=false
LOG_LEVEL=info
EOF

    echo "📝 Please edit the .env file with your AWS credentials!"
    echo "Required fields:"
    echo "  - AWS_ACCESS_KEY_ID"
    echo "  - AWS_SECRET_ACCESS_KEY"
    echo "Press Enter when you've updated the .env file..."
    read
fi

# Function to check if .env has valid AWS credentials
check_env() {
    source ./.env 2>/dev/null || true

    if [ -z "$AWS_ACCESS_KEY_ID" ] || [ "$AWS_ACCESS_KEY_ID" = "your-access-key-id" ]; then
        echo "❌ AWS_ACCESS_KEY_ID not configured in .env file"
        return 1
    fi

    if [ -z "$AWS_SECRET_ACCESS_KEY" ] || [ "$AWS_SECRET_ACCESS_KEY" = "your-secret-access-key" ]; then
        echo "❌ AWS_SECRET_ACCESS_KEY not configured in .env file"
        return 1
    fi

    echo "✅ Environment configuration looks good"
    return 0
}

# Check environment
echo "🔍 Checking environment configuration..."
if ! check_env; then
    echo ""
    echo "Please update your .env file with valid AWS credentials and run again."
    exit 1
fi

echo ""
echo "🏗️  Building Docker image (this may take a few minutes the first time)..."

# Build the Docker image
docker-compose build

echo ""
echo "🚀 Starting GitSage Web UI..."

# Start the application
docker-compose up -d

echo ""
echo "⏳ Waiting for services to be ready..."
sleep 10

# Check if service is healthy
echo "🏥 Checking service health..."

# Function to wait for service to be ready
wait_for_service() {
    local max_attempts=30
    local attempt=1

    while [ $attempt -le $max_attempts ]; do
        if curl -f http://localhost:8000/health > /dev/null 2>&1; then
            echo "✅ Service is healthy!"
            return 0
        fi

        echo "⏳ Waiting for service to be ready... (attempt $attempt/$max_attempts)"
        sleep 2
        attempt=$((attempt + 1))
    done

    echo "❌ Service did not become healthy within expected time"
    return 1
}

if wait_for_service; then
    echo ""
    echo "🎉 GitSage Web UI is now running!"
    echo ""
    echo "📱 Access the web interface:"
    echo "   🌐 Web UI: http://localhost:8000"
    echo "   📚 API Docs: http://localhost:8000/docs"
    echo "   🔧 Health Check: http://localhost:8000/health"
    echo ""
    echo "📋 Useful commands:"
    echo "   docker-compose logs -f     # View logs"
    echo "   docker-compose stop        # Stop services"
    echo "   docker-compose down        # Stop and remove containers"
    echo "   docker-compose restart     # Restart services"
    echo ""
    echo "💡 Tips:"
    echo "   - First build may take several minutes"
    echo "   - Repository processing can take 1-3 minutes"
    echo "   - Check logs if you encounter any issues"
    echo ""
    echo "🔗 Open http://localhost:8000 in your browser to get started!"
else
    echo ""
    echo "❌ Service health check failed. Checking logs..."
    docker-compose logs
    echo ""
    echo "Please check the logs above for more information."
    exit 1
fi
