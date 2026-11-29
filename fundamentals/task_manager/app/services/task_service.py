from ..models import Task

def create_task(name: str) -> Task:
    return Task(name)