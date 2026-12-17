# Week 3 - Daily Git workflow and history

## The everyday loop (used for every commit in this repository)
```
git status
# edit
git diff                      # unstaged changes vs the index
git add minitask.py
git diff --staged             # staged changes vs the last commit
git commit -m "Reject blank task titles"
git log --oneline --decorate
```
`evidence/week03_commit1_workflow.txt` is the real transcript for the first commit below.

## Homework - three meaningful commits (MiniTask `main`)

| Commit | Message | Short explanation |
|---|---|---|
| `029e65c` | Reject blank task titles | Corrective change. `add_task` now raises `ValueError("Task title cannot be empty")` for empty/whitespace-only titles and stores the *trimmed* title. One behaviour, one commit. |
| `23a295b` | Add remove_task to delete a task by title | New function that removes a title and returns `True`, or returns `False` when it is missing. Kept separate from validation so each change can be reviewed or reverted alone. |
| `8bec54e` | Add README with run instructions | Documentation only - no behaviour change. Mixing it with code would make the history harder to review. |

Weak message examples avoided: "Changes", "update", "fix stuff".

## Board exercise (answers for the `029e65c` change)
- **What changed?** `add_task` gained a blank-title check and now appends `title.strip()`.
- **Is it staged?** Not until `git add minitask.py` (before that `git status` shows *Changes not staged for commit*).
- **What will the next commit contain?** Only what is staged - here, exactly the validation change.
- **Which command shows the staged diff?** `git diff --staged`.
- **Risk to watch for:** titles are now stored trimmed, so a caller that expected the original spacing sees a different value.

## Quick check
*Difference between `git diff` and `git diff --staged`?* The first shows **unstaged** changes; the second shows
changes **already staged** for the next commit.

## Undo carefully - demonstrated in `evidence/week03_restore_revert_demo.txt`
| Situation | Command | Demonstrated result |
|---|---|---|
| Discard unstaged edits to one file | `git restore minitask.py` | Working copy returns to the staged/committed version. |
| Unstage but keep the edit | `git restore --staged minitask.py` | File shows ` M` again; the edit remains. |
| Reverse an earlier commit safely | `git revert <commit-id>` | A **new** commit undoes the old one; history is preserved. |

`git reset --hard` is intentionally **not** used anywhere: it can permanently discard local work.
