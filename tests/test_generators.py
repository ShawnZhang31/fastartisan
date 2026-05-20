from pathlib import Path

from fastartisan.generators.module import (
    make_controller,
    make_model,
    make_module,
    make_repository,
    make_schema,
    make_service,
)
from fastartisan.generators.project import render_project


def test_render_project(tmp_path: Path):
    root = tmp_path / "demo-api"

    paths = render_project("demo-api", root)

    assert paths
    assert (root / "app" / "main.py").is_file()
    assert (root / "app" / "modules" / "__init__.py").is_file()
    assert (root / "storage" / "app" / ".gitkeep").is_file()
    assert (root / "storage" / "framework" / ".gitkeep").is_file()
    assert (root / "storage" / "logs" / ".gitkeep").is_file()
    assert "demo_api" in (root / ".env.example").read_text()


def test_make_resource_module(tmp_path: Path):
    root = tmp_path / "demo-api"
    render_project("demo-api", root)

    make_module(root, "users")
    make_model(root, "users", "User")
    make_schema(root, "users", "User")
    make_repository(root, "users", "UserRepository")
    make_service(root, "users", "UserService")
    make_controller(root, "users", "UserController", resource=True)

    controller = root / "app" / "modules" / "users" / "controllers" / "user_controller.py"
    module_file = root / "app" / "modules" / "users" / "module.py"

    assert 'prefix="/api/v1/users"' in controller.read_text()
    assert "app.modules.users.controllers.user_controller.router" in module_file.read_text()
