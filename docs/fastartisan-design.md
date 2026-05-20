# FastArtisan 项目设计文档

> 项目定位：面向企业应用的 FastAPI modular backend framework scaffold  
> 设计方向：Laravel 的开发体验 + FastAPI 的 Pythonic 实现 + 企业级后端工程规范 + 异步优先

## 1. 项目概述

FastArtisan 是一个面向企业级后端服务的 FastAPI 项目脚手架与工程化工具集。它不试图把 FastAPI 改造成 Laravel，也不试图重新发明一个完整 Web 框架，而是在 FastAPI 的轻量、类型友好、异步友好基础上，补齐企业团队最常缺失的工程规范、项目结构、代码生成、基础设施约定和开发体验。

FastAPI 的优势是灵活，但在多人协作、长期演进、复杂业务拆分、统一交付标准等企业场景中，过度灵活容易带来以下问题：

- 不同项目目录结构差异过大。
- 路由、业务逻辑、数据库访问混杂。
- 异常响应、日志、认证、权限、分页等基础能力重复建设。
- 新模块创建成本高，代码风格不稳定。
- 项目缺少统一的测试、迁移、部署和质量门禁。
- 开发者缺少类似 Laravel Artisan 的高效命令行体验。

FastArtisan 的目标是提供一套默认足够强、可扩展、可替换、适合企业团队落地的 FastAPI modular backend scaffold。

## 2. 核心定位

FastArtisan 的一句话定位：

> 用 Laravel 式的工程化开发体验，生成异步优先、Pythonic、模块化、可测试、可部署的企业级 FastAPI 后端项目。

它包含两层含义：

1. FastArtisan CLI  
   一个类似 Laravel Artisan 的命令行工具，用于创建项目、生成模块、生成业务代码、运行迁移、执行种子数据、查看路由、运行测试等。

2. FastArtisan Project Template  
   一套标准化 FastAPI 企业项目模板，内置目录结构、异步数据库、配置管理、异常处理、认证权限、模块系统、测试、代码质量、Docker 与 CI 基础。

## 3. 设计目标

### 3.1 业务目标

- 降低企业团队启动 FastAPI 项目的成本。
- 让不同项目之间保持一致的工程结构和编码约定。
- 让开发者通过命令快速生成符合规范的代码骨架。
- 支持中大型业务以模块化单体方式演进。
- 为后续拆分微服务、接入消息队列、引入领域建模保留边界。

### 3.2 技术目标

- 保持 FastAPI 原生能力，不封装掉框架本身的优势。
- 使用 Python 类型提示、Pydantic、依赖注入、SQLAlchemy 2.x 等主流 Pythonic 实践。
- 默认采用异步处理模型，路由、服务、数据库访问、外部 HTTP 调用和流式响应都以 async 为优先模板。
- 将基础设施能力沉淀为模板和约定，而不是运行时黑魔法。
- 支持模板可扩展、命令可扩展、模块可插拔。

### 3.3 非目标

FastArtisan 不做以下事情：

- 不重写 FastAPI 的路由、依赖注入和 OpenAPI 机制。
- 不强制所有项目必须使用 DDD。
- 不强制所有业务都使用 Repository 模式。
- 不实现类似 Laravel Facade 的全局静态访问模式。
- 不把 SQLAlchemy 模仿成 Eloquent ActiveRecord。
- 不绑定单一数据库、单一队列或单一部署平台。

## 4. 设计原则

### 4.1 Pythonic 优先

借鉴 Laravel 的开发体验，但实现方式要符合 Python 生态习惯：

- 使用显式依赖注入，而不是隐式全局容器。
- 使用类型提示和 Pydantic schema 作为接口契约。
- 使用 SQLAlchemy Data Mapper，而不是 ActiveRecord 模仿。
- 使用普通函数、类、协议和上下文管理器表达基础设施能力。
- 尽量减少运行时魔法，保持 IDE 可跳转、可推断、可测试。

### 4.2 约定优于随意

FastAPI 默认给开发者很大自由，FastArtisan 要提供企业项目所需的默认约定：

- 固定目录边界。
- 固定模块结构。
- 固定异常响应格式。
- 固定分页响应格式。
- 固定配置加载方式。
- 固定日志字段。
- 固定测试目录规范。
- 固定代码质量工具。

约定可以被修改，但默认约定必须足够完整。

### 4.3 模块化单体优先

企业系统早期不应过早拆成微服务。FastArtisan 默认采用 modular monolith 架构：

