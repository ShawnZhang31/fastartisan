from dataclasses import dataclass, field


@dataclass(frozen=True)
class ModuleDefinition:
    name: str
    version: str = "0.1.0"
    routers: list[str] = field(default_factory=list)
    providers: list[str] = field(default_factory=list)
    events: list[str] = field(default_factory=list)

