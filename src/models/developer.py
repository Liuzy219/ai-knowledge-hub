
from dataclasses import dataclass

@dataclass
class Developer:
    name: str
    experience: int
    skills: list[str]
    city: str = None