- 每个业务域是一个 module。
- 模块内部可以有自己的 controller、schema、model、repository、service、event、job、test。
- 模块之间通过清晰接口协作，避免任意跨模块访问内部实现。
- 当某个模块足够独立时，可以较平滑地拆分为独立服务。

### 4.4 基础设施可替换

FastArtisan 提供默认选型，但通过适配层保留替换空间：

- 数据库默认 SQLAlchemy + Alembic。
- 配置默认 Pydantic Settings。
- 队列默认抽象接口，可适配 Celery、Dramatiq、RQ。
- 认证默认 JWT，可扩展 OAuth2、OIDC、企业 SSO。
- 日志默认 structlog 或标准 logging JSON 格式。
- 部署默认 Docker，可扩展 Kubernetes。

### 4.5 生成代码可读可改

代码生成的结果应该是普通 Python 代码，而不是依赖复杂元编程才能运行：

- 生成后的文件可以直接读懂。
- 开发者可以安全修改生成代码。
- 脚手架不应频繁覆盖业务代码。
- 支持 dry-run 和 diff 预览。

### 4.6 异步优先

FastArtisan 生成的项目默认采用 async-first 架构：

- API controller 默认使用 `async def`。
- Service 和 Repository 默认提供异步方法。
- 数据库默认使用 SQLAlchemy AsyncSession。
- 外部 HTTP 调用默认使用 `httpx.AsyncClient`。
- CPU 密集型任务和阻塞型 SDK 必须显式放入任务队列、线程池、进程池或独立服务。

异步优先不是要求所有代码都异步，而是要求阻塞边界清晰、可观测、可替换。

### 4.7 插件化扩展

FastArtisan 核心只提供企业级 FastAPI 项目需要的通用能力。垂直领域能力应通过插件扩展，而不是进入默认模板。

适合插件化的能力包括：

- AI/LLM 推理服务模板。
- 支付、短信、邮件、对象存储等第三方集成。
- 特定云厂商部署模板。
- 可观测性增强包。
- 企业 SSO 和身份平台适配。

插件可以扩展 CLI 命令、代码模板、项目 provider、依赖包和文档片段，但不能让核心脚手架偏离通用企业后端定位。

## 5. Laravel 经验映射

FastArtisan 借鉴 Laravel 的开发体验，而不是照搬 Laravel 的实现机制。

| Laravel 概念 | FastArtisan 对应设计 | 说明 |
| --- | --- | --- |
| Artisan | `fastartisan` CLI | 项目创建、代码生成、迁移、测试、路由查看 |
| Controller | API controller / router | 只处理 HTTP 入参、认证上下文和响应转换 |
| FormRequest | Pydantic request schema | 请求校验和类型约束 |
| Resource | Pydantic response schema | 输出结构和序列化 |
| Model | SQLAlchemy model | 数据映射模型 |
| Migration | Alembic migration | 数据库结构变更 |
| Seeder | database seeder | 初始化数据 |
| Service | application service | 业务用例编排 |
| Repository | repository / gateway | 数据访问封装，按需使用 |
| Policy / Gate | policy / permission checker | 资源级权限判断 |
| Middleware | FastAPI middleware | 请求上下文、日志、CORS、Trace ID |
| Service Provider | bootstrap provider | 注册路由、中间件、事件、任务等 |
| Event / Listener | domain event / listener | 解耦业务动作 |
| Job / Queue | job / queue adapter | 后台任务 |
| Scheduler | scheduler adapter | 定时任务 |
| Config | Pydantic Settings | 类型安全配置 |

## 6. 总体架构

FastArtisan 由两个主要部分组成：

```text
fastartisan/
  CLI and generators

generated-project/
  enterprise FastAPI application scaffold
```

### 6.1 FastArtisan 工具架构

```text
fastartisan/
  __init__.py
  cli/
    app.py
    commands/
      new.py
      make_module.py
      make_controller.py
      make_service.py
      make_repository.py
      make_model.py
      make_schema.py
      make_event.py
      make_job.py
      migrate.py
      db_seed.py
      routes.py
  core/
    config.py
    paths.py
    naming.py
    filesystem.py
    project_detector.py
  generators/
    base.py
    context.py
    renderer.py
    registry.py
  templates/
    project/
    module/
    controller/
    service/
    repository/
    model/
    schema/
    event/
    job/
    test/
  contracts/
    command.py
    generator.py
  exceptions.py
```

职责说明：

- `cli`：命令入口和参数解析，建议使用 Typer。
- `core`：路径识别、命名转换、项目检测、文件系统操作等基础能力。
- `generators`：代码生成器抽象、模板渲染、上下文构建。
- `templates`：项目模板和代码模板。
- `contracts`：可扩展接口，方便未来支持插件。

