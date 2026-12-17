# MiniTask

A small task manager used as the running example in the course **Software Maintenance and Evolution**
(Weeks 1-8: maintenance, Git, branches, PyTest, edge cases, bug reproduction, GitHub collaboration).
The repository is built the way the sessions teach it: small focused commits, feature branches, a real merge
conflict, tests, a regression test, and a reviewed pull request.

## Run it
```
python minitask.py
```
```
Task added
['Read chapter 1']
Task count: 1
```

## Run the tests
```
python -m venv .venv
.venv\Scripts\activate            # Windows CMD   (PowerShell: .venv\Scripts\Activate.ps1)
source .venv/bin/activate         # macOS / Linux
python -m pip install -r requirements-dev.txt
python -m pytest -v               # 35 passed
```

## The code (`minitask.py`)
| Function | Behaviour | Requirement |
|---|---|---|
| `add_task(tasks, title)` | stores the trimmed title; a blank title raises `ValueError("Task title cannot be empty")` | REQ-01, REQ-02 |
| `count_tasks(tasks)` | number of tasks | REQ-03 |
| `remove_task(tasks, title)` | removes the first match and returns `True`; a missing title returns `False` | REQ-04, 05, 06 |
| `search_tasks(tasks, keyword)` | case-insensitive keyword search; blank keyword raises `ValueError` | REQ-07 |

All requirements, and the open product questions that are deliberately *not* tested, are in
[`requirements.md`](requirements.md).

## Where each session lives
| Week | Topic | Where to look |
|---|---|---|
| 1 | Maintenance categories | [`docs/week01-maintenance`](docs/week01-maintenance/README.md) - classification, quick check, homework |
| 2 | Git foundations | [`docs/week02-git-foundations`](docs/week02-git-foundations/README.md) - first commits, `hello.py` transcript |
| 3 | Daily Git workflow | [`docs/week03-daily-workflow`](docs/week03-daily-workflow/README.md) - `029e65c`, `23a295b`, `8bec54e`; restore/revert demo |
| 4 | Branches, merge, conflicts | [`docs/week04-branches-merging`](docs/week04-branches-merging/README.md) - fast-forward merge + a real resolved conflict (`8e24a6c`) |
| 5 | PyTest basics | `test_minitask.py`, [`docs/week05-pytest-basics`](docs/week05-pytest-basics/README.md) - pass/fail/error demo |
| 6 | Edge cases, parametrize, fixtures | `test_minitask.py`, [`docs/week06-edge-cases`](docs/week06-edge-cases/README.md) - 23 cases, untested-behaviour discussion |
| 7 | Bug reproduction & regression | [`docs/week07-bug-regression`](docs/week07-bug-regression/README.md) + the sibling repo `../MiniTask-bugdemo` |
| 8 | GitHub issues, PRs, review | `.github/`, [`docs/week08-github-collaboration`](docs/week08-github-collaboration/README.md) |

Explore the history: `git log --oneline --graph --decorate`.

## Things to know before you submit this
- **Git identity is a placeholder** (`MiniTask Student <student@example.com>`). Set your own:
  `git config user.name "Your Name"` and `git config user.email "you@example.com"` (this does not rewrite
  existing commits).
- **GitHub was simulated** (no account/network was used): there is no `origin`; add yours using the commands in
  `docs/week08-github-collaboration/README.md`. The issue, PR and review are templates-in-files, and the reviewer
  was simulated - review a real partner's PR for the lab.
- **Week 7's defect lives in a copy** (`../MiniTask-bugdemo`, branch `demo/buggy-baseline`), exactly as the homework
  says; this repository's `main` never contained it.
- `count_tasks` is introduced on a branch in Week 4 (the lab asks for that), so the very first commit is a smaller
  starting point than the Week 1 starter.
- The CI workflow (`.github/workflows/tests.yml`) has not been run on GitHub.

## Author
Ahmedelghrbawy11 (ahmedelghrbawy11120051@gmail.com), Software Maintenance and Evolution course project.
