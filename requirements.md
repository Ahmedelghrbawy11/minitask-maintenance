# MiniTask requirements

Tests refer to these IDs (`# REQ-xx` comments), so every test can be traced back to a requirement.

| ID     | Function      | Requirement | Introduced |
|--------|---------------|-------------|------------|
| REQ-01 | `add_task`    | The stored title has leading/trailing whitespace trimmed; inner spaces are kept. | Week 3 |
| REQ-02 | `add_task`    | A blank title (empty, or only whitespace) raises `ValueError("Task title cannot be empty")` and the list is not changed. | Week 3 |
| REQ-03 | `count_tasks` | Returns the number of items in the list: `0` for an empty list, and duplicate titles each count. | Week 4 |
| REQ-04 | `remove_task` | An existing title is removed and the function returns `True`. | Week 3 |
| REQ-05 | `remove_task` | A title that is not in the list (including an empty list) returns `False` and leaves the list unchanged. | Week 7 |
| REQ-06 | `remove_task` | If a title appears more than once, only the first occurrence is removed. | Week 6 (assumption) |
| REQ-07 | `search_tasks` | Returns the titles that contain the keyword, case-insensitively and in the original order. The keyword is trimmed; a blank keyword raises `ValueError("Search keyword cannot be empty")`; no match returns `[]`; the input list is never modified. | Week 8 (Issue #1) |

## Open product questions (do not test until confirmed)

These behaviours are **not specified**, so the test-suite deliberately does not lock them in:

- Are duplicate titles allowed? (Today `add_task` accepts them; REQ-06 only documents what `remove_task` does if they exist.)
- Is title matching case-sensitive? (Today `remove_task(["Read"], "read")` returns `False`.)
- What should happen for non-string titles such as `None` or `5`? (Today `add_task` fails with `AttributeError`; the supported input type is "text".)