### 6.2 生成项目运行时架构

```text
HTTP Request
  -> Middleware
  -> Async Router / Controller
  -> Dependency Injection
  -> Application Service
  -> Domain Logic
  -> Repository / External Gateway
  -> Async Database / External Service
  -> Response Schema
  -> HTTP Response
```

运行时分层：

| 层级 | 目录 | 职责 |
| --- | --- | --- |
| Interface | `interfaces` / `controllers` / `routers` | HTTP 接口、请求响应转换 |
| Application | `services` / `use_cases` | 业务用例编排、事务边界 |
| Domain | `domain` | 领域实体、领域规则、领域事件 |
| Infrastructure | `repositories` / `models` / `gateways` | 异步数据库、外部系统、消息队列 |
| Core | `app/core` | 配置、日志、安全、异常、基础中间件 |

## 7. 生成项目标准目录

FastArtisan 默认生成的项目结构：

```text
my_service/
  app/
    __init__.py
    main.py
    bootstrap.py

    core/
      __init__.py
      config.py
      logging.py
      security.py
      exceptions.py
      responses.py
      pagination.py
      middleware.py
      context.py
      streaming.py
      concurrency.py
      timeouts.py

    api/
      __init__.py
      router.py
      dependencies.py
      v1/
        __init__.py
        router.py

    modules/
      __init__.py
      users/
        __init__.py
        module.py
        controllers/
          __init__.py
          user_controller.py
        schemas/
          __init__.py
          user_schema.py
        models/
          __init__.py
          user_model.py
        repositories/
          __init__.py
          user_repository.py
        services/
          __init__.py
          user_service.py
        policies/
          __init__.py
          user_policy.py
        events/
          __init__.py
          user_registered.py
        listeners/
          __init__.py
          send_welcome_email.py
        jobs/
          __init__.py
          send_user_email_job.py
        tests/
          test_user_api.py
          test_user_service.py

    database/
      __init__.py
      base.py
      session.py
      migrations/
      seeders/
        __init__.py
        main.py

    providers/
      __init__.py
      app_provider.py
      route_provider.py
      event_provider.py

    events/
      __init__.py
      dispatcher.py
      contracts.py

    queues/
      __init__.py
      contracts.py
      adapters/

    commands/
      __init__.py

  storage/
    app/
    framework/
    logs/

  tests/
    conftest.py
    factories/
    integration/
    unit/

  docker/
    entrypoint.sh

  .env.example
  .gitignore
  alembic.ini
  docker-compose.yml
  Dockerfile
  Makefile
  pyproject.toml
  README.md
```

### 7.1 Storage 目录

FastArtisan 默认生成项目必须包含 `storage` 目录，用于存放运行时生成的文件、缓存和日志。该目录默认包含三个子目录：

| 目录 | 用途 |
| --- | --- |
| `storage/app` | 保存应用运行过程中生成或上传的业务文件，例如导出文件、临时上传文件、用户生成内容等 |
| `storage/framework` | 保存框架层生成的缓存、临时文件、运行时状态文件等 |
| `storage/logs` | 保存应用日志文件 |

约定：

- `storage` 目录结构应随项目模板一起生成。
- `storage/app`、`storage/framework`、`storage/logs` 默认使用 `.gitkeep` 保留空目录。
- 运行时生成的缓存、日志和业务文件不应提交到版本库。
- 生产环境可以将 `storage` 挂载为持久化卷，或按部署平台要求映射到外部存储。
- 日志默认可以输出到 stdout，若启用文件日志，应写入 `storage/logs`。

## 8. 模块设计

### 8.1 模块定位

模块是业务边界的第一层组织单位。一个模块通常对应一个业务域，例如：

- `users`
- `orders`
- `billing`
- `inventory`
- `notifications`
- `audit_logs`

模块内部自包含业务代码，外部只能通过公开服务或事件与其交互。

### 8.2 模块描述文件

每个模块包含一个 `module.py`，用于描述模块元数据和注册入口：

```python
from app.core.module import ModuleDefinition

module = ModuleDefinition(
    name="users",
    version="1.0.0",
    routers=[
        "app.modules.users.controllers.user_controller.router",
    ],
    providers=[
        "app.modules.users.services.user_service.UserService",
    ],
    events=[
        "app.modules.users.events.user_registered.UserRegistered",
    ],
)
```

模块描述文件用于：

