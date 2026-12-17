# Week 1 - Software maintenance and evolution

**Maintenance** is work done after the first delivery; **evolution** is the wider process by which software
changes to stay useful. MiniTask is the running example for the whole course.

## The four categories (applied to MiniTask)

| Type | Meaning | MiniTask example in *this* repository |
|---|---|---|
| Corrective | Fix an existing fault | Blank titles were accepted -> `029e65c Reject blank task titles` (Week 3). `remove_task` reported success for a missing task -> fix in Week 7. |
| Adaptive | Adjust to a changed environment | Make sure the tests run on a newer Python / PyTest version (CI workflow in `.github/workflows/tests.yml`). |
| Perfective | Improve behaviour or add capability | `search_tasks` (Week 8, Issue #1). |
| Preventive | Reduce future maintenance risk | The PyTest suite itself, and extracting duplicated validation into one helper (see homework). |

## Walk-through of a maintenance request

> "When I add a task containing only spaces, the application accepts it."  -> **corrective** maintenance.

Safe process, and where it happened in this repository:

1. Clarify the expected behaviour -> `requirements.md` REQ-02 (a blank title is rejected).
2. Reproduce the issue.
3. Write a test that demonstrates the failure -> `test_add_task_rejects_spaces_only_title`.
4. Make a small fix -> `029e65c` (`if not title.strip(): raise ValueError(...)`).
5. Run all tests -> `python -m pytest -v`.
6. Record the change -> one focused commit.

(Weeks 5-6 added the automated tests *after* the Week 3 fix; Week 7 shows the stricter "test first" order.)

## In-class activity - classify each request

| Request | Category | Reason |
|---|---|---|
| The app crashes when a user enters an empty title. | Corrective | An existing defect is fixed. |
| The app must work with a newer Python version. | Adaptive | The environment changed. |
| Users request filtering by completed tasks. | Perfective | A capability is added/improved. |
| Duplicated validation is moved into one function and tests are added. | Preventive | Future changes become safer. |

## Quick check - model answers

1. *Is adding a new search feature corrective maintenance?* Usually no - it is **perfective** because it extends capability.
2. *Why run tests after a change?* To check the new behaviour **and** important existing behaviour (regressions).
3. *Does version control replace testing?* No. Version control records and manages changes; tests check behaviour.

## Homework - one example per category (MiniTask)

| Category | Change requested | Risk of making it | How to verify |
|---|---|---|---|
| Corrective | `remove_task` must return `False` when the title is not in the list. | Some caller may have relied on the old `True` and now takes a different branch; the fix must not break removal of existing titles. | Regression tests `test_remove_missing_task_returns_false` and `test_remove_existing_task_keeps_other_tasks`, plus the full suite. |
| Adaptive | Support a newer Python / PyTest release. | Deprecated or removed language/library behaviour; different default settings in the new environment. | Run `python -m pytest -v` on the new version (locally and in the CI workflow) and compare with the old results. |
| Perfective | Add `search_tasks(tasks, keyword)`. | New public function = new behaviour to maintain; wrong handling of blank/odd keywords; accidentally modifying the caller's list. | Acceptance-criteria tests (REQ-07) and a reviewed pull request. |
| Preventive | Move the repeated "strip + reject blank" logic into one helper. | Error messages or trimming could change by accident. | The existing REQ-01/REQ-02 tests must pass **unchanged** after the refactor. |
