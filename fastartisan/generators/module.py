from pathlib import Path

from fastartisan.core.filesystem import ensure_package, write_text
from fastartisan.generators.context import NameContext

MODULE_DIRS = [
    "controllers",
    "schemas",
    "models",
    "repositories",
    "services",
    "gateways",
    "streaming",
    "policies",
    "events",
    "listeners",
    "jobs",
    "tests",
]


def module_base(root: Path, module_name: str) -> Path:
    return root / "app" / "modules" / NameContext.from_value(module_name).snake


def _register_router(base: Path, module: NameContext, router_path: str) -> None:
    module_file = base / "module.py"
    if not module_file.exists():
        module_file.write_text(
            f'''from app.core.module import ModuleDefinition

module = ModuleDefinition(
    name="{module.snake}",
    routers=[],
)
''',
            encoding="utf-8",
        )

    content = module_file.read_text(encoding="utf-8")
    if router_path in content:
        return

    if "routers=[]" in content:
        content = content.replace("routers=[]", f'routers=[\n        "{router_path}",\n    ]')
    else:
        content = content.replace("    ],\n)", f'        "{router_path}",\n    ],\n)')
    module_file.write_text(content, encoding="utf-8")


def make_module(
    root: Path,
    module_name: str,
    *,
    force: bool = False,
    dry_run: bool = False,
) -> list[Path]:
    module = NameContext.from_value(module_name)
    base = module_base(root, module_name)
    created: list[Path] = []

    if not dry_run:
        ensure_package(root / "app")
        ensure_package(root / "app" / "modules")
        ensure_package(base)
        for directory in MODULE_DIRS:
            ensure_package(base / directory)

    content = f'''from app.core.module import ModuleDefinition

module = ModuleDefinition(
    name="{module.snake}",
    routers=[],
)
'''
    created.append(write_text(base / "module.py", content, force=force, dry_run=dry_run))
    return created


def make_schema(root: Path, module_name: str, name: str, *, force: bool = False) -> Path:
    module = NameContext.from_value(module_name)
    entity = NameContext.from_value(name)
    base = module_base(root, module.snake) / "schemas"
    ensure_package(base)
    content = f'''from datetime import datetime

from pydantic import BaseModel, ConfigDict


class {entity.pascal}Base(BaseModel):
    name: str


class {entity.pascal}Create({entity.pascal}Base):
    pass


class {entity.pascal}Update(BaseModel):
    name: str | None = None


class {entity.pascal}Read({entity.pascal}Base):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime
'''
    return write_text(base / f"{entity.snake}_schema.py", content, force=force)


def make_model(root: Path, module_name: str, name: str, *, force: bool = False) -> Path:
    module = NameContext.from_value(module_name)
    entity = NameContext.from_value(name)
    table_name = entity.plural
    base = module_base(root, module.snake) / "models"
    ensure_package(base)
    content = f'''from datetime import datetime

from sqlalchemy import DateTime, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class {entity.pascal}(Base):
    __tablename__ = "{table_name}"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )
'''
    return write_text(base / f"{entity.snake}_model.py", content, force=force)


def make_repository(root: Path, module_name: str, class_name: str, *, force: bool = False) -> Path:
    module = NameContext.from_value(module_name)
    repository = NameContext.from_value(class_name)
    entity_raw = repository.raw.removesuffix("Repository")
    entity = NameContext.from_value(entity_raw)
    base = module_base(root, module.snake) / "repositories"
    ensure_package(base)
    content = f'''from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.{module.snake}.models.{entity.snake}_model import {entity.pascal}
from app.modules.{module.snake}.schemas.{entity.snake}_schema import (
    {entity.pascal}Create,
    {entity.pascal}Update,
)


class {repository.pascal}:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def list(self) -> list[{entity.pascal}]:
        statement = select({entity.pascal}).order_by({entity.pascal}.id.desc())
        result = await self.session.scalars(statement)
        return list(result.all())

    async def get(self, item_id: int) -> {entity.pascal} | None:
        return await self.session.get({entity.pascal}, item_id)

    async def create(self, payload: {entity.pascal}Create) -> {entity.pascal}:
        item = {entity.pascal}(**payload.model_dump())
        self.session.add(item)
        await self.session.flush()
        await self.session.refresh(item)
        return item

    async def update(
        self,
        item: {entity.pascal},
        payload: {entity.pascal}Update,
    ) -> {entity.pascal}:
        for field, value in payload.model_dump(exclude_unset=True).items():
            setattr(item, field, value)
        await self.session.flush()
        await self.session.refresh(item)
        return item

    async def delete(self, item: {entity.pascal}) -> None:
        await self.session.delete(item)
        await self.session.flush()
'''
    return write_text(base / f"{repository.snake}.py", content, force=force)