- 自动发现路由。
- 自动注册事件监听器。
- 自动加载模块级命令。
- 自动生成模块清单。
- 支持未来模块启用和禁用。

### 8.3 模块内部约定

```text
modules/users/
  controllers/   HTTP 入口
  schemas/       请求和响应 schema
  models/        SQLAlchemy model
  repositories/  数据访问
  services/      应用服务
  gateways/      外部系统访问
  policies/      权限策略
  events/        领域事件
  listeners/     事件监听器
  jobs/          后台任务
  tests/         模块级测试
```

约束：

- Controller 不直接操作数据库。
- Controller 不编写复杂业务逻辑。
- Service 负责业务用例编排。
- Repository 只负责数据访问，不包含业务判断。
- Gateway 只负责外部服务调用。
- Schema 不泄露数据库内部字段。
- 模块之间避免直接 import 对方 repository 或 model。

## 9. 应用启动设计

### 9.1 `app/main.py`

`main.py` 保持轻量，只负责创建 FastAPI 实例：

```python
from app.bootstrap import create_app

app = create_app()
```

### 9.2 `app/bootstrap.py`

`create_app` 负责组合应用：

```python
from fastapi import FastAPI

from app.core.config import settings
from app.providers.app_provider import register_app
from app.providers.route_provider import register_routes
from app.providers.event_provider import register_events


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
```

### 9.3 Provider 机制

Provider 是轻量启动注册器，不是 Laravel Service Container 的复制品。

Provider 可负责：

- 注册中间件。
- 注册异常处理器。
- 注册路由。
- 注册事件监听器。
- 注册生命周期钩子。
- 初始化日志。

Provider 不应滥用为隐藏依赖的全局容器。

## 10. CLI 设计

### 10.1 命令风格

FastArtisan CLI 使用 Laravel Artisan 风格命名，同时保持 Python CLI 习惯：

```bash
fastartisan new my-service
fastartisan make:module users
fastartisan make:controller users UserController
fastartisan make:service users UserService
fastartisan make:repository users UserRepository
fastartisan make:model users User
fastartisan make:schema users User
fastartisan make:event users UserRegistered
fastartisan make:listener users SendWelcomeEmail
fastartisan make:job users SendUserEmailJob
fastartisan make:policy users UserPolicy
fastartisan make:command SyncUsersCommand
fastartisan migrate
fastartisan db:seed
fastartisan routes
fastartisan module:list
```

### 10.2 命令分类

| 分类 | 命令 | 说明 |
| --- | --- | --- |
| 项目 | `new` | 创建新项目 |
| 模块 | `make:module`, `module:list` | 创建和查看模块 |
| HTTP | `make:controller`, `routes` | 控制器和路由查看 |
| 业务 | `make:service`, `make:repository` | 业务层代码生成 |
| 数据 | `make:model`, `make:migration`, `migrate`, `db:seed` | 数据库相关 |
| 契约 | `make:schema`, `make:policy` | Schema 和权限 |
| 异步 | `make:event`, `make:listener`, `make:job` | 事件和任务 |
| 运维 | `serve`, `test`, `lint` | 本地开发和质量检查 |

### 10.3 CLI 交互规范

所有生成命令应支持：

- `--dry-run`：预览将要生成的文件。
- `--force`：允许覆盖已有文件。
- `--plain`：生成最小模板。
- `--api-version v1`：指定 API 版本。
- `--with-test`：同时生成测试文件。
- `--no-repository`：不生成 repository。

冲突处理：

- 默认不覆盖已有文件。
- 如果目标文件存在，提示使用 `--force`。
- `--dry-run` 输出文件路径和 diff 摘要。

## 11. 代码生成设计

### 11.1 模板引擎

建议使用 Jinja2 作为模板引擎。

模板上下文包含：

```text
project_name
module_name
class_name
snake_name
pascal_name
camel_name
plural_name
api_version
with_test
stream_enabled
provider_name
model_name
created_at
```

### 11.2 命名转换

统一命名规则：

| 输入 | 类型 | 输出示例 |
| --- | --- | --- |
| `user-profile` | module | `user_profiles` |
| `UserProfile` | class | `UserProfile` |
| `user_profile` | file | `user_profile.py` |
| `user_profiles` | table | `user_profiles` |
| `UserProfileService` | service | `user_profile_service.py` |

### 11.3 生成器接口

```python
from typing import Protocol


class Generator(Protocol):
    name: str

    def generate(self, context: dict) -> list[str]:
        ...
```

生成器应只负责生成文件，不负责业务运行时逻辑。

## 12. API 规范

### 12.1 路由规范

默认 REST 风格：

