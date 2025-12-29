"""
CLI interface for the todo application using Typer.
"""
import typer
from typing import Optional


app = typer.Typer()


def prompt_title() -> str:
    """
    Prompt the user for a task title with validation.

    Returns:
        The validated title string
    """
    while True:
        title = input("Enter task title: ").strip()
        if title:
            if len(title) > 100:
                print("Title must be 1-100 characters. Please try again.")
                continue
            return title
        else:
            print("Title is required. Try again.")


def prompt_description_optional() -> Optional[str]:
    """
    Prompt the user for an optional task description.

    Returns:
        The description string or None if empty
    """
    description = input("Enter description (optional): ").strip()
    return description if description else None


def prompt_task_id() -> int:
    """
    Prompt the user for a task ID with validation.

    Returns:
        The validated task ID as an integer
    """
    while True:
        try:
            task_id_input = input("Enter task ID: ").strip()
            task_id = int(task_id_input)
            return task_id
        except ValueError:
            print("Please enter a valid number for the task ID.")


def confirm_delete() -> bool:
    """
    Prompt the user for confirmation to delete a task.

    Returns:
        True if user confirms with 'y' or 'Y', False otherwise
    """
    confirmation = input("Delete this task? (y/N): ").strip().lower()
    return confirmation in ['y', 'yes']


if __name__ == "__main__":
    app()