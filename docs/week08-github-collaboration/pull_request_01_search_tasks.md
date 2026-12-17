# Pull request #1 - Add `search_tasks`

`feature/search-tasks` -> `main`

## Purpose
Users cannot find a task in a long list. This adds `search_tasks(tasks, keyword)` as described in Issue #1.

## Changes
- `minitask.py`: new `search_tasks` function (case-insensitive substring match, keyword trimmed, blank keyword
  raises `ValueError`, returns a new list).
- `test_minitask.py`: 1 test in the first commit, 5 more test functions (8 cases) added after review.
- `requirements.md`: new row `REQ-07` that records the agreed behaviour.

## Tests
- [x] `python -m pytest -v` -> **35 passed** (27 on the first commit)
- [x] New regression tests added: blank keyword, outer spaces, case-insensitivity, no match, input list unchanged

## Risk / notes
- Adds public behaviour only; **no existing function changed**, so existing tests are untouched.
- Review findings (see `code_review.md`) were fixed in the second commit: the first version returned *every* task
  for a blank keyword and failed to match `" read "`.
- Not included on purpose: a shared "clean text" helper (optional suggestion, see review comment 3).

**Reviewers - please focus on:** blank/whitespace keyword handling, and that the caller's list is never mutated.

Closes #1
