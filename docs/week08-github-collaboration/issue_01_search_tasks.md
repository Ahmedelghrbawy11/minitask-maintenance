# Issue #1 - Add `search_tasks` to find tasks by keyword

**Labels:** enhancement &nbsp;|&nbsp; **Assignee:** (author) &nbsp;|&nbsp; **Type:** perfective maintenance

## Problem
Once a list holds many tasks there is no way to find one without scanning the whole list. Users have asked for a
quick keyword search.

## Expected behavior
`search_tasks(tasks, "read")` returns every task title that contains the keyword, ignoring upper/lower case,
in the original order. It never changes the list that was passed in.

```python
search_tasks(["Read", "Practice", "Review"], "re")     # -> ["Read", "Review"]
search_tasks(["Read", "Practice", "Review"], " READ ") # -> ["Read"]
search_tasks(["Read", "Practice", "Review"], "   ")    # -> ValueError("Search keyword cannot be empty")
```

## Acceptance criteria
- [ ] Matching is case-insensitive.
- [ ] Leading/trailing spaces around the keyword are ignored.
- [ ] A blank keyword (empty or whitespace only) raises `ValueError`.
- [ ] A keyword with no match returns `[]`.
- [ ] The original list is not modified, and the result is a new list.
- [ ] Automated tests cover all of the above (requirement `REQ-07`).
