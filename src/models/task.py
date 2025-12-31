from dataclasses import dataclass
from typing import List

@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    completed: bool = False