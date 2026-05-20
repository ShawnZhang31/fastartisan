from fastapi import FastAPI

from app.core.exceptions import register_exception_handlers
from app.core.middleware import TraceIdMiddleware


def register_app(app: FastAPI) -> None:
    app.add_middleware(TraceIdMiddleware)
    register_exception_handlers(app)

