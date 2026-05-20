from dataclasses import dataclass

from fastartisan.core.naming import pluralize, singularize, to_camel, to_pascal, to_snake


@dataclass(frozen=True)
class NameContext:
    raw: str
    snake: str
    pascal: str
    camel: str
    plural: str
    singular: str

    @classmethod
    def from_value(cls, value: str) -> "NameContext":
        snake = to_snake(value)
        return cls(
            raw=value,
            snake=snake,
            pascal=to_pascal(value),
            camel=to_camel(value),
            plural=pluralize(value),
            singular=singularize(value),
        )

