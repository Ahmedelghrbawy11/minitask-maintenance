# Week 4 - Branches, merging and conflict resolution

## Lab 1 - `feature/task-count` (fast-forward merge)
```
git switch main
git switch -c feature/task-count
# add count_tasks() and print the count in the demo
git add minitask.py
git commit -m "Add count_tasks function"        # 8e73720
git switch main
git merge feature/task-count                     # main had not moved -> fast-forward
git branch -d feature/task-count
```
Transcript: `evidence/week04_lab1_feature_task_count.txt`.

(`count_tasks` is added *here*, on a branch, as the lab asks; the Week 1 starter already contained it, so the
repository's first commit is simply a smaller starting point.)

## Lab 2 - a real conflict, and how it was resolved
Both branches changed the **same line** of the demo (`message = "Added"` was the common ancestor `a1696ab`):

| Branch | Commit | Line |
|---|---|---|
| `main` | `6e42994` | `message = "Task added"` |
| `feature/task-message` | `ea54bf7` | `message = "New task saved"` |

`git merge feature/task-message` stopped with `CONFLICT (content)`; `git status` listed `both modified: minitask.py`
and the file contained `<<<<<<<`, `=======`, `>>>>>>>` markers (not valid Python).

**Decision:** keep `message = "Task added"` - it mirrors the function name `add_task`, so the message and the code
use the same vocabulary; "New task saved" is not wrong, just less consistent with it. (In a real team this is a
product-wording question to settle with the author of the other branch.) Then:

1. Removed **all** markers by hand.
2. `grep -n -E '^(<<<<<<<|=======|>>>>>>>)' minitask.py` -> nothing left.
3. `python -m py_compile minitask.py` and `python minitask.py` -> works (no test-suite exists yet in Week 4).
4. `git add minitask.py`, then `git commit -m "Resolve task message merge conflict"` (`8e24a6c`).

Full transcripts: `evidence/week04_lab2_conflict_part1.txt` (conflict) and `..._part2.txt` (resolution).

## Homework

**Branch diagram (real history of the conflict lab):**
```
main:                  a1696ab ---- 6e42994 ------------- 8e24a6c   (merge commit)
                           \                             /
feature/task-message:       `------- ea54bf7 ------------'
```
Git's own view (`git log --oneline --graph --decorate --all`) is in `evidence/week04_lab2_conflict_part2.txt`.

**Commands used:** `git switch -c feature/task-message`, `git add`, `git commit`, `git switch main`,
`git merge feature/task-message`, `git status`, *(edit file)*, `git add`, `git commit`, `git branch -d`.

**Why test after resolving a conflict?** Deleting the markers only makes the file *syntactically* clean. Git has
merged text, not meaning: the combined code can still be wrong (a line kept from the wrong side, a duplicated or
missing statement, an inconsistent message) while looking fine. Running the tests - here the compile check and the
demo, from Week 5 on `python -m pytest -v` - is the only evidence that the *intended behaviour* survived, and it
must happen **before** the merge is committed and shared.

## Command reference
```
git branch                     # list local branches
git switch main                # switch branches
git switch -c feature/name     # create and switch
git merge feature/name         # merge into the current branch
git branch -d feature/name     # delete a merged local branch
```
