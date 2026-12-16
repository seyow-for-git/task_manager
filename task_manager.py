
tasks = []


def add_task(title):
    """Add a new task to the task list."""

    if not title.strip():
        raise ValueError("Task title cannot be empty.")

    task = {
        "id": len(tasks) + 1,
        "title": title.strip(),
        "completed": False
    }

    tasks.append(task)

    return task

    
def get_tasks():
    """Return all tasks."""
    return tasks

def complete_task(task_id):
    """Mark a task as completed."""

    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            return task

    raise ValueError(f"Task with ID {task_id} not found.")


def delete_task(task_id):
    """Delete a task using its ID."""

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return task

    raise ValueError(f"Task with ID {task_id} not found.")
