import sys
import os
# Add the src directory to the path so imports work correctly
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from src.services.todo_service import TodoService

def demo_all_features():
    print("=== Todo App Feature Demo ===\n")

    # Create service instance
    service = TodoService()

    # Demo 1: Add tasks
    print("1. ADDING TASKS:")
    task1 = service.add_task("Buy groceries", "Milk, bread, eggs, cheese")
    print(f"   Added: '{task1.title}' (ID: {task1.id})")

    task2 = service.add_task("Walk the dog")
    print(f"   Added: '{task2.title}' (ID: {task2.id})")

    task3 = service.add_task("Finish project", "Complete the todo app implementation")
    print(f"   Added: '{task3.title}' (ID: {task3.id})")

    # Demo 2: View tasks
    print("\n2. VIEWING ALL TASKS:")
    all_tasks = service.get_all_tasks()
    for task in all_tasks:
        status = "[x]" if task.completed else "[ ]"
        print(f"   ID: {task.id} | {status} | {task.title}")
        if task.description:
            print(f"      Description: {task.description}")

    # Demo 3: Update a task
    print("\n3. UPDATING A TASK:")
    updated_task = service.update_task(task1.id, title="Buy groceries and cook dinner", description="Milk, bread, eggs, cheese, pasta")
    print(f"   Updated task {updated_task.id}: '{updated_task.title}'")

    # Demo 4: Toggle completion status
    print("\n4. TOGGLING TASK COMPLETION:")
    completed_task = service.toggle_task_completion(task2.id)
    print(f"   Toggled task {completed_task.id} to {'completed' if completed_task.completed else 'incomplete'}")

    # Verify the status changed
    completed_task = service.toggle_task_completion(task2.id)  # Toggle back
    print(f"   Toggled task {completed_task.id} back to {'completed' if completed_task.completed else 'incomplete'}")

    # Demo 5: Delete a task
    print("\n5. DELETING A TASK:")
    service.delete_task(task3.id)
    print(f"   Deleted task with ID {task3.id}")

    # Show remaining tasks
    print("\n6. REMAINING TASKS AFTER DELETION:")
    remaining_tasks = service.get_all_tasks()
    for task in remaining_tasks:
        status = "[x]" if task.completed else "[ ]"
        print(f"   ID: {task.id} | {status} | {task.title}")

    print("\n=== All features demonstrated successfully! ===")

if __name__ == "__main__":
    demo_all_features()