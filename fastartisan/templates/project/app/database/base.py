import importlib
import pkgutil

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


def import_all_models() -> None:
    try:
        import app.modules as modules_package
    except ImportError:
        return

    for module_info in pkgutil.iter_modules(modules_package.__path__):
        models_package_name = f"app.modules.{module_info.name}.models"
        try:
            models_package = importlib.import_module(models_package_name)
        except ImportError:
            continue

        for model_info in pkgutil.iter_modules(models_package.__path__):
            importlib.import_module(f"{models_package_name}.{model_info.name}")
