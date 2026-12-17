"""MiniTask - a small command-line task manager.

Used throughout the Software Maintenance and Evolution course.
"""


def add_task(tasks, title):
    if not title.strip():
        raise ValueError("Task title cannot be empty")
    tasks.append(title.strip())
    return tasks


def count_tasks(tasks):
    return len(tasks)


def remove_task(tasks, title):
    if title not in tasks:
        return False
    tasks.remove(title)
    return True


def search_tasks(tasks, keyword):
    """Return the titles that contain keyword (case-insensitive)."""
    return [title for title in tasks if keyword.lower() in title.lower()]


if __name__ == "__main__":
    tasks = []
    add_task(tasks, "Read chapter 1")
    message = "Task added"
    print(message)
    print(tasks)
    print("Task count:", count_tasks(tasks))
