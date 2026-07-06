from pydantic import BaseModel
from typing import Optional



class Task(BaseModel):
    id: int | None = None
    title: str
    description: Optional[str] = None
    completed: bool = False

