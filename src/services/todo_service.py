from typing import List, Optional
from src.models.task import Task


class TodoService:
    def __init__(self):
        self.tasks: List[Task] = []
        self.next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task to the in-memory store
        :param title: Required task title, must not be empty
        :param description: Optional task description
        :return: Task object with assigned ID
        :raises: ValueError if title is empty
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty")

        task = Task(id=self.next_id, title=title.strip(), description=description.strip())
        self.tasks.append(task)
        self.next_id += 1
        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks from the in-memory store
        :return: List of all Task objects in the system
        """
        return self.tasks

    def get_task_by_id(self, task_id: int) -> Task:
        """
        Retrieve a specific task by its ID
        :param task_id: Unique identifier of the task
        :return: Task object if found
        :raises: ValueError if task_id does not exist
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        raise ValueError(f"Task with ID {task_id} does not exist")

    def update_task(self, task_id: int, title: str = None, description: str = None) -> Task:
        """
        Update an existing task's title or description
        :param task_id: Unique identifier of the task to update
        :param title: Optional new title
        :param description: Optional new description
        :return: Updated Task object
        :raises: ValueError if task_id does not exist
        """
        task = self.get_task_by_id(task_id)

        if title is not None:
            if not title.strip():
                raise ValueError("Title cannot be empty")
            task.title = title.strip()

        if description is not None:
            task.description = description.strip()

        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Remove a task from the in-memory store
        :param task_id: Unique identifier of the task to delete
        :return: True if deletion was successful, False otherwise
        :raises: ValueError if task_id does not exist
        """
        task = self.get_task_by_id(task_id)
        self.tasks.remove(task)
        return True

    def toggle_task_completion(self, task_id: int) -> Task:
        """
        Toggle the completion status of a task
        :param task_id: Unique identifier of the task to toggle
        :return: Updated Task object with toggled completion status
        :raises: ValueError if task_id does not exist
        """
        task = self.get_task_by_id(task_id)
        task.completed = not task.completed
        return task