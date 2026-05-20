from pathlib import Path
from typing import Annotated

import typer

from fastartisan import __version__
from fastartisan.core.filesystem import FileConflictError
from fastartisan.core.project_detector import find_project_root
from fastartisan.generators.module import (
    make_controller,
    make_model,
    make_module,
    make_repository,
    make_schema,
    make_service,
)
from fastartisan.generators.project import render_project

app = typer.Typer(
    name="fastartisan",
    help="Async-first enterprise FastAPI scaffold generator.",
    no_args_is_help=True,
    invoke_without_command=True,
)


def _print_created(paths: list[Path] | tuple[Path, ...]) -> None:
    for path in paths:
        typer.echo(f"created {path}")


@app.callback()
def callback(
    version: Annotated[
        bool,
        typer.Option("--version", help="Show FastArtisan version.", is_eager=True),
    ] = False,
) -> None:
    if version:
        typer.echo(f"fastartisan {__version__}")
        raise typer.Exit()


@app.command("new")
def new_project(
    name: Annotated[str, typer.Argument(help="Project directory name.")],
    force: Annotated[bool, typer.Option("--force", help="Overwrite existing files.")] = False,
) -> None:
    try:
        paths = render_project(name, Path(name).resolve(), force=force)
    except FileConflictError as exc:
        typer.secho(str(exc), fg=typer.colors.RED)
        raise typer.Exit(code=1) from exc

    _print_created(paths)
    typer.secho(f"FastArtisan project ready: {name}", fg=typer.colors.GREEN)


@app.command("make:module")
def make_module_command(
    name: str,
    force: Annotated[bool, typer.Option("--force", help="Overwrite existing files.")] = False,
    dry_run: Annotated[bool, typer.Option("--dry-run", help="Preview generated files.")] = False,
) -> None:
    root = find_project_root()
    try:
        paths = make_module(root, name, force=force, dry_run=dry_run)
    except FileConflictError as exc:
        typer.secho(str(exc), fg=typer.colors.RED)
        raise typer.Exit(code=1) from exc
    _print_created(paths)


@app.command("make:schema")
def make_schema_command(
    module: str,
    name: str,
    force: Annotated[bool, typer.Option("--force", help="Overwrite existing files.")] = False,
) -> None:
    root = find_project_root()
    _print_created([make_schema(root, module, name, force=force)])


@app.command("make:model")
def make_model_command(
    module: str,
    name: str,
    force: Annotated[bool, typer.Option("--force", help="Overwrite existing files.")] = False,
) -> None:
    root = find_project_root()
    _print_created([make_model(root, module, name, force=force)])


@app.command("make:repository")
def make_repository_command(
    module: str,
    name: str,
    force: Annotated[bool, typer.Option("--force", help="Overwrite existing files.")] = False,
) -> None:
    root = find_project_root()
    _print_created([make_repository(root, module, name, force=force)])


@app.command("make:service")
def make_service_command(
    module: str,
    name: str,
    force: Annotated[bool, typer.Option("--force", help="Overwrite existing files.")] = False,
) -> None:
    root = find_project_root()
    _print_created([make_service(root, module, name, force=force)])


@app.command("make:controller")
def make_controller_command(
    module: str,
    name: str,
    resource: Annotated[bool, typer.Option("--resource", help="Generate CRUD controller.")] = False,
    force: Annotated[bool, typer.Option("--force", help="Overwrite existing files.")] = False,
) -> None:
    root = find_project_root()
    _print_created([make_controller(root, module, name, resource=resource, force=force)])


@app.command("migrate")
def migrate() -> None:
    typer.echo("Run database migrations with: alembic upgrade head")


@app.command("db:seed")
def db_seed() -> None:
    typer.echo("Run seeders with: python -m app.database.seeders.main")


@app.command("routes")
def routes() -> None:
    typer.echo("Start the app and inspect /docs for the MVP route list.")


@app.command("serve")
def serve(
    host: Annotated[str, typer.Option("--host")] = "0.0.0.0",
    port: Annotated[int, typer.Option("--port")] = 8000,
) -> None:
    typer.echo(f"Run: uvicorn app.main:app --reload --host {host} --port {port}")


def main() -> None:
    app()
