from pathlib import Path


def find_project_root(start: Path | None = None) -> Path:
    current = (start or Path.cwd()).resolve()
    for candidate in [current, *current.parents]:
        if (candidate / "app" / "modules").is_dir() and (candidate / "pyproject.toml").is_file():
            return candidate
    raise RuntimeError(
        "FastArtisan project root not found. Run this command inside a generated project."
    )

