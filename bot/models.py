from dataclasses import dataclass


@dataclass
class SessionState:
    language: str = 'Python'


class BotStates:
    ACTIVE = 'active'
    INACTIVE = 'inactive'