# Week 7 - Defects, bug reproduction and regression testing

**Theme: make the defect visible before fixing it.** The shared `main` of MiniTask was never given a defect.
As the homework asks, the defect was planted in a **separate copy** - the sibling repository
`MiniTask-bugdemo/`, on the throw-away branch `demo/buggy-baseline` (its own `main` is untouched).

## The disciplined cycle, with the evidence for each step
| # | Step | What happened | Evidence |
|---|---|---|---|
| 1 | Read the report, clarify expected behaviour | `bug_report.md`; expected: `False` and list unchanged (REQ-05) | `bug_report.md` |
| 2 | Reproduce reliably | `remove_task(['Read'], 'Practice')` returns `True`. **The existing 23-test suite was still green**, because nothing covered a missing title. | `evidence/week07_step1_reproduce.txt` |
| 3 | Write a test that fails *because of the defect* | `test_remove_missing_task_returns_false` (+ empty-list test) on branch `fix/remove-missing-task`; result **2 failed, 24 passed** with `assert True is False` - a real, relevant failure, not a setup problem | `evidence/week07_step2_failing_tests_before_fix.txt` |
| 4 | Smallest fix | one line: `return True` -> `return False` | `evidence/week07_step3_after_fix.txt` (`git diff`) |
| 5 | Run the new test **and** the full suite | **26 passed** | `evidence/week07_step3_after_fix.txt` |
| 6 | Commit fix + regression test together | `c9504f0 Return false when task is missing`, merged as `5fcb471` | `evidence/week07_step4_commit_and_log.txt` |

## Why not test only the new behaviour?
A fix can solve one case and break another. So the suite also checks the *existing-task* case:
`test_remove_existing_task_keeps_other_tasks` removes `"Practice"` from `["Read","Practice","Review"]`, expects
`True`, and expects `["Read","Review"]` to remain. Regression testing = the newly fixed scenario **plus** related
existing behaviour.

## Homework - submit both outcomes
| | Result | File |
|---|---|---|
| **Before the fix** | `2 failed, 24 passed` | `evidence/week07_step2_failing_tests_before_fix.txt` |
| **After the fix** | `26 passed` | `evidence/week07_step3_after_fix.txt` |

## What this repository (MiniTask) got out of it
The real `main` was already correct, so only the regression tests were merged here
(`696a9ef Add regression tests for removing a missing task`). They now guard `remove_task` against the defect
ever returning. The bug-fix commands (`git switch -c fix/remove-missing-task` ... `git commit` ... `git log --oneline`)
are in `evidence/week07_step1b_branch.txt` and `..._step4_commit_and_log.txt`.
