"""Security middleware for GitSage Web API."""

from fastapi import Request, HTTPException
from starlette.middleware.base import BaseHTTPMiddleware
import re
import time

class SecurityMiddleware(BaseHTTPMiddleware):
    """Security middleware for request validation and protection."""

    # Whitelisted GitHub domains
    GITHUB_DOMAINS = [
        "github.com",
        "raw.githubusercontent.com"
    ]

    def __init__(self, app):
        super().__init__(app)
        # Suspicious patterns to block
        self.blocked_patterns = [
            r'\.\./',  # Path traversal
            r'[<>:"|?*]',  # Invalid filename characters
            r'^(?:[0-9]{1,3}\.){3}[0-9]{1,3}$',  # IP addresses
        ]

    async def dispatch(self, request: Request, call_next):
        """Process incoming request and apply security checks."""
        client_ip = self.get_client_ip(request)

        # Allowlist for internal API paths
        allowed_paths = ["/", "/health", "/docs", "/redoc", "/openapi.json", "/api/models"]
        if any(str(request.url).endswith(path) or path in str(request.url) for path in allowed_paths):
            response = await call_next(request)
            return response

        # Check for suspicious patterns in URL
        if self.is_suspicious_request(str(request.url)):
            raise HTTPException(
                status_code=400,
                detail="Request contains suspicious patterns"
            )

        # Validate GitHub URL format
        if request.method == "POST" and "/api/process-repo" in str(request.url):
            # Note: actual URL validation will be done in the endpoint
            pass

        response = await call_next(request)
        return response

    def is_suspicious_request(self, url: str) -> bool:
        """Check if URL contains suspicious patterns."""
        for pattern in self.blocked_patterns:
            if re.search(pattern, url, re.IGNORECASE):
                return True
        return False

    def get_client_ip(self, request: Request) -> str:
        """Extract client IP address from request."""
        # Check for forwarded headers (in case of proxy/load balancer)
        forwarded_for = request.headers.get("X-Forwarded-For")
        if forwarded_for:
            return forwarded_for.split(",")[0].strip()

        real_ip = request.headers.get("X-Real-IP")
        if real_ip:
            return real_ip

        # Fallback to direct client IP
        return request.client.host if request.client else "unknown"

class RateLimitMiddleware(BaseHTTPMiddleware):
    """Simple rate limiting middleware."""

    def __init__(self, app):
        super().__init__(app)
        # Simple in-memory rate limiter (for production, use Redis)
        self.requests = {}
        self.max_requests = 10  # Max requests per window
        self.window_size = 3600  # 1 hour in seconds

    async def dispatch(self, request: Request, call_next):
        """Apply rate limiting."""
        client_ip = self.get_client_ip(request)
        current_time = int(time.time())

        # Clean old entries
        self._clean_old_entries(current_time)

        # Check rate limit
        if self._is_rate_limited(client_ip, current_time):
            raise HTTPException(
                status_code=429,
                detail="Rate limit exceeded. Try again later."
            )

        # Record this request
        self._record_request(client_ip, current_time)

        response = await call_next(request)
        return response

    def get_client_ip(self, request: Request) -> str:
        """Extract client IP address."""
        forwarded_for = request.headers.get("X-Forwarded-For")
        if forwarded_for:
            return forwarded_for.split(",")[0].strip()
        return request.client.host if request.client else "unknown"

    def _is_rate_limited(self, client_ip: str, current_time: int) -> bool:
        """Check if client IP is rate limited."""
        if client_ip not in self.requests:
            return False

        # Count requests in current window
        window_start = current_time - self.window_size
        recent_requests = [
            req_time for req_time in self.requests[client_ip]
            if req_time > window_start
        ]

        return len(recent_requests) >= self.max_requests

    def _record_request(self, client_ip: str, current_time: int):
        """Record a request for the client IP."""
        if client_ip not in self.requests:
            self.requests[client_ip] = []
        self.requests[client_ip].append(current_time)

    def _clean_old_entries(self, current_time: int):
        """Clean old entries from rate limit storage."""
        cutoff_time = current_time - self.window_size * 2
        for client_ip in list(self.requests.keys()):
            self.requests[client_ip] = [
                req_time for req_time in self.requests[client_ip]
                if req_time > cutoff_time
            ]
            # Remove empty entries
            if not self.requests[client_ip]:
                del self.requests[client_ip]
