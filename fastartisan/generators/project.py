from pathlib import Path

from jinja2 import Environment, StrictUndefined

from fastartisan.core.filesystem import FileConflictError
from fastartisan.core.naming import to_snake


def render_project(project_name: str, target: Path, *, force: bool = False) -> list[Path]:
    template_root = Path(__file__).resolve().parents[1] / "templates" / "project"
    env = Environment(undefined=StrictUndefined, keep_trailing_newline=True)
    context = {
        "project_name": project_name,
        "package_name": to_snake(project_name),
        "app_title": project_name.replace("-", " ").replace("_", " ").title(),
    }
    written: list[Path] = []

    if target.exists() and any(target.iterdir()) and not force:
        raise FileConflictError(target)

    for item in template_root.rglob("*"):
        if item.is_dir():
            continue
        if "__pycache__" in item.parts or item.suffix == ".pyc":
            continue

        relative = Path(str(item.relative_to(template_root)))
        output_relative = Path(str(relative).removesuffix(".j2"))
        output_path = target / output_relative

        source = item.read_text(encoding="utf-8")
        rendered = env.from_string(source).render(**context)

        if output_path.exists() and not force:
            raise FileConflictError(output_path)

        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(rendered, encoding="utf-8")
        written.append(output_path)

    return written
