# FastArtisan

FastArtisan is an MVP scaffold generator for async-first enterprise FastAPI services. It borrows the developer experience of Laravel Artisan while keeping the generated application Pythonic, modular, and aligned with enterprise backend engineering practices.

## MVP

```bash
uv sync --extra dev
uv run fastartisan new demo-api
cd demo-api
cp .env.example .env
../.venv/bin/fastartisan make:module users
../.venv/bin/fastartisan make:model users User
../.venv/bin/fastartisan make:schema users User
../.venv/bin/fastartisan make:repository users UserRepository
../.venv/bin/fastartisan make:service users UserService
../.venv/bin/fastartisan make:controller users UserController --resource
```

`uv sync --extra dev` creates and manages the local `.venv` for this repository.

The generated app includes:

- Async FastAPI app factory.
- Pydantic settings.
- SQLAlchemy `AsyncSession`.
- Alembic scaffold.
- Unified responses and exceptions.
- `storage/app`, `storage/framework`, and `storage/logs` runtime directories.
- Docker, pytest, ruff, and mypy-ready project config.

See [docs/fastartisan-design.md](docs/fastartisan-design.md) for the full design.
