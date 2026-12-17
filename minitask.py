"""MiniTask - a small command-line task manager.

Used throughout the Software Maintenance and Evolution course.
"""


def add_task(tasks, title):
    tasks.append(title)
    return tasks


if __name__ == "__main__":
    tasks = []
    add_task(tasks, "Read chapter 1")
    print(tasks)
