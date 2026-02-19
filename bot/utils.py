import random


def random_greeting() -> str:
    greetings = [
        "Hey there!",
        "Hello!",
        "Hi, how can I assist you?",
    ]
    return random.choice(greetings)


def validate_message(message: str) -> bool:
    return len(message) > 0 and len(message) < 1024


def format_code_block(code: str) -> str:
    return f"```\n{code}\n```"