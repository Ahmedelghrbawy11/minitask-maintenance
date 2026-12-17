**Title:** Removing a missing task reports success

**Environment:**
- Python version: 3.13.18 (pytest 9.1.1)
- Commit / version: `75e336e` (branch `demo/buggy-baseline` of the `MiniTask-bugdemo` copy)
- Operating system: Linux

**Steps to reproduce:**
1. Create a task list containing "Read".
2. Try to remove "Practice".

**Expected result:**
The function returns `False` and the list remains unchanged.

**Actual result:**
The function returns `True` even though no task was removed.

**Evidence:**
- Failing test: `test_remove_missing_task_returns_false` -> `assert True is False`
  (`evidence/week07_step2_failing_tests_before_fix.txt`)
- Input/observation: `remove_task(['Read'], 'Practice')` -> returned `True`, list `['Read']`
  (`evidence/week07_step1_reproduce.txt`)

**Severity / impact:**
A caller may tell the user a task was removed when it was not.
