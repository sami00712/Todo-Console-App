import sys
import os
# Add the src directory to the path so imports work correctly
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from services.todo_service import TodoService


def display_menu():
    """Show the main menu with numbered options"""
    print("\n--- Todo App Menu ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete/Incomplete")
    print("6. Exit")
    print("----------------------")


def get_user_choice() -> int:
    """Get the user's menu selection"""
    try:
        choice = int(input("Enter your choice (1-6): "))
        return choice
    except ValueError:
        print("Invalid input. Please enter a number.")
        return -1


def handle_user_input(choice: int, service: TodoService):
    """Process the user's menu selection"""
    if choice == 1:
        add_task(service)
    elif choice == 2:
        view_tasks(service)
    elif choice == 3:
        update_task(service)
    elif choice == 4:
        delete_task(service)
    elif choice == 5:
        toggle_task_completion(service)
    elif choice == 6:
        print("Goodbye!")
        return False  # Signal to exit
    else:
        print("Invalid choice. Please enter a number between 1 and 6.")
    return True  # Continue running


def add_task(service: TodoService):
    """Handle adding a new task"""
    title = input("Enter task title: ").strip()
    description = input("Enter task description (optional): ").strip()

    try:
        task = service.add_task(title, description)
        print(f"Task added successfully with ID: {task.id}")
    except ValueError as e:
        print(f"Error: {e}")


def view_tasks(service: TodoService):
    """Handle viewing all tasks"""
    tasks = service.get_all_tasks()

    if not tasks:
        print("No tasks found.")
        return

    print("\n--- All Tasks ---")
    for task in tasks:
        status = "[x]" if task.completed else "[ ]"
        print(f"ID: {task.id} | {status} | {task.title}")
        if task.description:
            print(f"     Description: {task.description}")
    print("-----------------")


def update_task(service: TodoService):
    """Handle updating an existing task"""
    try:
        task_id = int(input("Enter task ID to update: "))
        task = service.get_task_by_id(task_id)

        print(f"Current title: {task.title}")
        new_title = input("Enter new title (or press Enter to keep current): ").strip()

        print(f"Current description: {task.description}")
        new_description = input("Enter new description (or press Enter to keep current): ").strip()

        # Only update if user provided new values
        updated_title = new_title if new_title else None
        updated_description = new_description if new_description else None

        if updated_title is not None or updated_description != "":
            if updated_description == "":
                # User pressed Enter, so don't update description
                updated_description = None
            elif new_description == task.description:
                # User entered the same as current, so don't update
                updated_description = None

        updated_task = service.update_task(task_id, updated_title, updated_description)
        print(f"Task {updated_task.id} updated successfully.")

    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Invalid task ID: {e}")


def delete_task(service: TodoService):
    """Handle deleting a task"""
    try:
        task_id = int(input("Enter task ID to delete: "))
        service.delete_task(task_id)
        print(f"Task {task_id} deleted successfully.")
    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Invalid task ID: {e}")


def toggle_task_completion(service: TodoService):
    """Handle toggling task completion status"""
    try:
        task_id = int(input("Enter task ID to toggle completion: "))
        task = service.toggle_task_completion(task_id)
        status = "completed" if task.completed else "incomplete"
        print(f"Task {task.id} marked as {status}.")
    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Invalid task ID: {e}")


def main():
    """Main application entry point"""
    service = TodoService()
    print("Welcome to the Todo App!")

    running = True
    while running:
        display_menu()
        choice = get_user_choice()
        if choice != -1:  # -1 indicates invalid input
            running = handle_user_input(choice, service)


if __name__ == "__main__":
    main()