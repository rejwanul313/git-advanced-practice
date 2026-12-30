# 09. Git Tag & Semantic Versioning

## Overview

Git Tag is used to mark specific points in a repository's history as important, usually to identify software releases.

Semantic Versioning (SemVer) provides a standard way to version software releases.

In this module, I learned how to create, inspect, manage, synchronize, and publish Git tags using Git and GitHub.

## Learning Objectives

- Understand Git Tags and their purpose.
- Differentiate between Annotated and Lightweight Tags.
- Understand Semantic Versioning (MAJOR.MINOR.PATCH).
- Create and manage release tags.
- Maintain a CHANGELOG.
- Push tags to GitHub.
- Create GitHub Releases.
- Synchronize local and remote tags.
- Understand `git describe`.

---

## 1. Understanding Git Tags

A Git Tag is a reference to a specific Git object, usually a commit.

Tags are commonly used to mark software releases.

Example:

```bash
git tag
```

Output:

```text
v0.9.0
v1.0.0
v1.0.1
v1.1.0
```

Git supports two main types of tags.

### 1.1 Annotated Tag

An Annotated Tag creates a separate Git Tag object.

It contains:
- Tag name
- Tagger name and email
- Creation date
- Tag message
- Optional cryptographic signature

Create an Annotated Tag:

```bash
git tag -a v1.0.0 -m "First stable production release"
```

Inspect:

```bash
git show v1.0.0
```

Check object type:

```bash
git cat-file -t v1.0.0
```

Output:

```text
tag
```

### 1.2 Lightweight Tag

A Lightweight Tag is a simple reference directly pointing to an existing Git object, usually a commit.

Create:

```bash
git tag v1.0.1
```

Inspect:

```bash
git show v1.0.1
```

Check object type:

```bash
git cat-file -t v1.0.1
```

Output:

```text
commit
```

### Annotated vs Lightweight

| Feature | Annotated | Lightweight |
|---|---|---|
| Separate Tag object | Yes | No |
| Tagger information | Yes | No |
| Tag message | Yes | No |
| Creation date | Yes | No |
| Common usage | Official releases | Temporary labels |

**Best Practice:** Use Annotated Tags for official software releases and Lightweight Tags for temporary or private references.

---

## 2. Semantic Versioning (SemVer)

Semantic Versioning follows this structure:

```text
MAJOR.MINOR.PATCH
```

Example:

```text
v1.2.3
```

| Component | Meaning | When to increment |
|---|---|---|
| MAJOR | Breaking changes | Incompatible API or behavior changes |
| MINOR | New features | Backward-compatible functionality |
| PATCH | Bug fixes | Backward-compatible bug fixes |

### Practical Examples

| Version | Description |
|---|---|
| v0.9.0 | Initial development release |
| v1.0.0 | First stable production release |
| v1.0.1 | Bug fix |
| v1.1.0 | New backward-compatible feature |
| v2.0.0 | Breaking changes |

### Versioning Rules

- MAJOR changes reset MINOR and PATCH to zero.
- MINOR changes reset PATCH to zero.
- PATCH changes only the PATCH number.
- A new backward-compatible feature increments MINOR.
- A backward-compatible bug fix increments PATCH.

---

## 3. Creating a Release Tag

### Step 1: Create an Annotated Tag

```bash
git tag -a v0.9.0 -m "Initial development release"
```

### Step 2: Create Another Release Tag

```bash
git tag -a v1.0.0 -m "First stable production release"
```

### Step 3: Create a Lightweight Tag

```bash
git tag v1.0.1
```

### Step 4: List Tags

```bash
git tag
```

Show tag messages:

```bash
git tag -n
```

Show decorated commit history:

```bash
git log --oneline --decorate
```

The `--decorate` option displays references such as:
- Local branches
- Remote-tracking branches
- Tags
- HEAD

---

## 4. Maintaining CHANGELOG.md

A CHANGELOG documents important changes introduced in each software release.

Example:

```markdown
# Changelog

All notable changes to this project are documented here.

## [1.1.0] - 2026-12-27

### Added
- Remember Me login feature.

### Release
- Added a backward-compatible login feature.

## [1.0.0] - 2026-12-27

### Added
- Login feature.
- Payment API.

### Fixed
- Login validation bug.

### Release
- First stable production release.
```

### Why is CHANGELOG important?

- Documents release history.
- Helps developers understand changes.
- Makes version comparisons easier.
- Helps users understand new features and bug fixes.

---

## 5. Conventional Commit Messages

Conventional Commits provide a structured format for commit messages.

Common prefixes:

| Prefix | Purpose |
|---|---|
| feat: | New feature |
| fix: | Bug fix |
| docs: | Documentation changes |
| chore: | Maintenance tasks |
| refactor: | Code restructuring |
| test: | Test-related changes |

Examples:

```bash
git commit -m "feat: add remember me login feature"

git commit -m "fix: improve password validation"

git commit -m "docs: update changelog for v1.1.0"
```

---

## 6. Publishing a Release to GitHub

A GitHub Release is a published release associated with a Git Tag.

### Step 1: Commit the Feature

```bash
git add app.txt
git commit -m "feat: add remember me login feature"
```

### Step 2: Update CHANGELOG.md

Add the new release information.

### Step 3: Commit Changelog

```bash
git add CHANGELOG.md
git commit -m "docs: update changelog for v1.1.0"
```

