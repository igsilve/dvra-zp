import logging

from apis.router import api_router
from config import settings
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from rate_limiting import limiter
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded

# Bound the accepted request body size to mitigate DoS via oversized payloads.
MAX_REQUEST_BODY_BYTES = 1_048_576  # 1 MB


def _configure_logging():
    """Configure structured application/audit logging (no secrets logged)."""
    logging.basicConfig(
        level=logging.INFO,
        format='{"time":"%(asctime)s","level":"%(levelname)s","logger":"%(name)s","msg":"%(message)s"}',
    )
    # Dedicated audit channel for security-relevant events.
    logging.getLogger("audit").setLevel(logging.INFO)


def init_app():
    _configure_logging()

    app = FastAPI(
        title=settings.TITLE,
        description=settings.DESCRIPTION,
        version=settings.VERSION,
        servers=settings.SERVERS,
        root_path=settings.ROOT_PATH,
        docs_url=None,
        redoc_url=None,
    )
    app.add_middleware(
        CORSMiddleware,
        # Anchored regex so only exact restaurant.com / deliveryservice.com
        # (and their https subdomains) match — the previous ".*." pattern
        # matched arbitrary origins such as evil-restaurant.com.
        allow_origin_regex=r"^https://([a-z0-9-]+\.)*(restaurant\.com|deliveryservice\.com)$",
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.state.limiter = limiter
    app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

    @app.middleware("http")
    async def limit_body_and_set_security_headers(request: Request, call_next):
        # Reject oversized declared payloads early.
        content_length = request.headers.get("content-length")
        if content_length:
            try:
                if int(content_length) > MAX_REQUEST_BODY_BYTES:
                    return JSONResponse(
                        status_code=413, content={"detail": "Payload too large"}
                    )
            except ValueError:
                return JSONResponse(
                    status_code=400, content={"detail": "Invalid Content-Length"}
                )

        response = await call_next(request)
        # Baseline security response headers.
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "no-referrer"
        response.headers["Content-Security-Policy"] = "default-src 'none'; frame-ancestors 'none'"
        response.headers["Strict-Transport-Security"] = "max-age=63072000; includeSubDomains"
        return response

    app.include_router(api_router)

    return app
