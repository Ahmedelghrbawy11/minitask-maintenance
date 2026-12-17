# Week 2 - Git foundations and repository setup

## What was done
- `git init` in the `MiniTask` folder, then `minitask.py` created and committed:
  `55eec5e Create initial MiniTask program`.
- `.gitignore` added so `.venv/`, `__pycache__/` and `.pytest_cache/` are never committed.
- Local identity set with `git config user.name / user.email` (the repository uses a **placeholder** identity -
  change it to your own before submitting: `git config user.name "Your Name"`).

## Practice task (hello.py) and its transcript
`evidence/week02_hello_practice.txt` is the real command transcript of: create repo -> commit `hello.py` ->
change the printed message -> `git diff` -> `git status` -> second commit -> `git log --oneline`.

Discussion answer: the second commit records a *change* from the earlier version, so history shows when the
message changed and lets us inspect the previous code.

## Homework
**Evidence:** `evidence/week02_minitask_status_log.txt` (`git status` and `git log --oneline` for MiniTask).

**Staging vs committing (two sentences):** Staging (`git add`) chooses which changes go into the *next*
snapshot, like putting papers on the tray; committing (`git commit`) permanently records that staged set in
history with a message. `git add` alone saves nothing to history.

## Common errors (quick reference)
| Message / situation | Meaning | Response |
|---|---|---|
| Author identity unknown | `user.name` / `user.email` not configured | Set them, retry |
| Nothing to commit | Nothing is staged | `git status`; edit or stage the intended change |
| Untracked file | Git sees it but does not track it | `git add filename` if it belongs in the repo |
| Wrong file staged | Next commit would include unintended changes | `git restore --staged filename` |
