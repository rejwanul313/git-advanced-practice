# Git Branching & Merging

## 1. Introduction

Git Branching allows developers to work on different features, bug fixes, or experiments independently without directly modifying the main development branch.

Git Merging combines changes from different branches into a single branch.

Branching and merging are essential parts of professional software development workflows.

## 2. What is a Git Branch?

A branch is a movable pointer to a commit.

Developers use branches to:
- Develop new features independently.
- Fix bugs without affecting the main branch.
- Test experimental changes.
- Collaborate with other developers.
- Keep the main branch stable.

## 3. View Existing Branches

Show all local branches:

```bash
git branch
```

Show local and remote branches:

```bash
git branch -a
```

The current branch is marked with `*`.

## 4. Create a New Branch

Create a branch:

```bash
git branch feature-login
```

This creates a branch but does not switch to it.

Switch to the new branch:

```bash
git switch feature-login
```

Create and switch to a branch in one command:

```bash
git switch -c feature-payment
```

Older alternative:

```bash
git checkout -b feature-payment
```

## 5. Switch Between Branches

Switch to main:

```bash
git switch main
```

Switch to another branch:

```bash
git switch feature-login
```

`git switch` changes the current working branch.

## 6. Make Changes in a Feature Branch

Create a file:

```bash
echo "Login feature added" > login.txt
```

Stage the file:

```bash
git add login.txt
```

Commit the change:

```bash
git commit -m "Add login feature"
```

This commit belongs to the currently checked-out branch.

## 7. Merge Branches

Merging combines changes from another branch into the current branch.

Example:

Switch to main:

```bash
git switch main
```

Merge the feature branch:

```bash
git merge feature-login
```

Important: The branch receiving the changes must be checked out before running the merge command.

## 8. Types of Merge

### Fast-Forward Merge

A Fast-Forward Merge happens when the target branch has not moved forward since the feature branch was created.

Git simply moves the target branch pointer forward.

### Three-Way Merge

A Three-Way Merge happens when both branches have new commits after they diverged.

Git uses:
- The common ancestor commit.
- The current branch tip.
- The branch being merged.

Git combines the changes and may create a merge commit.

## 9. Merge Conflict

A Merge Conflict occurs when Git cannot automatically combine changes from different branches.

For example, two branches modify the same part of a file differently.

Git may display conflict markers:

```text
<<<<<<< HEAD
Current branch content
=======
Incoming branch content
>>>>>>> feature-login
```

### Resolve a Merge Conflict

1. Open the conflicted file.
2. Decide which changes to keep.
3. Edit the file and remove conflict markers.
4. Stage the resolved file.
5. Complete the merge commit if Git requires it.

Commands:

```bash
git status
```

After resolving the file:

```bash
git add filename
git commit
```

For a merge in progress, Git may open an editor for the merge commit message.

To cancel an unresolved merge:

```bash
git merge --abort
```

## 10. Delete a Branch

Delete a merged local branch:

```bash
git branch -d feature-login
```

Force-delete a local branch:

```bash
git branch -D feature-login
```

Warning: `-D` can delete a branch even if its changes have not been merged.

## 11. Rename a Branch

Rename the current branch:

```bash
git branch -m new-branch-name
```

Rename another branch:

```bash
git branch -m old-name new-name
```

## 12. Useful Branch Commands

| Command | Description |
|---|---|
| `git branch` | List local branches |
| `git branch -a` | List all branches |
| `git branch name` | Create a branch |
| `git switch name` | Switch branches |
| `git switch -c name` | Create and switch |
| `git merge name` | Merge another branch |
| `git branch -d name` | Delete a merged branch |
| `git branch -D name` | Force-delete a branch |
| `git branch -m name` | Rename current branch |

## 13. Common Mistakes

- Merging while on the wrong branch.
- Forgetting to commit changes before switching branches.
- Deleting a branch before checking whether its work is merged.
- Leaving conflict markers in a file.
- Confusing branch creation with branch switching.
- Assuming every merge creates a merge commit.

## 14. What I Learned

Through practical Git exercises, I learned:

- What Git branches are and why they are useful.
- How to create and switch branches.
- How to work independently on feature branches.
- How to merge feature branches into the main branch.
- The difference between Fast-Forward and Three-Way Merge.
- How to identify and resolve merge conflicts.
- How to delete and rename branches.

## 15. Key Takeaway

Branching makes parallel development possible, while merging integrates independent work. Understanding both concepts is essential for managing real-world software projects.

---

[⬅ Back to Main README](../../README.md)
