
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)

tasks = []


def add_task(title, description, due_date):
    if not validate_task_title(title):
        return

    if not validate_task_description(description):
        return

    if not validate_due_date(due_date):
        return

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date,
        "completed": False
    }

    tasks.append(task)
    print("Task added successfully!")


def mark_task_as_complete(index, tasks=tasks):
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        print("Task marked as complete!")
    else:
        print("Error: Invalid task number.")


def view_pending_tasks(tasks=tasks):
    pending_tasks = [
        task for task in tasks if not task["completed"]
    ]

    if not pending_tasks:
        print("No pending tasks.")
        return

    print("\nPending Tasks:")

    for index, task in enumerate(tasks):
        if not task["completed"]:
            print(f"\nTask {index + 1}")
            print(f"Title: {task['title']}")
            print(f"Description: {task['description']}")
            print(f"Due Date: {task['due_date']}")


def calculate_progress(tasks=tasks):
    if not tasks:
        return 0

    completed_tasks = sum(
        1 for task in tasks if task["completed"]
    )

    return (completed_tasks / len(tasks)) * 100
