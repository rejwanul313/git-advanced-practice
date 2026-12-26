# Git Reset

## 1. Introduction

`git reset` is a Git command used to move the current branch pointer (HEAD) to another commit.

It can also change the staging area and working directory depending on the selected mode.

## 2. Why Use Git Reset?

Git Reset is useful when:

- You want to undo the latest commit.
- You want to unstage files.
- You want to move the branch to an earlier commit.
- You want to modify local commit history.

## 3. How Git Reset Works

Git has three important areas:

1. Working Directory — Where you modify files.
2. Staging Area (Index) — Where you prepare changes for commit.
3. Repository — Where Git stores commits.

Git Reset can affect these areas differently.

## 4. Git Reset Modes

### 4.1 Soft Reset

Command:

```bash
git reset --soft HEAD~1
```

What happens?

- HEAD moves back one commit.
- Changes remain in the staging area.
- Working directory remains unchanged.

Use case: Undo a commit but keep all changes staged.

### 4.2 Mixed Reset

Command:

```bash
git reset --mixed HEAD~1
```

What happens?

- HEAD moves back one commit.
- Staging area is reset.
- Changes remain in the working directory.

Use case: Undo a commit and keep changes as unstaged modifications.

Note: `--mixed` is the default mode of `git reset`.

### 4.3 Hard Reset

Command:

```bash
git reset --hard HEAD~1
```

What happens?

- HEAD moves back one commit.
- Staging area is reset.
- Working directory is updated to match the target commit.

Warning: Uncommitted changes can be permanently lost. Use carefully.
Important:

- `git reset --hard` affects tracked files.
- Untracked files are generally not removed by this command.
- Always check `git status` before using it.
## 5. Important Commands

| Command | Purpose |
|---|---|
| `git reset --soft HEAD~1` | Undo commit, keep changes staged |
| `git reset --mixed HEAD~1` | Undo commit, keep changes unstaged |
| `git reset --hard HEAD~1` | Undo commit and discard affected changes |
| `git reset HEAD <file>` | Unstage a specific file |
| `git reset HEAD~2` | Move HEAD back two commits |
| `git status` | Check repository status |
| `git log --oneline` | View commit history |

## 6. Understanding HEAD~1 and HEAD~2

- `HEAD` refers to the current commit.
- `HEAD~1` refers to the first parent of the current commit.
- `HEAD~2` refers to the second ancestor along the first-parent chain.

Example:

```bash
git reset --soft HEAD~2
```

This moves the current branch pointer back two commits.

## 7. Real-world Use Cases

### Scenario 1: Wrong Commit Message

You created a commit but want to correct it.

```bash
git reset --soft HEAD~1
git commit -m "Correct commit message"
```

### Scenario 2: Accidentally Staged a File

```bash
git reset HEAD app.txt
```

This unstages the file without deleting its working-directory changes.

### Scenario 3: Remove a Local Commit

```bash
git reset --hard HEAD~1
```

Only use this when you intentionally want to discard the affected local changes.

## 8. Common Mistakes

- Using `--hard` without checking the working directory.
- Confusing `--soft` with `--mixed`.
- Using reset on a shared branch without understanding its impact.
- Assuming reset and revert are the same.

## 9. Git Reset vs Git Revert

| Git Reset | Git Revert |
|---|---|
| Moves the branch pointer | Creates a new commit |
| Can rewrite local history | Preserves existing history |
| Useful for local cleanup | Useful for shared branches |
| Can discard changes | Applies an inverse change |

## 10. What I Learned

- Git Reset moves HEAD to another commit.
- Soft reset keeps changes staged.
- Mixed reset keeps changes unstaged.
- Hard reset updates the working directory and can discard changes.
- HEAD~1 and HEAD~2 refer to earlier commits.
- Reset and Revert have different purposes.

## 11. Practical Learning

Commands practiced:

```bash
git status
git log --oneline
git reset --soft HEAD~1
git reset --mixed HEAD~1
git reset --hard HEAD~1
```

## 12. Key Takeaway

`git reset` is a powerful tool for managing local Git history and staging changes. Always inspect your repository before using destructive options.


[&larr; Back to Main README](../../README.md)