```text
GET    /api/v1/users
POST   /api/v1/users
GET    /api/v1/users/{user_id}
PATCH  /api/v1/users/{user_id}
DELETE /api/v1/users/{user_id}
```

约定：

- API 必须带版本号。
- 资源名使用复数。
- 路径使用 kebab-case 或 snake_case 二选一，默认推荐 kebab-case。
- 内部 Python 变量使用 snake_case。
- 普通 JSON 路由函数必须声明 response model。
- 路由函数默认使用 `async def`。

### 12.2 响应格式

默认成功响应：

```json
{
  "data": {},
  "message": "OK",
  "trace_id": "01HX..."
}
```

默认分页响应：

```json
{
  "data": [],
  "meta": {
    "page": 1,
    "page_size": 20,
    "total": 100,
    "pages": 5
  },
  "trace_id": "01HX..."
}
```

默认错误响应：

```json
{
  "error": {
    "code": "USER_NOT_FOUND",
    "message": "User not found",
    "details": {}
  },
  "trace_id": "01HX..."
}
```

### 12.3 异常分层

```text
AppException
  ValidationException
  AuthenticationException
  AuthorizationException
  ResourceNotFoundException
  ConflictException
  BusinessException
  InfrastructureException
```

异常处理原则：

- 业务异常应有稳定错误码。
- 对外错误信息不能泄露内部实现。
- 所有错误响应必须包含 `trace_id`。
- 未处理异常统一映射为 `INTERNAL_SERVER_ERROR`。

## 13. 配置系统

### 13.1 配置原则

- 使用 Pydantic Settings 管理配置。
- `.env` 用于本地开发，不提交真实密钥。
- `.env.example` 必须完整列出配置项。
- 配置按业务域分组。
- 测试环境使用独立配置。

### 13.2 配置结构

```python
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "FastArtisan App"
    app_env: str = "local"
    app_version: str = "0.1.0"
    debug: bool = False

    database_url: str
    redis_url: str | None = None
    jwt_secret_key: str
    jwt_algorithm: str = "HS256"

    class Config:
        env_file = ".env"
```

### 13.3 环境命名

默认支持：

- `local`
- `testing`
- `staging`
- `production`

## 14. 数据库设计

### 14.1 默认选型

- ORM：SQLAlchemy 2.x
- Migration：Alembic
- 默认数据库：PostgreSQL
- 默认驱动：asyncpg
- 测试数据库：SQLite + aiosqlite 或 PostgreSQL test database

### 14.2 Session 管理

数据库 session 默认使用 `AsyncSession`，通过 FastAPI dependency 注入：

```python
from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import async_session_factory


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with async_session_factory() as session:
        yield session
```

### 14.3 事务边界

推荐由 application service 或 use case 管理事务：

```python
class UserService:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    async def create_user(self, payload: CreateUserRequest) -> User:
        user = await self.user_repository.create(payload)
        return user
```

事务可以通过 Unit of Work 或 session context 实现，避免每个 repository 自行提交事务。

异步事务示例：

```python
async with session.begin():
    user = await user_repository.create(payload)
    await audit_repository.record_user_created(user.id)
```

原则：

- 普通 API 请求不应使用同步数据库 session。
- 阻塞型数据库驱动只能出现在明确隔离的兼容层中。
- 审计日志等旁路写入可以通过事件队列处理，避免阻塞主请求。

### 14.4 Repository 使用原则

Repository 是可选但推荐的企业项目边界。

适合使用 Repository：

- 查询逻辑复杂。
- 数据库访问需要复用。
- 需要隐藏 ORM 细节。
- 需要为测试替换数据访问实现。

不适合过度使用 Repository：

- 极简单 CRUD 项目。
- Repository 只是机械转发 ORM 方法。

FastArtisan 默认生成 repository，但允许通过 `--no-repository` 关闭。

## 15. 认证与权限

### 15.1 认证设计

默认提供 JWT Bearer Token 认证：

- 登录生成 access token。
- 可选 refresh token。
- 密码使用安全哈希算法。
- 当前用户通过 dependency 获取。

```python
CurrentUser = Annotated[User, Depends(get_current_user)]
```

### 15.2 权限设计

权限分为三层：

1. Role：角色，例如 `admin`、`manager`、`member`。
2. Permission：权限点，例如 `users.create`、`users.update`。
3. Policy：资源级判断，例如用户是否能编辑某个订单。

示例：

```python
def can_update_user(actor: User, target: User) -> bool:
    return actor.is_admin or actor.id == target.id
```

### 15.3 多租户扩展

