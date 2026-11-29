from enum import Enum

class Status(Enum):
    ACTIVE = 'active'
    COMPLETED = 'completed'
    FAILED = 'failed'

    def __str__(self):
        return self.value

class Task:
    def __init__(self, name: str) -> None:
        self.name = name
        self.status = Status.ACTIVE

    def __str__(self):
        return f'Название задачи: {self.name}\nСтатус задачи: {self.status}\n\n'
