import re

def remove_whitespace(value):
    return value.strip()

def to_snake_case(value):
    value = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", value)
    return value.lower().replace(" ", "_")

def is_empty(value):
    return not str(value).strip()