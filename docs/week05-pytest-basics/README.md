# Week 5 - PyTest fundamentals

## Setup
```
python -m venv .venv
# Windows CMD:         .venv\Scripts\activate
# Windows PowerShell:  .venv\Scripts\Activate.ps1
# macOS / Linux:       source .venv/bin/activate
python -m pip install -r requirements-dev.txt     # installs pytest
python -m pytest --version
```
`.venv/` is listed in `.gitignore`, so it is never committed.

## The tests (branch `test/pytest-basics`, commit `60fa94f`)
Every test follows **Arrange -> Act -> Assert**, e.g. `test_count_tasks_returns_number_of_tasks`: the list is the
arranged input, `count_tasks(tasks)` is the action, `assert ... == 2` is the check.

## Homework - empty list, one task, three tasks
```python
def test_count_tasks_empty_list():  assert count_tasks([]) == 0
def test_count_tasks_one_task():    assert count_tasks(["Read"]) == 1
def test_count_tasks_three_tasks(): assert count_tasks(["Read", "Practice", "Review"]) == 3
```
**Output** (`evidence/week05_pytest_runs.txt`): `python -m pytest -v` -> **6 passed** (3 lecture tests + these 3).
The same file shows `python -m pytest`, `python -m pytest test_minitask.py` and `python -m pytest -x`.

## Interpreting outcomes - demonstrated, not just described
`evidence/week05_outcomes_pass_fail_error.txt` runs a throw-away file with one test of each kind:

| Symbol | Meaning | In the demo |
|---|---|---|
| `.` / `PASSED` | assertion held | `test_passes` |
| `F` / `FAILED` | an assertion failed; the report shows the line and `assert (1 + 1) == 3` | `test_fails_on_assertion` |
| `E` / `ERROR` | something broke in **setup** (fixture) before the test body ran | `test_error_in_setup` |

It also shows two beginner traps: a function named `check_...` is **never collected** (pytest reported
`collected 4 items` and ignored `checkme.py`), and a test with no `assert` passes while verifying nothing.

## Reminders from the lecture
- Prefer the file name `test_minitask.py` and function names `test_...`.
- Compare with `==` (`assert actual = expected` is a syntax error).
- Passing tests are evidence for the behaviours that were checked - not proof that there are no defects.
