# Git: workflow and troubleshooting

## Mental model

Git tracks **snapshots** of a directory over time as **commits** on **branches**. Remotes (like GitHub) are **other copies** you sync with `fetch`, `pull`, `push`.

Core areas:

- **Working tree**: your files on disk.
- **Index / staging**: what will go into the *next* commit (`git add`).
- **Local repo**: commits and branches in `.git`.
- **Remote**: `origin` is a conventional name for the primary remote URL.

---

## Identity and first-time config

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

On Windows, line endings matter when collaborating across OSes:

```bash
git config --global core.autocrlf true   # Windows typical checkout CRLF, commit LF
```

Inspect:

```bash
git config --list --show-origin
```

---

## Daily commands (cheat sheet level)

| Task | Command |
|------|---------|
| Status | `git status` |
| Stage all changes | `git add -A` or `git add .` (nuances exist for deletes/new) |
| Commit | `git commit -m "message"` |
| See history | `git log --oneline --graph --decorate -20` |
| Branch | `git branch`, `git switch -c feature/foo` |
| Switch branch | `git switch main` |
| Update from remote | `git fetch` then `git merge` or `git pull` |
| Push | `git push -u origin branch-name` |
| Stash work in progress | `git stash push -m "wip"`, `git stash pop` |

**Write good commit messages:** imperative mood (“Add login validation”), explain *why* when non-obvious.

---

## Understanding `fetch` vs `pull`

- **`git fetch origin`**: downloads remote updates **without** merging into your branch. Safe and predictable.
- **`git pull`**: usually `fetch` + `merge` (or `rebase` depending on config). Faster, but you should know your merge/rebase defaults.

Recommended habit: `git fetch` → inspect (`git log origin/main`) → `git merge` or `git rebase` deliberately.

---

## Merge vs rebase (short)

- **Merge:** preserves a branching history; creates a merge commit when needed.
- **Rebase:** replays your commits on top of another branch for a linear story; **rewrites history** for commits that were only local—avoid rebasing commits already pushed unless you coordinate.

---

## Troubleshooting playbook

### “Not a git repository”

You are not inside a repo or `.git` is missing. `cd` to the project root or `git init`.

### Detached HEAD

You checked out a specific commit, not a branch tip. Fix: create/switch to a branch:

```bash
git switch -c recover-from-detached
```

### Merge conflicts

During merge or rebase:

1. `git status` shows *unmerged* paths.
2. Open files, find conflict markers:

```text
<<<<<<< HEAD
your side
=======
their side
>>>>>>> branch-name
```

3. Edit to final desired content, remove markers.
4. `git add` resolved files, then `git merge --continue` or `git rebase --continue`.

### Undo last commit (keep changes)

```bash
git reset --soft HEAD~1
```

### Discard local changes to a file (destructive)

```bash
git restore path/to/file    # modern
# or: git checkout -- path   # older style
```

### Remote auth failures

- **SSH:** test `ssh -T git@github.com`; ensure key added to `ssh-agent` and GitHub.
- **HTTPS:** credential manager or personal access token scopes.

### Accidentally committed secrets

1. **Rotate/revoke the secret immediately** (API keys, tokens).
2. Remove from history is hard; assume clones may still have it. Use `git filter-repo` or BFG with guidance from your org; for GitHub, also check **secret scanning**.

### “Why is my branch behind?”

```bash
git fetch origin
git status
```

Compare with:

```bash
git log --oneline HEAD..origin/main   # commits on remote you don't have
```

---

## Safety checks before `git push --force`

- `--force` overwrites remote branch history.
- Use `--force-with-lease` when you must force-push: it refuses if someone else pushed first.

---

## `.gitignore` rules of thumb

Ignore:

- build outputs (`dist/`, `bin/`, `node_modules/` often ignored but sometimes not in apps packaging),
- secrets (`.env`),
- OS/editor junk.

Use root `.gitignore` plus optional `.git/info/exclude` for local-only patterns.

---

## Helpful diagnostics

```bash
git remote -v
git branch -vv
git reflog                     # local HEAD movements—recovery tool
git show HEAD
git diff
git diff --staged
```

When something “mysterious” happens, **reflog** plus a calm `fetch` usually explains it.
