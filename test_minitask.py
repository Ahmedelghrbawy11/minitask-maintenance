"""PyTest tests for MiniTask (Weeks 5-6).

Each test names the requirement it verifies (see requirements.md).
Tests are independent: every test builds its own state, so they can run in any order.
"""
import pytest

from minitask import add_task, count_tasks, remove_task, search_tasks


@pytest.fixture
def sample_tasks():
    """A NEW list for every test, so one test can never affect another."""
    return ["Read", "Practice", "Review"]


# =====================================================================
# NORMAL CASES (typical, expected use)
# =====================================================================
def test_add_task_stores_title():  # REQ-01
    tasks = []
    add_task(tasks, "Read chapter 1")
    assert tasks == ["Read chapter 1"]


def test_count_tasks_returns_number_of_tasks():  # REQ-03
    tasks = ["Read", "Practice"]
    assert count_tasks(tasks) == 2


def test_remove_existing_task_returns_true():  # REQ-04
    tasks = ["Read", "Practice"]
    result = remove_task(tasks, "Read")
    assert result is True
    assert tasks == ["Practice"]


def test_count_tasks_three_tasks(sample_tasks):  # REQ-03 (uses the fixture)
    assert count_tasks(sample_tasks) == 3


# =====================================================================
# EDGE CASES (boundaries: empty, one item, duplicates, extra spaces)
# =====================================================================
def test_add_task_trims_outer_spaces():  # REQ-01
    tasks = []
    add_task(tasks, "  Read  ")
    assert tasks == ["Read"]


@pytest.mark.parametrize(
    "title, expected",
    [
        ("Read", "Read"),                            # ordinary input
        (" Practice ", "Practice"),                  # leading + trailing space
        ("Submit project", "Submit project"),        # longer title, inner space kept
        ("Read  chapter 1", "Read  chapter 1"),      # inner spaces are NOT collapsed
        ("\tReview\n", "Review"),                    # other whitespace is trimmed too
    ],
)
def test_add_task_normalizes_title(title, expected):  # REQ-01
    tasks = []
    add_task(tasks, title)
    assert tasks == [expected]


def test_count_tasks_empty_list():  # REQ-03 (lower boundary)
    assert count_tasks([]) == 0


def test_count_tasks_one_task():  # REQ-03 (smallest non-empty list)
    assert count_tasks(["Read"]) == 1


def test_count_tasks_counts_duplicate_titles():  # REQ-03
    assert count_tasks(["Read", "Read"]) == 2


def test_remove_task_with_duplicates_removes_only_first_match():  # REQ-06
    tasks = ["Read", "Practice", "Read"]
    assert remove_task(tasks, "Read") is True
    assert tasks == ["Practice", "Read"]


# =====================================================================
# EXCEPTION CASES (the RIGHT exception, for the RIGHT reason)
# =====================================================================
def test_add_task_rejects_empty_title():  # REQ-02
    tasks = []
    with pytest.raises(ValueError, match="cannot be empty"):
        add_task(tasks, "")
    assert tasks == []


def test_add_task_rejects_spaces_only_title():  # REQ-02
    tasks = []
    with pytest.raises(ValueError):
        add_task(tasks, "   ")
    assert tasks == []


@pytest.mark.parametrize("title", ["", " ", "     ", "\t", "\n  "])
def test_add_task_rejects_any_blank_title(title):  # REQ-02
    tasks = ["Existing"]
    with pytest.raises(ValueError, match="cannot be empty"):
        add_task(tasks, title)
    assert tasks == ["Existing"]          # a rejected title must not change the list


# =====================================================================
# TEST INDEPENDENCE (fixtures give every test its own list)
# =====================================================================
def test_fixture_list_can_be_modified_safely(sample_tasks):
    sample_tasks.append("Extra")
    assert count_tasks(sample_tasks) == 4


def test_fixture_list_is_fresh_for_each_test(sample_tasks):
    # Passes whether it runs before or after the test above: the list is rebuilt each time.
    assert count_tasks(sample_tasks) == 3


# =====================================================================
# WEEK 7 - REGRESSION TESTS: remove_task with a title that is not there
# =====================================================================
def test_remove_missing_task_returns_false():  # REQ-05  (the bug-report test)
    tasks = ["Read"]
    result = remove_task(tasks, "Practice")
    assert result is False
    assert tasks == ["Read"]


def test_remove_from_empty_list_returns_false():  # REQ-05
    tasks = []
    assert remove_task(tasks, "Read") is False
    assert tasks == []


def test_remove_existing_task_keeps_other_tasks(sample_tasks):  # REQ-04
    # Related existing behaviour: a fix for "missing" must not break "existing".
    assert remove_task(sample_tasks, "Practice") is True
    assert sample_tasks == ["Read", "Review"]


# =====================================================================
# WEEK 8 - search_tasks (Issue #1)
# =====================================================================
def test_search_tasks_finds_matching_titles(sample_tasks):  # REQ-07
    assert search_tasks(sample_tasks, "re") == ["Read", "Review"]


def test_search_tasks_is_case_insensitive():  # REQ-07
    tasks = ["Read chapter 1", "READ notes", "Practice"]
    assert search_tasks(tasks, "rEaD") == ["Read chapter 1", "READ notes"]


def test_search_tasks_ignores_outer_spaces_in_keyword(sample_tasks):  # REQ-07
    assert search_tasks(sample_tasks, "  read ") == ["Read"]


@pytest.mark.parametrize("keyword", ["", " ", "   ", "\t"])
def test_search_tasks_rejects_blank_keyword(sample_tasks, keyword):  # REQ-07
    with pytest.raises(ValueError, match="cannot be empty"):
        search_tasks(sample_tasks, keyword)


def test_search_tasks_returns_empty_list_when_nothing_matches(sample_tasks):  # REQ-07
    assert search_tasks(sample_tasks, "zzz") == []


def test_search_tasks_does_not_modify_the_original_list(sample_tasks):  # REQ-07
    result = search_tasks(sample_tasks, "re")
    result.append("Extra")                                   # change the result ...
    assert sample_tasks == ["Read", "Practice", "Review"]    # ... the input must stay intact
