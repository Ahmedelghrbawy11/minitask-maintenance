"""PyTest tests for MiniTask (Week 5).

Every test follows Arrange -> Act -> Assert.
"""
from minitask import add_task, count_tasks, remove_task


def test_add_task_stores_title():
    tasks = []                                   # Arrange
    add_task(tasks, "Read chapter 1")            # Act
    assert tasks == ["Read chapter 1"]           # Assert


def test_count_tasks_returns_number_of_tasks():
    tasks = ["Read", "Practice"]
    assert count_tasks(tasks) == 2


def test_remove_existing_task_returns_true():
    tasks = ["Read", "Practice"]
    result = remove_task(tasks, "Read")
    assert result is True
    assert tasks == ["Practice"]


# --- Week 5 homework: empty list, one task, three tasks ---
def test_count_tasks_empty_list():
    assert count_tasks([]) == 0


def test_count_tasks_one_task():
    assert count_tasks(["Read"]) == 1


def test_count_tasks_three_tasks():
    assert count_tasks(["Read", "Practice", "Review"]) == 3
