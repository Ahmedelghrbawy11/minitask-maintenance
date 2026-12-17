# Code review of PR #1 (`feature/search-tasks`)

Reviewed commit: `75f33a3` (first version). Reviewer role: simulated partner.

## Three review comments (homework)

**1. Correctness - BLOCKING** (`search_tasks`, the list comprehension)
> Could we handle the keyword the same way titles are handled? Issue #1 says outer spaces are ignored and a blank
> keyword raises `ValueError`. Right now `search_tasks(tasks, "")` returns **every** task (`"" in title` is always
> true) and `search_tasks(tasks, " read ")` returns `[]`. Both break acceptance criteria 2 and 3.

*Resolution:* fixed in `f8e9a91` (`keyword.strip().lower()`, `ValueError("Search keyword cannot be empty")`).

**2. Testing - BLOCKING** (`test_minitask.py`)
> The only test checks one happy path. Could we add tests for: case-insensitivity, a keyword with outer spaces, a
> blank keyword (`""`, spaces, tab), no match -> `[]`, and that the input list is not modified? The issue lists
> each of these as an acceptance criterion, and the blank-keyword bug above would have been caught by a test.

*Resolution:* tests written **first** - they failed on the old code (**5 failed, 30 passed**,
`evidence/week08_review_followup_before_fix.txt`) - then the fix made all **35** pass.

**3. Maintainability - OPTIONAL / non-blocking** (`search_tasks` and `add_task`)
> Nit / suggestion: both functions now do `strip()` plus a "blank -> ValueError" check. If a third function needs
> it, consider a small private helper so the rule lives in one place. Not required for this PR.

*Resolution:* not applied (kept the PR focused); a candidate **preventive** maintenance task.

## Review checklist applied to this PR
| Check | First commit `75f33a3` | After follow-up `f8e9a91` |
|---|---|---|
| Meets the issue's acceptance criteria? | No - criteria 2 and 3 failed | Yes |
| Clear names, focused function? | Yes | Yes (docstring added) |
| Error and edge cases considered? | No (blank, spaces) | Yes |
| Tests verify behaviour, not implementation? | Thin | Yes - assertions on results/exceptions only |
| Author ran the full suite? | Yes (27 passed) | Yes (35 passed) |
| Unrelated edits excluded? | Yes | Yes |
| Compatibility / security concern? | None - new function only | None |

## Review language reminder
Specific and respectful ("Could we add a test for a spaces-only keyword? The issue requires that case to be
rejected") rather than "This is wrong"; and each comment is labelled **blocking** or **optional**.