FastArtisan 不默认强制多租户，但预留扩展点：

- `tenant_id` 上下文。
- tenant-aware repository。
- tenant middleware。
- tenant scope query helper。

## 16. 事件系统

### 16.1 设计目标

事件系统用于解耦模块之间的业务动作：

- 用户注册后发送欢迎邮件。
- 订单支付成功后扣减库存。
- 权限变更后写审计日志。

### 16.2 事件模型

```python
from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class UserRegistered:
    user_id: int
    occurred_at: datetime
```

### 16.3 事件分发

初期提供进程内异步 dispatcher：

```python
await dispatcher.dispatch(UserRegistered(user_id=user.id, occurred_at=now()))
```

后续支持：

- async listener
- sync listener adapter
- queue listener
- outbox pattern
- message broker adapter

## 17. 队列与后台任务

### 17.1 队列抽象

FastArtisan 提供队列接口，不强制绑定具体实现：

```python
from typing import Protocol


class Queue(Protocol):
    async def dispatch(self, job: object) -> None:
        ...
```

### 17.2 适配器

可支持：

- Celery
- Dramatiq
- RQ
- 本地内存队列，仅用于开发和测试

### 17.3 Job 结构

```python
class SendUserEmailJob:
    queue = "emails"

    def __init__(self, user_id: int):
        self.user_id = user_id

    async def handle(self) -> None:
        ...
```

## 18. 定时任务

定时任务通过 scheduler adapter 实现：

- 本地开发可使用 APScheduler。
- 生产环境推荐 Celery Beat、Kubernetes CronJob 或平台调度器。

命令示例：

```bash
fastartisan make:command SyncExpiredOrdersCommand
fastartisan schedule:list
fastartisan schedule:run
```

## 19. 日志与可观测性

### 19.1 日志规范

生产环境默认 JSON 日志：

```json
{
  "timestamp": "2026-05-19T10:00:00Z",
  "level": "info",
  "message": "request completed",
  "trace_id": "01HX...",
  "method": "GET",
  "path": "/api/v1/users",
  "status_code": 200,
  "duration_ms": 18
}
```

日志输出约定：

- 容器化部署默认优先输出到 stdout/stderr。
- 如果项目启用文件日志，默认写入 `storage/logs`。
- 日志文件不应提交到版本库。

### 19.2 Trace ID

每个请求必须有 `trace_id`：

- 如果请求头包含 `X-Request-ID`，优先使用。
- 否则服务端生成。
- 响应头和响应体都可带上 trace id。
- 所有日志记录 trace id。

### 19.3 健康检查

默认提供：

```text
GET /health
GET /health/live
GET /health/ready
```

`ready` 检查应覆盖：

- 数据库连接。
- Redis 连接，可选。
- 队列连接，可选。

### 19.4 指标和追踪

预留扩展：

- Prometheus metrics。
- OpenTelemetry tracing。
- Sentry error tracking。

## 20. 测试策略

### 20.1 测试分类

```text
tests/
  unit/
  integration/
  api/
  factories/
```

模块内部也可以放置近源测试：

```text
app/modules/users/tests/
```

### 20.2 默认测试工具

- pytest
- pytest-asyncio
- httpx TestClient 或 AsyncClient
- factory-boy 或 polyfactory
- coverage

### 20.3 测试规范

- Service 层必须有单元测试。
- Controller 层必须有 API 测试。
- Repository 层复杂查询必须有集成测试。
- 权限策略必须覆盖允许和拒绝场景。
- 异常响应必须覆盖错误码和状态码。
- 异步 service、repository 和 gateway 必须使用异步测试。

### 20.4 测试命令

```bash
fastartisan test
fastartisan test --unit
fastartisan test --integration
fastartisan test --coverage
```

## 21. 代码质量

默认工具：

- ruff：lint 和 import sort。
- mypy 或 pyright：类型检查。
- pytest：测试。
- coverage：覆盖率。
- pre-commit：提交前检查。

`pyproject.toml` 统一管理工具配置。

推荐质量门禁：

```text
ruff check .
ruff format --check .
mypy app
pytest
```

## 22. 安全规范

FastArtisan 生成项目必须内置以下安全默认项：

- 禁止生产环境开启 debug。
- `.env` 不提交仓库。
- 密码使用 bcrypt 或 argon2。
- JWT secret 必须来自环境变量。
- CORS 默认最小开放。
- 统一认证失败响应。
- 统一权限失败响应。
- 请求体大小限制。
- 可选速率限制。
- 对外错误不暴露 stack trace。
- 依赖包定期扫描漏洞。

