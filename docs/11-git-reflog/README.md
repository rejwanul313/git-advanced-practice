# Git Reflog

## 1. Introduction

Git Reflog (Reference Logs) records changes to the tips of local
references, including HEAD and branch references.

It helps developers find previous commit positions and recover
commits after accidental operations such as `git reset --hard`.

## 2. Git Log vs Git Reflog

| Command | Purpose |
|---|---|
| `git log` | Displays reachable commit history |
| `git reflog` | Displays local reference movement history |
| `git log -g` | Displays reflog entries in log format |

## 3. Important Commands

### View HEAD reflog

```bash
git reflog
q
/q
\q