def make_service(root: Path, module_name: str, class_name: str, *, force: bool = False) -> Path:
    module = NameContext.from_value(module_name)
    service = NameContext.from_value(class_name)
    entity_raw = service.raw.removesuffix("Service")
    entity = NameContext.from_value(entity_raw)
    repository = NameContext.from_value(f"{entity.pascal}Repository")
    base = module_base(root, module.snake) / "services"
    ensure_package(base)
    content = f'''from app.core.exceptions import ResourceNotFoundException
from app.modules.{module.snake}.repositories.{repository.snake} import {repository.pascal}
from app.modules.{module.snake}.schemas.{entity.snake}_schema import (
    {entity.pascal}Create,
    {entity.pascal}Update,
)


class {service.pascal}:
    def __init__(self, repository: {repository.pascal}):
        self.repository = repository

    async def list(self):
        return await self.repository.list()

    async def get(self, item_id: int):
        item = await self.repository.get(item_id)
        if item is None:
            raise ResourceNotFoundException(
                "{entity.pascal} not found",
                code="{entity.snake.upper()}_NOT_FOUND",
            )
        return item

    async def create(self, payload: {entity.pascal}Create):
        return await self.repository.create(payload)

    async def update(self, item_id: int, payload: {entity.pascal}Update):
        item = await self.get(item_id)
        return await self.repository.update(item, payload)

    async def delete(self, item_id: int) -> None:
        item = await self.get(item_id)
        await self.repository.delete(item)
'''
    return write_text(base / f"{service.snake}.py", content, force=force)


def make_controller(
    root: Path,
    module_name: str,
    class_name: str,
    *,
    resource: bool = False,
    force: bool = False,
) -> Path:
    module = NameContext.from_value(module_name)
    controller = NameContext.from_value(class_name)
    entity_raw = controller.raw.removesuffix("Controller")
    entity = NameContext.from_value(entity_raw)
    service = NameContext.from_value(f"{entity.pascal}Service")
    repository = NameContext.from_value(f"{entity.pascal}Repository")
    base = module_base(root, module.snake) / "controllers"
    ensure_package(base)
    content = f'''from typing import Annotated

from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.responses import success
from app.database.session import get_db
from app.modules.{module.snake}.repositories.{repository.snake} import {repository.pascal}
from app.modules.{module.snake}.schemas.{entity.snake}_schema import (
    {entity.pascal}Create,
    {entity.pascal}Read,
    {entity.pascal}Update,
)
from app.modules.{module.snake}.services.{service.snake} import {service.pascal}

router = APIRouter(prefix="/api/v1/{module.plural}", tags=["{module.pascal}"])


def get_{entity.snake}_service(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> {service.pascal}:
    return {service.pascal}({repository.pascal}(session))


@router.get("", response_model=dict)
async def list_{entity.plural}(
    service: Annotated[{service.pascal}, Depends(get_{entity.snake}_service)],
):
    items = await service.list()
    return success([{entity.pascal}Read.model_validate(item).model_dump() for item in items])


@router.post("", response_model=dict, status_code=status.HTTP_201_CREATED)
async def create_{entity.snake}(
    payload: {entity.pascal}Create,
    service: Annotated[{service.pascal}, Depends(get_{entity.snake}_service)],
):
    item = await service.create(payload)
    return success({entity.pascal}Read.model_validate(item).model_dump(), message="Created")


@router.get("/{{item_id}}", response_model=dict)
async def get_{entity.snake}(
    item_id: int,
    service: Annotated[{service.pascal}, Depends(get_{entity.snake}_service)],
):
    item = await service.get(item_id)
    return success({entity.pascal}Read.model_validate(item).model_dump())


@router.patch("/{{item_id}}", response_model=dict)
async def update_{entity.snake}(
    item_id: int,
    payload: {entity.pascal}Update,
    service: Annotated[{service.pascal}, Depends(get_{entity.snake}_service)],
):
    item = await service.update(item_id, payload)
    return success({entity.pascal}Read.model_validate(item).model_dump())


@router.delete("/{{item_id}}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_{entity.snake}(
    item_id: int,
    service: Annotated[{service.pascal}, Depends(get_{entity.snake}_service)],
) -> Response:
    await service.delete(item_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
'''
    if not resource:
        content = f'''from fastapi import APIRouter

from app.core.responses import success

router = APIRouter(prefix="/api/v1/{module.plural}", tags=["{module.pascal}"])


@router.get("")
async def index():
    return success({{"module": "{module.snake}", "controller": "{controller.pascal}"}})
'''
    path = write_text(base / f"{controller.snake}.py", content, force=force)
    _register_router(
        module_base(root, module.snake),
        module,
        f"app.modules.{module.snake}.controllers.{controller.snake}.router",
    )
    return path
