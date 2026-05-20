import importlib
import pkgutil
from typing import Any

from fastapi import FastAPI

from app.api.router import router as api_router
from app.core.module import ModuleDefinition


def import_from_string(path: str) -> Any:
    module_path, _, attribute = path.rpartition(".")
    if not module_path or not attribute:
        raise ImportError(f"Invalid import path: {path}")
    module = importlib.import_module(module_path)
    return getattr(module, attribute)


def iter_module_definitions() -> list[ModuleDefinition]:
    import app.modules as modules_package

    definitions: list[ModuleDefinition] = []
    for module_info in pkgutil.iter_modules(modules_package.__path__):
        module = importlib.import_module(f"app.modules.{module_info.name}.module")
        definition = getattr(module, "module", None)
        if isinstance(definition, ModuleDefinition):
            definitions.append(definition)
    return definitions


def register_routes(app: FastAPI) -> None:
    app.include_router(api_router)

    for definition in iter_module_definitions():
        for router_path in definition.routers:
            app.include_router(import_from_string(router_path))

