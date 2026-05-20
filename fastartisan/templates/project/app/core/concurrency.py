import asyncio
from collections.abc import Awaitable, Callable
from typing import TypeVar

T = TypeVar("T")


class AsyncLimiter:
    def __init__(self, limit: int):
        self._semaphore = asyncio.Semaphore(limit)

    async def run(self, func: Callable[[], Awaitable[T]]) -> T:
        async with self._semaphore:
            return await func()

