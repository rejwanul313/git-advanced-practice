# Git Bisect — Finding Bugs with Binary Search

## 1. Introduction

`git bisect` is a Git debugging tool that helps identify the first commit that introduced a bug.

It uses the **Binary Search Algorithm** to narrow down the problematic commit efficiently.

Instead of checking every commit manually, Git divides the commit history into smaller sections and tests selected commits.

## 2. How Git Bisect Works

Git Bisect requires two known points:

- **Good commit:** A commit where the application works correctly.
- **Bad commit:** A commit where the bug exists.

Git checks commits between these two points and narrows down the search until it identifies the first bad commit.

### Binary Search Example

If a repository contains 100 commits, binary search needs approximately 7 checks to identify the problematic commit.

## 3. Basic Git Bisect Commands

| Command | Description |
|---|---|
| `git bisect start` | Start a bisect session |
| `git bisect good` | Mark the current commit as good |
| `git bisect bad` | Mark the current commit as bad |
| `git bisect good <commit>` | Mark a specific commit as good |
| `git bisect bad <commit>` | Mark a specific commit as bad |
| `git bisect skip` | Skip a commit that cannot be tested |
| `git bisect log` | Display bisect session history |
| `git bisect reset` | End the session and return to the original branch |

## 4. Practical Lab

### Step 1: Create a Working Calculator

```python
def calculate_total(price, quantity):
    return price * quantity
```

### Step 2: Add Discount Calculation

```python
def calculate_discount(price, discount_percent):
    return price * (1 - discount_percent / 100)
```

### Step 3: Introduce an Intentional Bug

The correct implementation:

```python
return price * (1 - discount_percent / 100)
```

The buggy implementation:

```python
return price + (price * discount_percent / 100)
```

The incorrect formula increases the price instead of reducing it.

### Step 4: Run the Test

```bash
python3 test_calculator.py
```

The discount assertion fails because the implementation is incorrect.

### Step 5: Start Git Bisect

```bash
git bisect start
git bisect bad
git bisect good af4d484
```

Git automatically checks out a commit in the middle of the search range.

### Step 6: Test Selected Commits

```bash
python3 test_calculator.py
```

Mark the selected commit according to the test result:

```bash
git bisect good
```

Or:

```bash
git bisect bad
```

Continue until Git identifies the first bad commit.

### Step 7: Identify the First Bad Commit

Our practical result:

```text
4e83b3b fix: intentionally introduce discount calculation bug
```

Git identified this as the first bad commit.

### Step 8: Reset Bisect

```bash
git bisect reset
```

This ends the bisect session and returns to the original branch position.

## 5. Automated Git Bisect

Git can automatically run a test script against each selected commit.

Example:

```bash
git bisect start
git bisect bad
git bisect good <known-good-commit>
git bisect run python3 test_calculator.py
```

Exit status interpretation:

- Exit code `0`: Good commit.
- Exit code `1–127`, except `125`: Bad commit.
- Exit code `125`: Skip the commit.

Git automatically performs the search and reports the first bad commit.

## 6. Useful Additional Commands

### View Bisect History

```bash
git bisect log
```

### Skip a Commit

```bash
git bisect skip
```

### Stop Bisect

```bash
git bisect reset
```

## 7. Important Notes

- Always identify a known good and a known bad commit.
- Run reliable tests at every selected commit.
- Avoid modifying tracked files during the bisect session.
- Use `.gitignore` to prevent Python cache files from being tracked.
- Remember that Git Bisect checks commit history, not individual lines of code.
- Use `git bisect reset` after completing the investigation.

## 8. What I Learned

- Understanding binary search in Git debugging.
- Identifying good and bad commits.
- Finding the first commit that introduced a bug.
- Using manual Git Bisect commands.
- Understanding detached HEAD during a bisect session.
- Resetting a bisect session safely.
- Understanding automated testing with `git bisect run`.

## 9. Conclusion

Git Bisect is a powerful debugging tool for locating the exact commit responsible for introducing a bug.

It significantly reduces debugging time in repositories with long commit histories.