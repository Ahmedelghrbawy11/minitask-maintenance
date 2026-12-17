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


if __name__ == "__main__":
    tasks = []
    add_task(tasks, "Read chapter 1")
    message = "New task saved"
    print(message)
    print(tasks)
    print("Task count:", count_tasks(tasks))
