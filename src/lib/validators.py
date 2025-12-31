def validate_task_title(title: str) -> bool:
    """
    Validate that a task title is not empty or just whitespace
    :param title: The title to validate
    :return: True if valid, False otherwise
    """
    if not title:
        return False
    if not title.strip():
        return False
    return True


def validate_task_id(task_id: int) -> bool:
    """
    Validate that a task ID is a positive integer
    :param task_id: The ID to validate
    :return: True if valid, False otherwise
    """
    if not isinstance(task_id, int):
        return False
    if task_id <= 0:
        return False
    return True