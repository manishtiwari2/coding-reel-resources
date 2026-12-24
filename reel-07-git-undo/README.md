# Git undo cheat sheet

| What went wrong | Command | What happens |
|---|---|---|
| Typo in the last commit message | `git commit --amend -m "new message"` | Replaces the last commit. |
| Committed too early | `git reset --soft HEAD~1` | Removes the last commit. Your changes stay staged. |
| Lost a commit with `reset --hard` | `git reflog`, then `git reset --hard HEAD@{1}` | Goes back to where you were before. |

## Read before you use them
- `git reset --hard` deletes changes you have **not** committed. Reflog cannot bring them back.
- Check the number in `git reflog` first. `HEAD@{1}` is only right if nothing happened after the mistake.
- `--amend` and `reset` rewrite history. If you already pushed the commit, use `git revert <commit>` instead.
- Reflog is local and old entries expire after some weeks.

## Practise safely
Try them in an empty folder first: `git init`, make two commits, then run the commands.

## Sources
- [git commit](https://git-scm.com/docs/git-commit)
- [git reset](https://git-scm.com/docs/git-reset)
- [git reflog](https://git-scm.com/docs/git-reflog)
