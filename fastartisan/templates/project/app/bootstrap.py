from fastapi import FastAPI

from app.core.config import settings
from app.providers.app_provider import register_app
from app.providers.event_provider import register_events
from app.providers.route_provider import register_routes


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        debug=settings.debug,
    )

    register_app(app)
    register_routes(app)
    register_events(app)

    return app

