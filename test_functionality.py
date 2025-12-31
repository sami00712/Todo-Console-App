from src.services.todo_service import TodoService

def test_basic_functionality():
    service = TodoService()

    # Test adding tasks
    task1 = service.add_task("Buy groceries", "Milk, bread, eggs")
    print(f"Added task: {task1.title} (ID: {task1.id})")

    task2 = service.add_task("Walk the dog")
    print(f"Added task: {task2.title} (ID: {task2.id})")

    # Test viewing tasks
    print("\nAll tasks:")
    all_tasks = service.get_all_tasks()
    for task in all_tasks:
        status = "[x]" if task.completed else "[ ]"
        print(f"ID: {task.id} | {status} | {task.title} - {task.description}")

    # Test updating a task
    updated_task = service.update_task(task1.id, title="Buy groceries and cook dinner", description="Milk, bread, eggs, pasta")
    print(f"\nUpdated task: {updated_task.title}")

    # Test toggling completion
    completed_task = service.toggle_task_completion(task1.id)
    print(f"Toggled completion for task {completed_task.id}, now completed: {completed_task.completed}")

    # Test deleting a task
    service.delete_task(task2.id)
    print(f"Deleted task with ID {task2.id}")

    # View remaining tasks
    print("\nRemaining tasks:")
    remaining_tasks = service.get_all_tasks()
    for task in remaining_tasks:
        status = "[x]" if task.completed else "[ ]"
        print(f"ID: {task.id} | {status} | {task.title}")

if __name__ == "__main__":
    test_basic_functionality()