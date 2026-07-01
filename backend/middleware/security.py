from time import time

from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware

from backend.config.settings import get_settings

settings = get_settings()


class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next) -> Response:
        response = await call_next(request)
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        response.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"
        return response


class RateLimitMiddleware(BaseHTTPMiddleware):
    def __init__(self, app) -> None:
        super().__init__(app)
        self.requests: dict[str, list[float]] = {}

    async def dispatch(self, request: Request, call_next) -> Response:
        client = request.client.host if request.client else "unknown"
        now = time()
        window = now - 60
        entries = [entry for entry in self.requests.get(client, []) if entry >= window]
        if len(entries) >= settings.rate_limit_per_minute:
            return Response("Rate limit exceeded", status_code=429)
        entries.append(now)
        self.requests[client] = entries
        return await call_next(request)
