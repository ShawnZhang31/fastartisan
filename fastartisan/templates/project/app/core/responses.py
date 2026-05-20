from typing import Any

from app.core.context import get_trace_id


def success(
    data: Any = None,
    *,
    message: str = "OK",
    trace_id: str | None = None,
) -> dict[str, Any]:
    return {
        "data": data,
        "message": message,
        "trace_id": trace_id or get_trace_id(),
    }


def paginated(
    data: list[Any],
    *,
    page: int,
    page_size: int,
    total: int,
    trace_id: str | None = None,
) -> dict[str, Any]:
    pages = 0 if total == 0 else ((total - 1) // page_size) + 1
    return {
        "data": data,
        "meta": {
            "page": page,
            "page_size": page_size,
            "total": total,
            "pages": pages,
        },
        "trace_id": trace_id or get_trace_id(),
    }
