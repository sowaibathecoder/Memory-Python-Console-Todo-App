from src.operations import add_task, list_tasks, update_task, delete_task, toggle_complete
from src.cli import prompt_title, prompt_description_optional, prompt_task_id, confirm_delete


def display_menu():
    """Display the main menu options."""
    print("\n--- Todo App Menu ---")
    print("1. Add task")
    print("2. View tasks")
    print("3. Mark task as complete/incomplete")
    print("4. Update task")
    print("5. Delete task")
    print("6. Exit")
    print("---------------------")


def main():
    """Main application loop."""
    while True:
        display_menu()
        choice = input("Select an option (1-6): ").strip()

        if choice == "1":
            # Add task
            try:
                title = prompt_title()
                description = prompt_description_optional()
                new_task = add_task(title, description)
                print(f"Task {new_task.id} added: {new_task.title}")
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == "2":
            # View tasks
            result = list_tasks()
            print(result)

        elif choice == "3":
            # Mark task as complete/incomplete
            task_id = prompt_task_id()
            result = toggle_complete(task_id)
            print(result)

        elif choice == "4":
            # Update task
            task_id = prompt_task_id()
            from src.storage import _find_task
            task = _find_task(task_id)
            if not task:
                print("Task not found. Please try again.")
                continue

            print(f"Current title: {task.title}")
            new_title_input = input("Enter new title (press Enter to keep current): ").strip()
            new_title = new_title_input if new_title_input else None

            print(f"Current description: {task.description or 'None'}")
            new_description_input = input("Enter new description (press Enter to keep current): ").strip()
            new_description = new_description_input if new_description_input else None

            result = update_task(task_id, new_title, new_description)
            print(result)

        elif choice == "5":
            # Delete task
            task_id = prompt_task_id()
            from src.storage import _find_task
            task = _find_task(task_id)
            if not task:
                print("Task not found. Please try again.")
                continue

            print(f"Task {task_id}: {task.title}")
            if confirm_delete():
                result = delete_task(task_id)
                print(result)
            else:
                print("Deletion cancelled.")

        elif choice == "6":
            # Exit
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
