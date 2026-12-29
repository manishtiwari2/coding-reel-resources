# Your first pull request in 5 steps

Replace `OWNER`, `REPO`, `YOU` and `123` with your project, your GitHub username and your issue number.

## 1. Get the issue assigned
Pick a free issue, comment that you want it, and wait until a maintainer assigns you.

## 2. Fork and clone
Press **Fork** on the project page, then:

```bash
git clone https://github.com/YOU/REPO.git
cd REPO
git remote add upstream https://github.com/OWNER/REPO.git
```

## 3. Make a branch
Do not work on `main`.

```bash
git switch -c fix/123-short-name
```

## 4. Commit and push
Change the code and run the project's tests. Then:

```bash
git status
git add path/to/changed-file
git commit -m "fix: say what you changed"
git push -u origin fix/123-short-name
```

## 5. Open the pull request
Open your fork on GitHub and press **Compare & pull request**. Send it to `OWNER/REPO`.
In the description, write what you changed, how you tested it, and:

```
Closes #123
```

## For Winter of Code Social (WOCS)
- Coding period: 1 November 2026 to 31 January 2027.
- Only merged pull requests score.
- Before the merge, the PR needs the label `wocs` and one of `level 1`, `level 2` or `level 3`. Maintainers usually add them.

Sources: [WOCS guidelines](https://woc.codesocial.tech/guidelines), [WOCS timeline](https://woc.codesocial.tech/timeline), [GitHub: creating a pull request from a fork](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request-from-a-fork).
