# Git Fundamentals

## 1. Introduction

Git is a distributed version control system (VCS) used to track changes in source code and collaborate with other developers.

Git helps developers:
- Track changes in files.
- Maintain project history.
- Restore previous versions.
- Work safely with code changes.
- Collaborate with other developers.

## 2. What is Version Control?

Version Control is a system that records changes made to files over time.

It allows developers to:
- Track who changed the code.
- Understand what changed.
- Restore previous versions.
- Maintain a history of development.

## 3. Git Installation (Ubuntu)

Update the package list:

```bash
sudo apt update
```

Install Git:

```bash
sudo apt install git -y
```

Check Git version:

```bash
git --version
```

## 4. Git Configuration

Configure your Git username:

```bash
git config --global user.name "Your Name"
```

Configure your email:

```bash
git config --global user.email "your@email.com"
```

Check Git configuration:

```bash
git config --list
```

The `--global` option applies the configuration to all repositories for the current user.

## 5. Initialize a Git Repository

Create a project directory:

```bash
mkdir -p ~/Desktop/projects/git-learning
```

Navigate to the project:

```bash
cd ~/Desktop/projects/git-learning
```

Initialize Git:

```bash
git init
```

Git creates a hidden `.git` directory that stores repository metadata and version history.

## 6. Understanding the Three Main Areas

Git uses three important areas:

### Working Directory

The Working Directory contains the actual project files. Changes made to files initially exist here.

### Staging Area

The Staging Area contains changes selected for the next commit.

Command:

```bash
git add README.md
```

### Repository

The Repository stores committed snapshots and project history.

Command:

```bash
git commit -m "Initial commit"
```

## 7. Basic Git Workflow

The basic Git workflow:

```text
Working Directory
       |
       | git add
       v
Staging Area
       |
       | git commit
       v
Local Repository
```

## 8. Important Git Commands

| Command | Description |
|---|---|
| `git init` | Initialize a repository |
| `git status` | Check repository status |
| `git add filename` | Stage a specific file |
| `git add .` | Stage changes in the current directory |
| `git commit -m "message"` | Create a commit |
| `git log` | Show commit history |
| `git log --oneline` | Show compact commit history |
| `git diff` | Show unstaged changes |
| `git diff --cached` | Show staged changes |
| `git config --list` | Show Git configuration |
| `git --version` | Check installed Git version |

## 9. Create and Track a File

Create a README file:

```bash
echo "# Git Learning Project" > README.md
```

Read the file:

```bash
cat README.md
```

Check repository status:

```bash
git status
```

Stage the file:

```bash
git add README.md
```

Create the first commit:

```bash
git commit -m "Initial commit"
```

## 10. Modify an Existing File

Append new content:

```bash
echo "Learning Git and GitHub with commands." >> README.md
```

Check the changes:

```bash
git diff
```

Stage the changes:

```bash
git add README.md
```

Commit the changes:

```bash
git commit -m "Update README"
```

## 11. Understanding Git Diff

Git provides different commands to inspect changes.

### Unstaged Changes

```bash
git diff
```

Shows changes that have not been staged.

### Staged Changes

```bash
git diff --cached
```

Shows changes that have been staged but not committed.

## 12. Understanding Git Log

View detailed commit history:

```bash
git log
```

View compact commit history:

```bash
git log --oneline
```

Commit history helps developers understand how a project has evolved.

## 13. Common Mistakes

- Forgetting to configure Git username and email.
- Forgetting to stage files before committing.
- Writing unclear commit messages.
- Confusing `git diff` with `git diff --cached`.
- Committing without checking `git status`.
- Accidentally staging unwanted files.

## 14. What I Learned

Through practical Git exercises, I learned:

- What Git and Version Control are.
- How to install Git on Ubuntu.
- How to configure Git globally.
- How to initialize a repository.
- How the Working Directory, Staging Area, and Repository work.
- How to track file changes.
- How to create commits.
- How to inspect changes using Git Diff.
- How to review project history using Git Log.

## 15. Key Takeaway

Git is an essential tool for modern software development. Understanding repositories, staging, commits, and history provides the foundation for advanced Git workflows and professional development.

---

[⬅ Back to Main README](../../README.md)
