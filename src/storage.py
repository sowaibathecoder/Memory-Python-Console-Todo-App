"""
Module-level storage for tasks in memory.
"""
from typing import List, Optional
from .models import Task


# Module-level list to store all tasks in memory
tasks: List[Task] = []


def _next_id() -> int:
    """
    Get the next available ID for a new task.
    Returns 1 if the tasks list is empty, otherwise returns max ID + 1.
    """
    if not tasks:
        return 1
    return max(task.id for task in tasks) + 1


def _find_task(task_id: int) -> Optional[Task]:
    """
    Find a task by its ID.

    Args:
        task_id: The ID of the task to find

    Returns:
        The Task object if found, None otherwise
    """
    for task in tasks:
        if task.id == task_id:
            return task
    return None


def _find_index(task_id: int) -> Optional[int]:
    """
    Find the index of a task by its ID.

    Args:
        task_id: The ID of the task to find

    Returns:
        The index of the task if found, None otherwise
    """
    for index, task in enumerate(tasks):
        if task.id == task_id:
            return index
    return None