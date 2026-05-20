import re


def to_snake(value: str) -> str:
    value = value.replace("-", "_").replace(" ", "_")
    value = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", value)
    value = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", value)
    value = re.sub(r"_+", "_", value)
    return value.strip("_").lower()


def to_pascal(value: str) -> str:
    return "".join(part.capitalize() for part in to_snake(value).split("_") if part)


def to_camel(value: str) -> str:
    pascal = to_pascal(value)
    return pascal[:1].lower() + pascal[1:]


def pluralize(value: str) -> str:
    snake = to_snake(value)
    if snake.endswith("y") and len(snake) > 1 and snake[-2] not in "aeiou":
        return f"{snake[:-1]}ies"
    if snake.endswith("s"):
        return snake
    if snake.endswith(("x", "z", "ch", "sh")):
        return f"{snake}es"
    return f"{snake}s"


def singularize(value: str) -> str:
    snake = to_snake(value)
    if snake.endswith("ies") and len(snake) > 3:
        return f"{snake[:-3]}y"
    if snake.endswith("ses") or snake.endswith("xes") or snake.endswith("zes"):
        return snake[:-2]
    if snake.endswith("s") and len(snake) > 1:
        return snake[:-1]
    return snake
