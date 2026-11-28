# Day 1 - Git Internals and State Model

## 1. The Three Areas of Git

Git works with three main areas:

| Area | Purpose |
|---|---|
| Working Tree | Current files in the working directory |
| Staging Area (Index) | Selected file contents for the next commit |
| Repository | Stored Git objects and commit history |

Typical workflow:

```text
Working Tree
     |
     | git add
     v
Staging Area (Index)
     |
     | git commit
     v
Repository (Commit)
```

### Important Commands

```bash
git status          # Show working tree and staging status
git add README.md   # Stage the vurrent contents of README.md
git commit -m "..." # Create a commit from staged contents
```

**Important:** `git add` does not create a commit. It updates the staging area.

---

## 2. Understanding git diff

`git diff` displays differences between two states.

```bash
git diff
```

Shows **unstaged changes**:

```text
Working Tree vs. Staging Area
```

```bash
git diff --staged
```

Shows **staged changes**:

```text
Staging Area vs. HEAD
```

### What Happens if a Staged File Changes Again?

Consider this sequence:

1. Modify `README.md`.
2. Run `git add README.md`.
3. Modify `README.md` again.
4. Run `git commit`.

The commit contains the version staged in step 2, **not the newer working-tree version**.

After step 3:

- `git diff` shows the changes made after staging.
- `git diff --staged` shows the changes staged for the commit.

To include the newest changes, run `git add README.md` again.

**Key principle:** Git stages file contents at the time `git add` is executed.

---

## 3. Git Stores Snapshots

Git commit represent snapshots of a project's tracked files. not simply lists of changes.

Each commit references a tree describing the project structure.

Git can calculate differences between snapshots when needed.

### Git Object Types

| Object | Purpose |
|---|---|
| Blob | Stores file content |
| Tree | Stores directory entries referencing blobs and other trees |
| Commit | References a root tree, parent commits and metadata |
| Tag | Can reference another Git object |

Conceptual structure:

```text
Commit
  |
  +-- Tree (project root)
  |     |
  |     +-- Blob (README.md)
  |     |
  |     +-- Tree (src/)
  |            |
  |            +-- Blob (main.py)
  |
  +-- Parent Commit
```

Git identifies objects using content-based hashes.

Identical file content can therefore be represented by the same blob object.

**Important:** A blob stores file contents, not the filename. Filenames are stored in tree entries.

---

## 4. HEAD, Branches, and Commits

### Commit

A commit represents a recorded project snapshot and its metadata.

### Branch

A branch is a moveable reference to a commit.

When you create a new commit on a branch, the branch reference advances to that commit.

### HEAD

`HEAD` identifies the currently checked-out position in the repository.

Normally, it points symbolically to the current branch.

```text
HEAD
  |
  v
main
  |
  v
Commit C
  |
  v
Commit B
  |
  v
Commit A
```

In a detached HEAD state, `HEAD` can point directly to a commit.

### Useful Commands

```bash
git log --oneline --graph --decorate -5
```

Shows recent commits, branch labels and their relationships.

```bash
git rev-parse --abbrev-ref HEAD
```

Displays the current branch name in a normal branch checkout.

---

## 5. Inspecting Git Objects

Git provides commands for inspecting its internal objects.

### cat-file

```bash
git cat-file -t HEAD
```

Shows the object type referenced by `HEAD`.

Usually:

```text
commit
```

```bash
git cat-file -p HEAD
```

Displays the commit contents, including:

- Root tree hash
- Parent commit hash (if present)
- Author
- Committer
- Commit message

### ls-tree

```bash
git ls-tree HEAD
```

Displays entries in the root directory tree of the current commit.

Each entry contains information such as:

- File mode
- Object type
- Object hash
- Filename

Git objects are stored internally in the `.git` directory.

**Key distinction:**

- Blob = file content
- Tree = directory structure
- Commit = snapshot reference and history metadata
- Branch = reference to a commit

---

## 6. Understanding .gitignore

`.gitignore` specifies whoch untracked files and directories Git should ignore.

Typical examples:

```gitignore
.venv/
__pycache__/
.pytest_cache/

data/*.json
exercises/git-lab/

build/
dist/
*.egg-info/
```

Useful for excluding:

- Virtual environments
- Generated files
- Chache directories
- Temporary Git experiments
- Build artifacts
- Local application data

### Checking Ignored Files

```bash
git status --ignored -s
```

Displays a compact status, including ignored files.

**Important:** `.gitignore` does not automatically remove files already tracked by Git.

Ignore rules also depend on where the `.gitignore` file is located.

---

## 7. Project Structure for Week 4

Weekly project: **CLI Task Manager**

Initial structure:

```text
week-04-cli-taskmanager/
├── src/
│   └── task_manager/
│       ├── __init__.py
│       ├── __main__.py
│       ├── cli.py
│       ├── models.py
│       ├── storage.py
│       ├── service.py
│       └── reporting.py
├── tests/
├── exercises/
├── notes/
├── scripts/
├── data/
├── README.md
├── .gitignore
└── pyproject.toml
```

### Planned Responsibilities

| Module | Responsibility |
|---|---|
| `__main__.py` | Module execution entry point |
| `cli.py` | Command-line arguments |
| `models.py` | Task data models |
| `storage.py` | Persistent data storage |
| `service.py` | Task operations and business logic |
| `reporting.py` | Terminal output |

---

## Key Takeaways

- Git distinguishes the working tree, index and repository
- `git add` stages the current file contents
- `git diff`shows unstaged changes
- `git diff --staged` shows changes prepared for the next commit
- Commit represents project snapshots
- Blobs store file contents; trees store directory entries
- Commits reference trees and parent commits
- Branches are moveable references to commits
- `HEAD` identifies the checked-out position
- `cat-file` and `ls-tree` reveal internal Git objects
- `.gitignore` affects untracked files, not already tracked files
- Got experiments should be performed in safe environment