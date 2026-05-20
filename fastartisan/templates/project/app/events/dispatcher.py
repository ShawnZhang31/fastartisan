from collections import defaultdict
from collections.abc import Awaitable, Callable
from typing import Any

Listener = Callable[[Any], Awaitable[None]]


class EventDispatcher:
    def __init__(self):
        self._listeners: dict[type[Any], list[Listener]] = defaultdict(list)

    def listen(self, event_type: type[Any], listener: Listener) -> None:
        self._listeners[event_type].append(listener)

    async def dispatch(self, event: Any) -> None:
        for listener in self._listeners[type(event)]:
            await listener(event)


dispatcher = EventDispatcher()

