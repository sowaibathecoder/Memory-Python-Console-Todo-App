from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo task with id, title, description, completion status, and creation timestamp.
    """
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
    created_at: datetime = None

    def __post_init__(self):
        """
        Set the created_at timestamp to current UTC time if not provided.
        """
        if self.created_at is None:
            self.created_at = datetime.utcnow()