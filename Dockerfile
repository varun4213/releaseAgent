# Dockerfile for GitSage Web UI - Complete application with backend and frontend

# Use Ubuntu as base image (as requested)
FROM ubuntu:22.04

# Set environment variables
ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONUNBUFFERED=1
ENV NODE_VERSION=18

# Install system dependencies
RUN apt-get update && apt-get install -y \
    # Python dependencies
    python3.10 \
    python3.10-venv \
    python3-dev \
    # Node.js dependencies
    curl \
    wget \
    gnupg \
    # Git dependencies
    git \
    git-lfs \
    # Build dependencies
    build-essential \
    # Utility dependencies
    openssh-client \
    && rm -rf /var/lib/apt/lists/*

# Install Node.js
RUN curl -fsSL https://deb.nodesource.com/setup_18.x | bash - \
    && apt-get install -y nodejs

# Verify installations
RUN python3 --version && node --version && npm --version && git --version

# Set up Python virtual environment
RUN python3.10 -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

# Copy UV package manager (for fast dependency management)
ADD https://astral.sh/uv/install.sh /tmp/uv-installer.sh
RUN sh /tmp/uv-installer.sh && rm /tmp/uv-installer.sh
ENV PATH="/root/.local/bin:$PATH"

# Set working directory
WORKDIR /app

# Copy Python dependencies
COPY requirements-web.txt ./

# Install Python dependencies using UV
RUN uv pip install --python /opt/venv/bin/python -r requirements-web.txt

# Copy source code
COPY src/ ./src/
COPY pyproject.toml ./
COPY README.md ./

# Install GitSage package in development mode
RUN uv pip install --python /opt/venv/bin/python -e .

# Copy React frontend source
COPY src/ui/ ./src/ui/
COPY src/ui/package.json ./src/ui/

# Install frontend dependencies and build
WORKDIR /app/src/ui
RUN npm install
RUN npm run build

# Remove source files and keep only build
WORKDIR /app
RUN mkdir -p /app/static
RUN cp -r /app/src/ui/build/* /app/static/
RUN rm -rf src/ui

# The React build has been copied to /app/static in the previous step

# Create non-root user
RUN useradd --create-home --shell /bin/bash app && \
    chown -R app:app /app

USER app

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# Expose port
EXPOSE 8000

# Set environment variables
ENV PYTHONPATH=/app/src
ENV PYTHONUNBUFFERED=1

# Start command
CMD ["uvicorn", "src.api.main:app", "--host", "0.0.0.0", "--port", "8000", "--proxy-headers", "--forwarded-allow-ips", "*"]
