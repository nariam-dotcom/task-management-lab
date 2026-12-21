

from datetime import datetime


def validate_task_title(title):
    if not isinstance(title, str) or not title.strip():
        print("Error: Task title cannot be empty.")
        return False
    return True


def validate_task_description(description):
    if not isinstance(description, str) or not description.strip():
        print("Error: Task description cannot be empty.")
        return False
    return True


def validate_due_date(due_date):
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except (ValueError, TypeError):
        print("Error: Invalid due date. Please use YYYY-MM-DD format.")
        return False
