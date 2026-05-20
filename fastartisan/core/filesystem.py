from pathlib import Path


class FileConflictError(RuntimeError):
    def __init__(self, path: Path):
        super().__init__(f"File already exists: {path}")
        self.path = path


def ensure_package(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)
    init_file = path / "__init__.py"
    if not init_file.exists():
        init_file.write_text("", encoding="utf-8")


def write_text(path: Path, content: str, *, force: bool = False, dry_run: bool = False) -> Path:
    if path.exists() and not force:
        raise FileConflictError(path)

    if dry_run:
        return path

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path

