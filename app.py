"""Tiny greeting module used for plugin testing."""


def greet(name):
    if not name or not name.strip():
        return "Hello, stranger!"
    return f"Hello, {name}!"