## 23. 部署设计

### 23.1 Docker

默认生成：

- `Dockerfile`
- `docker-compose.yml`
- `docker/entrypoint.sh`
- `.dockerignore`

默认服务：

- API service
- PostgreSQL
- Redis，可选

### 23.2 运行方式

开发环境：

```bash
fastartisan serve
```

生产环境：

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

或：

```bash
gunicorn app.main:app -k uvicorn.workers.UvicornWorker
```

### 23.3 CI/CD

默认生成 GitHub Actions 或 GitLab CI 模板：

```text
install dependencies
run lint
run type check
run tests
build docker image
publish artifact
```

## 24. 文档体系

生成项目应包含：

```text
README.md
docs/
  architecture.md
  api-conventions.md
  module-guide.md
  development-guide.md
  deployment-guide.md
  adr/
```

文档原则：

- README 负责快速开始。
- `development-guide` 负责团队开发规范。
- `module-guide` 负责模块创建和边界约束。
- `architecture` 负责整体架构说明。
- `adr` 记录关键架构决策。

## 25. 插件与扩展设计

FastArtisan 后续可以支持插件机制：

```text
fastartisan plugin install auth-jwt
fastartisan plugin install queue-celery
fastartisan plugin install observability-otel
fastartisan plugin install ai-inference
fastartisan plugin install openai-compatible
```

插件可扩展：

- CLI 命令。
- 代码模板。
- 项目 provider。
- 配置项。
- 依赖包。
- 文档片段。

插件接口需要保持克制，优先满足项目生成和代码生成场景。

### 25.1 AI/LLM 插件方向

AI/LLM 推理服务不进入核心 MVP，后续以插件形式提供。这样核心项目保持通用企业后端定位，同时仍然给 AI 工程场景留下扩展空间。

AI/LLM 插件可以提供：

- `make:inference`、`make:llm-gateway`、`make:stream-controller` 等命令。
- `/api/v1/ai/*` 企业 API 模板。
- OpenAI-compatible `/v1/*` 路由模板。
- SSE 或其他流式输出 helper。
- 模型网关、usage 统计、推理并发控制和超时处理。
- 相关测试模板和部署文档。

## 26. 默认技术栈

| 能力 | 默认选择 | 说明 |
| --- | --- | --- |
| Web 框架 | FastAPI | 保持原生能力 |
| CLI | Typer | 类型友好的 Python CLI |
| Schema | Pydantic | 请求响应和配置 |
| ORM | SQLAlchemy 2.x Async | 默认异步数据库访问 |
| Migration | Alembic | SQLAlchemy 标准迁移 |
| Database | PostgreSQL | 生产默认推荐 |
| Database Driver | asyncpg | PostgreSQL 异步驱动 |
| HTTP Client | httpx.AsyncClient | 外部 API 调用 |
| Test | pytest | Python 测试标准 |
| HTTP Test | httpx | 支持异步测试 |
| Lint | ruff | 快速统一风格 |
| Type Check | mypy / pyright | 可配置 |
| Template | Jinja2 | 成熟代码生成模板 |
| Auth | JWT | 默认认证能力 |
| Queue | Adapter based | 不绑定具体队列 |
| Deploy | Docker | 通用交付方式 |

## 27. 项目初始化体验

理想开发体验：

```bash
uv tool install fastartisan

fastartisan new billing-service
cd billing-service

cp .env.example .env
uv sync --extra dev
uv run fastartisan migrate
uv run fastartisan db:seed
uv run uvicorn app.main:app --reload
```

然后访问：

```text
http://localhost:8000/docs
http://localhost:8000/health
```

## 28. 典型开发流程

创建用户模块：

```bash
fastartisan make:module users
fastartisan make:model users User
fastartisan make:schema users User
fastartisan make:repository users UserRepository
fastartisan make:service users UserService
fastartisan make:controller users UserController --resource
fastartisan make:policy users UserPolicy
fastartisan make:event users UserRegistered
fastartisan make:listener users SendWelcomeEmail
fastartisan make:job users SendWelcomeEmailJob
fastartisan make:migration create_users_table
fastartisan migrate
fastartisan test
```

生成后的开发边界：

- 在 schema 中定义请求和响应结构。
- 在 model 中定义数据库结构。
- 在 repository 中定义数据访问。
- 在 service 中编写业务流程。
- 在 controller 中绑定 HTTP 路由。
- 在 policy 中编写权限规则。
- 在 tests 中补充测试。

## 29. 版本路线图

### 29.1 MVP 版本

