from contextvars import ContextVar

trace_id_context: ContextVar[str | None] = ContextVar("trace_id", default=None)


def get_trace_id() -> str | None:
    return trace_id_context.get()


def set_trace_id(trace_id: str):
    return trace_id_context.set(trace_id)


def reset_trace_id(token) -> None:
    trace_id_context.reset(token)

