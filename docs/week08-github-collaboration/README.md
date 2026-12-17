# Week 8 - GitHub Issues, Pull Requests and code review

## Honest scope note
No GitHub account or network access was used to build this repository. So that the *commands and workflow* are
still real, a local **bare repository** played the role of GitHub (`git remote add origin <path>`,
`git push -u origin main`, a feature-branch push, a branch deletion on the remote). The **issue**, the **pull
request** and the **review** are written as the course's templates (the lab allows simulating them locally); the
"Merge pull request #1" commit is a real `git merge --no-ff` that stands in for GitHub's merge button.
The reviewer role was played by the author to show the format - in the real lab, review a **partner's** PR.

## 1. Repository setup (do this with the real URL on GitHub)
```
# 1. On github.com create an empty repository named  minitask-maintenance
#    (no README/licence, so the histories do not conflict with your local one)
# 2. Connect the local repository - copy the URL from GitHub:
git remote add origin https://github.com/USERNAME/minitask-maintenance.git
git branch -M main
git push -u origin main        # first push, sets upstream tracking
git push                       # later pushes
```
Replace `USERNAME` with your account. **Never** paste access tokens, passwords or private keys into code or an issue.
Transcript of the same commands against the stand-in remote: `evidence/week08_remote_and_push.txt`.

> This repository currently has **no** `origin` configured (the stand-in remote only existed on the build machine),
> so add your own with the commands above.

## 2. Collaboration files (committed in `14e435f`)
- `.github/ISSUE_TEMPLATE/bug_report.md` - the Week 7 bug-report template
- `.github/ISSUE_TEMPLATE/improvement.md` - problem / expected behaviour / acceptance criteria
- `.github/pull_request_template.md` - Purpose / Changes / Tests / Risk / `Closes #`
- `.github/workflows/tests.yml` - runs `python -m pytest -v` on every push and pull request
  (the YAML parses; the workflow itself can only run on GitHub and was **not** executed here)

## 3. Lab / homework deliverables
| Deliverable | File |
|---|---|
| One issue | [`issue_01_search_tasks.md`](issue_01_search_tasks.md) |
| One PR description (template filled in) | [`pull_request_01_search_tasks.md`](pull_request_01_search_tasks.md) |
| Three review comments (correctness, testing, optional maintainability) + checklist | [`code_review.md`](code_review.md) |

## 4. How the PR actually went (real history)
```
Issue #1 -> branch feature/search-tasks
  75f33a3  Add search_tasks to find tasks by keyword                 (27 tests pass, but coverage is thin)
  review   -> 2 blocking findings + 1 optional suggestion
  f8e9a91  Address review: trim and validate search keyword, add tests (35 tests pass)
  3e6696d  Merge pull request #1 from feature/search-tasks  ("Closes #1")
```
- `evidence/week08_pr_flow_part1.txt` - branch, commit, push
- `evidence/week08_review_followup_before_fix.txt` - review findings turned into tests first: **5 failed, 30 passed**
- `evidence/week08_review_followup_after_fix.txt` - after the fix: **35 passed** (+ the code diff)
- `evidence/week08_pr_flow_part2.txt` - follow-up commit, merge, push, remote branch deletion, final graph