### Step 4: Create Annotated Tag

```bash
git tag -a v1.1.0 -m "Release v1.1.0: Add Remember Me login feature"
```

### Step 5: Inspect Tag

```bash
git cat-file -t v1.1.0

git show v1.1.0
```

### Step 6: Push Branch

```bash
git push origin master
```

### Step 7: Push Specific Tag

```bash
git push origin v1.1.0
```

### Step 8: Verify Remote Tag

```bash
git ls-remote --tags origin
```

### Step 9: Publish GitHub Release

1. Open the GitHub repository.
2. Navigate to Releases.
3. Click Draft a new release.
4. Select the existing tag `v1.1.0`.
5. Enter the release title.
6. Add release notes.
7. Click Publish release.

Published Release:

https://github.com/rejwanul313/git-advanced-practice/releases/tag/v1.1.0

---

## 7. Git Tag Management

### 7.1 List All Tags

```bash
git tag
```

### 7.2 List Tags with Messages

```bash
git tag -n
```

### 7.3 Filter Tags

```bash
git tag -l "v1.*"

git tag -l "v0.*"
```

### 7.4 Inspect a Tag

```bash
git show v1.1.0
```

### 7.5 Delete a Local Tag

```bash
git tag -d practice-delete
```

### 7.6 Delete a Remote Tag

```bash
git push origin --delete practice-delete
```

**Warning:** Deleting a published release tag can affect users and release references. Avoid deleting official release tags unless absolutely necessary.

---

## 8. Local and Remote Tag Synchronization

### Push All Local Tags

```bash
git push origin --tags
```

This publishes all local tags to the remote repository.

### Fetch Remote Tags

```bash
git fetch --tags
```

This retrieves tags from the remote repository.

### Verify Remote Tags

```bash
git ls-remote --tags origin
```

### Command Comparison

| Command | Direction | Purpose |
|---|---|---|
| `git push origin --tags` | Local → Remote | Push all tags |
| `git push origin v1.1.0` | Local → Remote | Push one tag |
| `git fetch --tags` | Remote → Local | Fetch remote tags |
| `git ls-remote --tags origin` | Remote inspection | List remote tags |

**Important:** Pushing a branch and pushing tags are separate operations. Explicitly push release tags when publishing them.

---

## 9. Git Describe

The `git describe` command generates a human-readable name for a commit based on an available tag.

### Basic Command

```bash
git describe
```

Example:

```text
v1.1.0
```

This means the current commit is directly tagged with `v1.1.0`.

### Include Lightweight Tags

```bash
git describe --tags
```

By default, `git describe` considers Annotated Tags.

The `--tags` option also allows Lightweight Tags to be considered.

### Example Output

```text
v1.1.0-2-gabc1234
```

Meaning:

- `v1.1.0` = Selected tag.
- `2` = Number of commits after that tag.
- `gabc1234` = Abbreviated commit hash.

When multiple tags point to the same commit, Git's selection rules determine which tag is displayed. Creating a Lightweight Tag more recently does not guarantee it will be selected over an Annotated Tag.

---

## 10. Important Git Tag Commands

| Command | Description |
|---|---|
| `git tag` | List all tags |
| `git tag -n` | List tags with messages |
| `git tag -a v1.0.0 -m "Release"` | Create Annotated Tag |
| `git tag v1.0.1` | Create Lightweight Tag |
| `git show v1.0.0` | Inspect tag |
| `git cat-file -t v1.0.0` | Identify object type |
| `git tag -l "v1.*"` | Filter tags |
| `git tag -d v1.0.1` | Delete Local Tag |
| `git push origin v1.1.0` | Push specific tag |
| `git push origin --tags` | Push all tags |
| `git fetch --tags` | Fetch remote tags |
| `git ls-remote --tags origin` | List remote tags |
| `git describe` | Describe current commit |
| `git describe --tags` | Include Lightweight Tags |

---

## 11. Practical Lab Summary

Repository:

https://github.com/rejwanul313/git-advanced-practice

Practice directory:

```text
tag-lab/
├── app.txt
└── CHANGELOG.md
```

### Release History

| Version | Type | Description |
|---|---|---|
| v0.9.0 | Annotated | Initial development release |
| v1.0.0 | Annotated | First stable production release |
| v1.0.1 | Lightweight | Password validation bug fix |
| v1.1.0 | Annotated | Remember Me login feature |

### Important Commits

| Commit | Message |
|---|---|
| `fb13f47` | fix: improve password validation |
| `441f390` | feat: add remember me login feature |
| `06eefc8` | docs: update changelog for v1.1.0 |

### Published Release

Version: `v1.1.0`

Release URL:

https://github.com/rejwanul313/git-advanced-practice/releases/tag/v1.1.0

Tag type: Annotated

Release type: Minor

---

## 12. Key Takeaways

After completing this module, I can:

- Create and inspect Annotated and Lightweight Tags.
- Understand Semantic Versioning.
- Follow Conventional Commit messages.
- Maintain CHANGELOG.md.
- Create release versions.
- Push Git tags to GitHub.
- Synchronize local and remote tags.
- Manage and delete temporary tags.
- Use `git describe` to identify commits.
- Publish GitHub Releases.

## Learning Status

**Topic 09: Git Tag & Semantic Versioning — Completed**

Next Topic: **Git Bisect — Finding Bug-Introducing Commits Using Binary Search.**