目标：完成最小可用脚手架。

范围：

- `fastartisan new`
- 异步优先的基础项目模板。
- FastAPI app factory。
- Pydantic settings。
- SQLAlchemy AsyncSession。
- Alembic 初始化。
- 统一异常处理。
- 统一响应结构。
- `make:module`
- `make:controller`
- `make:schema`
- `make:model`
- `make:service`
- `make:repository`
- pytest 基础配置。
- Docker 基础配置。

验收标准：

- 一条命令生成项目。
- 生成项目可以启动。
- `/health` 和 `/docs` 可访问。
- 能创建一个模块并完成基础 CRUD。
- 测试命令可运行。

### 29.2 v0.2

目标：补齐企业项目常用基础设施。

范围：

- JWT 认证模板。
- RBAC 权限模板。
- Policy 生成器。
- 分页工具。
- Trace ID middleware。
- JSON 日志。
- `fastartisan routes`。
- `fastartisan db:seed`。
- GitHub Actions 模板。

### 29.3 v0.3

目标：支持异步业务扩展。

范围：

- 事件系统。
- Listener 生成器。
- Job 生成器。
- Queue adapter 抽象。
- Celery adapter。
- Scheduler 命令。

### 29.4 v0.4

目标：增强模块化和插件能力。

范围：

- 模块发现。
- 模块启用和禁用。
- 插件模板扩展。
- 项目配置文件 `fastartisan.toml`。
- 生成器 dry-run diff。

### 29.5 v1.0

目标：稳定企业可用版本。

范围：

- 稳定 CLI API。
- 稳定模板结构。
- 完整文档。
- 示例项目。
- 迁移指南。
- 插件开发指南。
- 生产部署最佳实践。

## 30. 风险与权衡

### 30.1 过度框架化

风险：FastArtisan 如果封装过多，会削弱 FastAPI 简洁透明的优势。

应对：

- 保持生成代码可读。
- 保持 FastAPI 原生接口可见。
- 少做运行时魔法。
- 优先模板约定，谨慎引入复杂框架层。

### 30.2 Laravel 模仿过度

风险：为了追求 Laravel 体验，引入不适合 Python 的 Facade、全局容器、ActiveRecord 模式。

应对：

- 只借鉴开发体验和工程规范。
- 实现方式坚持 Pythonic。
- 依赖显式传递。
- 类型提示优先。

### 30.3 Repository 模式滥用

风险：简单 CRUD 项目中 repository 可能只是机械转发，增加代码量。

应对：

- 支持 `--no-repository`。
- 文档明确 repository 的使用边界。
- 对简单模块提供 `--plain` 模板。

### 30.4 异步与同步混用

风险：FastArtisan 默认异步优先，但数据库、队列和第三方 SDK 未必都提供原生 async 接口，混用可能造成事件循环阻塞、吞吐下降和排查困难。

应对：

- 模板默认 async，阻塞调用必须显式隔离。
- 不在同一模块中随意混用 session 类型。
- 对阻塞型 SDK 使用线程池、进程池、队列或独立服务。
- 文档提供选择建议。

### 30.5 模板升级困难

风险：项目生成后，模板升级难以自动同步。

应对：

- 把脚手架生成代码视为起点，不强制持续接管。
- 对核心公共能力尽量以包依赖方式提供。
- 对模板升级提供迁移文档，而不是盲目覆盖。

## 31. 成功标准

FastArtisan 达到企业可用状态时，应满足：

- 新项目可以在 5 分钟内启动。
- 新模块可以在 1 分钟内生成完整骨架。
- 默认结构能支撑中大型模块化单体项目。
- 统一异常、日志、配置、数据库、测试、部署规范。
- 默认代码模板采用异步处理模型。
- 生成代码易读、易改、易测试。
- 团队成员能通过文档快速理解开发边界。
- 不熟悉 FastAPI 的 Laravel 开发者能快速上手。
- 熟悉 FastAPI 的 Python 开发者不会觉得被过度封装。

## 32. 总结

FastArtisan 的核心价值不是替代 FastAPI，而是为 FastAPI 提供企业团队真正需要的工程化默认值，尤其是异步优先、模块化和可交付的工程结构。

它应该像 Laravel 一样让开发者感到顺手，像 FastAPI 一样保持清晰、显式、类型友好，像企业级后端脚手架一样提供稳定的结构、规范和交付基础。

最终目标是让团队把注意力放在业务建模和系统演进上，而不是在每个项目里反复争论目录怎么放、异常怎么回、日志怎么打、数据库怎么连、测试怎么写。
