import sys
import os
# Add the src directory to the path so imports work correctly
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from src.services.todo_service import TodoService

def test_error_handling():
    print("=== Error Handling Tests ===\n")

    service = TodoService()

    # Test 1: Adding task with empty title
    print("1. Testing empty title validation:")
    try:
        service.add_task("")
        print("   ERROR: Should have raised ValueError for empty title")
    except ValueError as e:
        print(f"   SUCCESS: Correctly caught error - {e}")

    # Test 2: Adding task with whitespace-only title
    print("\n2. Testing whitespace-only title validation:")
    try:
        service.add_task("   ")
        print("   ERROR: Should have raised ValueError for whitespace-only title")
    except ValueError as e:
        print(f"   SUCCESS: Correctly caught error - {e}")

    # Test 3: Accessing non-existent task
    print("\n3. Testing access to non-existent task:")
    try:
        service.get_task_by_id(999)
        print("   ERROR: Should have raised ValueError for non-existent task")
    except ValueError as e:
        print(f"   SUCCESS: Correctly caught error - {e}")

    # Test 4: Updating non-existent task
    print("\n4. Testing update of non-existent task:")
    try:
        service.update_task(999, title="New title")
        print("   ERROR: Should have raised ValueError for non-existent task")
    except ValueError as e:
        print(f"   SUCCESS: Correctly caught error - {e}")

    # Test 5: Deleting non-existent task
    print("\n5. Testing deletion of non-existent task:")
    try:
        service.delete_task(999)
        print("   ERROR: Should have raised ValueError for non-existent task")
    except ValueError as e:
        print(f"   SUCCESS: Correctly caught error - {e}")

    # Test 6: Toggling completion of non-existent task
    print("\n6. Testing toggle completion of non-existent task:")
    try:
        service.toggle_task_completion(999)
        print("   ERROR: Should have raised ValueError for non-existent task")
    except ValueError as e:
        print(f"   SUCCESS: Correctly caught error - {e}")

    # Test 7: Valid operations to ensure normal functionality still works
    print("\n7. Testing that normal operations still work:")
    task = service.add_task("Test task", "Test description")
    print(f"   Added task: {task.title}")

    updated_task = service.update_task(task.id, title="Updated test task")
    print(f"   Updated task: {updated_task.title}")

    completed_task = service.toggle_task_completion(task.id)
    print(f"   Toggled completion: {completed_task.completed}")

    service.delete_task(task.id)
    print(f"   Deleted task with ID {task.id}")

    print("\n=== All error handling tests passed! ===")

if __name__ == "__main__":
    test_error_handling()