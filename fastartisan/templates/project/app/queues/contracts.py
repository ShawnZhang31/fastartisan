from typing import Protocol


class Queue(Protocol):
    async def dispatch(self, job: object) -> None:
        ...

