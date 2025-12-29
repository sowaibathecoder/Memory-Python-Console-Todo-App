"""
Core business logic functions for the todo application.
"""
from typing import Optional
from datetime import datetime
from .models import Task
from .storage import tasks, _next_id


def add_task(title: str, description: Optional[str] = None) -> Task:
    """
    Add a new task to the in-memory storage.

    Args:
        title: The title of the task (required, 1-100 characters after stripping)
        description: Optional description of the task (max 500 characters)

    Returns:
        The newly created Task object
    """
    # Strip whitespace from title and validate
    title = title.strip()
    if not title:
        raise ValueError("Title is required")
    if len(title) > 100:
        raise ValueError("Title must be 1-100 characters")

    # Process description if provided
    processed_description = None
    if description is not None:
        processed_description = description.strip()
        if len(processed_description) > 500:
            raise ValueError("Description must be at most 500 characters")

    # Create new task with next available ID
    new_task = Task(
        id=_next_id(),
        title=title,
        description=processed_description,
        completed=False,
        created_at=datetime.utcnow()
    )

    # Add to storage
    tasks.append(new_task)

    return new_task


def list_tasks() -> str:
    """
    Generate a formatted string of all tasks for display.

    Returns:
        Formatted string representation of all tasks
    """
    if not tasks:
        return "No tasks yet."

    task_list = []
    for task in tasks:
        status = "[x]" if task.completed else "[ ]"
        created_str = task.created_at.strftime("%Y-%m-%d %H:%M")

        if task.completed:
            task_line = f"{status} {task.id}. {task.title} (completed)"
        else:
            task_line = f"{status} {task.id}. {task.title} (created: {created_str})"

        task_list.append(task_line)

        # Add description if it exists
        if task.description:
            task_list.append(f"    Description: {task.description}")

    return "\n".join(task_list)


def update_task(task_id: int, new_title: str = None, new_description: str = None) -> str:
    """
    Update an existing task's title and/or description.

    Args:
        task_id: The ID of the task to update
        new_title: New title (optional, if provided will replace current title)
        new_description: New description (optional, if provided will replace current description)

    Returns:
        Success or error message
    """
    from .storage import _find_task, _find_index

    task = _find_task(task_id)
    if not task:
        return "Task not found. Please try again."

    # Update title if provided
    if new_title is not None:
        new_title = new_title.strip()
        if new_title:  # Only update if the new title is not empty
            if len(new_title) > 100:
                return "Title must be 1-100 characters"
            task.title = new_title
        else:
            return "Title cannot be empty. Please try again."

    # Update description if provided
    if new_description is not None:
        new_description = new_description.strip()
        if len(new_description) > 500:
            return "Description must be at most 500 characters"
        task.description = new_description if new_description else None

    return f"Task {task_id} updated."


def delete_task(task_id: int) -> str:
    """
    Delete a task by its ID.

    Args:
        task_id: The ID of the task to delete

    Returns:
        Success or error message
    """
    from .storage import tasks, _find_task, _find_index

    task = _find_task(task_id)
    if not task:
        return "Task not found. Please try again."

    task_index = _find_index(task_id)
    if task_index is not None:
        deleted_task = tasks.pop(task_index)
        return f"Task {task_id} deleted."

    return "Task not found. Please try again."


def toggle_complete(task_id: int) -> str:
    """
    Toggle the completion status of a task.

    Args:
        task_id: The ID of the task to toggle

    Returns:
        Success or error message
    """
    from .storage import _find_task

    task = _find_task(task_id)
    if not task:
        return "Task not found. Please try again."

    task.completed = not task.completed
    status = "complete" if task.completed else "incomplete"
    return f"Task {task_id} marked as {status}."