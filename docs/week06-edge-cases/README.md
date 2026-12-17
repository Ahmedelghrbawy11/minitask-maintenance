# Week 6 - Assertions, edge cases, parametrization and fixtures

Branch `test/edge-cases` (commit `68dcaca`) -> **15 test functions = 23 test cases**, all passing
(`evidence/week06_pytest_run.txt`). Every test carries a `# REQ-xx` comment that points to `requirements.md`.

## Lab - tests grouped as the lab asks (>= 3 normal, >= 3 edge, >= 2 exception)

| Group | Test | Requirement verified |
|---|---|---|
| **Normal** | `test_add_task_stores_title` | REQ-01 stored title |
| | `test_count_tasks_returns_number_of_tasks` | REQ-03 count |
| | `test_remove_existing_task_returns_true` | REQ-04 removal |
| | `test_count_tasks_three_tasks` (fixture) | REQ-03 |
| **Edge** | `test_add_task_trims_outer_spaces` | REQ-01 |
| | `test_add_task_normalizes_title` (5 parametrized cases) | REQ-01 |
| | `test_count_tasks_empty_list` / `_one_task` / `_counts_duplicate_titles` | REQ-03 boundaries |
| | `test_remove_task_with_duplicates_removes_only_first_match` | REQ-06 (documented assumption) |
| **Exception** | `test_add_task_rejects_empty_title` (`match="cannot be empty"`) | REQ-02 |
| | `test_add_task_rejects_spaces_only_title` | REQ-02 |
| | `test_add_task_rejects_any_blank_title` (5 parametrized cases) | REQ-02 |
| **Independence** | `test_fixture_list_can_be_modified_safely` / `_is_fresh_for_each_test` | each test gets its own list; run in reverse order in the evidence file |

`pytest.raises(ValueError, match="cannot be empty")` expects the **right exception for the right reason** - not
"any failure". Each rejection test also asserts the list was left unchanged.

## Which important behaviours remain untested? (discussion)
1. **`remove_task` with a missing title / empty list** - not covered at the end of Week 6. This is exactly the gap
   Week 7 exploits: a defect there would have left the suite green.
2. **Non-string titles** (`None`, numbers) - unsupported today (`AttributeError`); needs a product decision first.
3. **Case-sensitivity of `remove_task`** and the **duplicate-title policy** - unspecified, so deliberately *not*
   locked in by tests (see "Open product questions" in `requirements.md`).
4. The `if __name__ == "__main__"` demo is not tested.

## Homework - parametrized test (function chosen: `add_task`)
```python
@pytest.mark.parametrize("title, expected", [
    ("Read", "Read"),
    (" Practice ", "Practice"),
    ("Submit project", "Submit project"),
    ("Read  chapter 1", "Read  chapter 1"),
    ("\tReview\n", "Review"),
])
def test_add_task_normalizes_title(title, expected): ...
```
| Case | Why it was chosen |
|---|---|
| `"Read"` | ordinary input: proves the normal path is unchanged by trimming |
| `" Practice "` | leading **and** trailing spaces: the core trimming rule (REQ-01) |
| `"Submit project"` | longer title with an inner space: inner spaces must survive |
| `"Read  chapter 1"` | **two** inner spaces: trimming must not collapse the middle |
| `"\tReview\n"` | other whitespace characters: `strip()` treats them as outer whitespace too |

Invalid values live in a second parametrized test with `pytest.raises` (`""`, `" "`, `"     "`, `"\t"`,
`"\n  "`): the boundary between "empty", "one space", "many spaces" and "non-space whitespace".

**Fixture:** setup was repeated (`["Read", "Practice", "Review"]`), so `sample_tasks` returns a **new list for each
test**. A shared global list would let one test's `append` leak into another - the two independence tests prove
it does not.
