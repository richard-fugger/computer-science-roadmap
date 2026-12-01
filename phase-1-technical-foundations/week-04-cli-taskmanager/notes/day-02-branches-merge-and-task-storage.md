# Day 2 - Branches, Merge, and Task Storage

## 1. Understanding Git Branches

A Git branch is a **moveable reference to a commit**.

When a new commit is created, the currently checked-out branch normally advanced to that commit.

```text
main
  |
  v
Commit A --- Commit B
               ^
               |
        feature/add-task
```

Both branches can initially reference the same commit.

After creating a new commit on `feature/add-task`, only that branch advances.

### Useful Commands

```bash
git branch                     # List local branches
git switch -c feature/add-task # Create and switch to branch
git switch main                # Switch to main
git status -sb                 # Short status with branch info
```

**Important:** Creating a branch does not copy the entire repository. It creates a new reference to an existing commit.

---

## 2. Merging Branches

`git merge` integrates changes from another branch into the currently checked-out branch.

### Fast-Forward Merge

A fast-forward is possible when the current branch has not diverged from the branch being merged.

```text
Before:

main
 |
 A --- B --- C
             ^
             |
        feature/add-task

After:

A --- B --- C
            ^
            |
          main
```

Git simply moves the `main` reference forward.

No additional merge commit is necessary.

### Three-Way Merge

When both branches contain independent commits, Git may create a merge commit.

```text
      B --- C   feature
     /       \
    A --- D --- M   main
```

`M` is a merge commit with two parents.

A merge does not necessarily create a merge commit; Git may use fast-forward when possible.

### Typical Workflow

```bash
git switch main
git merge feature/add-task
```

Always check the current branch before merging.

---

## 3. Merge Conflicts

A merge conflict occurs when Git automatically combine changes.

For example, two branches modify the same line differently.

Git may insert conflict markers:

```text
<<<<<<< HEAD
Priority: high
=======
Priority: medium
>>>>>>> feature/filter
```

Meaning:

- `<<<<<<< HEAD` - Current branch's version
- `=======` - Separator
- `>>>>>>> feature/filter` - Incoming branch's version

### Resolving a Comflict

1. Open the conflicted file
2. Examine both versions
3. Decide on the correct final content
4. Remove all cinflict markers
5. Stage the resolved file
6. Complete the merge

Useful commands:

```bash
git status             # Find conflicted files
git add README.md      # Mark conflict as resolved
git merge --continue   # Complete merge
```

To abandon an ongoing merge:

```bash
git merge --abort
```

**Important:** Resolve conflicts in a clean, disposable test repository first. Avoid experimenting on shared branches.

---

## 4. Inspecting Git History

Git provides several commands to understand commits and their relationships.

```bash
git log --oneline --graph --all --decorate
```

Displays the commit history as a graph, including branch references.

```bash
git show HEAD
```

Shows information and changes associated with the latest checked-out commit.

```bash
git diff main..feature/add-task
```

Compares the file snapshots referenced by the two branches.

```bash
git status
```

Shows the current state, including unfinished merges and conflicts.

### Important Distinction

- `git diff` - Compare file contents.
- `git log` - Examine commit history.
- `git show` - Inspect a specific Git object or commit.
- `git status` - Examine the current working tree and index.

---

## 5. CLI Applications with Subcommands

A CLI can support multiple operations through **subcommands**.

For our task manager:

```text
task add "Write tests"
task add "Review Git"
task list
```

Later:

```text
task complete 3
task delete 4
```ah

Python's `argparse` supports subcommands:

```python
parser = argparse.ArgumentParser()

subparsers = parser.add_subparsers(
  dest="command",
  required=True
)
```

Each subcommanmd can have its own arguments.

For example, `add` needs a task description, while `list` may not require additional arguments.

**Important:** the `task` executable will be configured during packaging later this week. Today, focus implementing the command logic.

---

## 6. JSON Persistence

**Persistence** means that application data survives after the program terminates.

Without persistence:

```text
Start program
    ↓
Create task
    ↓
Terminate program
    ↓
Task is lost
```

With JSON persistence:

```text
Start program
    ↓
Load tasks from JSON
    ↓
Modify task data
    ↓
Save updated JSON
    ↓
Terminate program
```

### Reading and Writing JSON

```python
import json

# Reading
with open(path, "r", encoding="utf-8") as file:
  data = json.load(file)

# Writing
with open(path, "w", encoding="utf-8") as file:
  json.dump(data, file, indent=2)
```

`json.load()` converts JSON data into Python objects.

`json.dump()` serializes Python objects into JSON.

### Important Error Cases

| Situation | Expected Behavior |
|---|---|
| Data file does not exist | Start with empty task state |
| Data file contains valid JSON | Load stored tasks |
| JSON syntax is invalid | Report an error |
| File cannot be read | Handle the I/O error |
| File cannot be written | Report the failure |

**Never silently overwrite invalid JSON with an empty task list.** That could destroy existing user data.

---

## 7. Task IDs and State

Each task should have a unique ID.

Example:

```json
{
  "next_id": 3,
  "tasks": [
    {
      "id": 1,
      "title": "Write tests",
      "completed": false
    },
    {
      "id": 2,
      "title": "Review Git",
      "completed": false
    }
  ]
}
```

### Why Store next_id?

The `next_id` value identifies the ID that should be assigned to the next task.

After creating a task:

```text
Assigned ID: 3
Next available ID: 4
```

If task 3 is later deleed, the next task should still receive ID 4.

**Important:** IDs must not be reused merely because a task was deleted.

Therefore, `next_id` should be stored persistently alongside the tasks.

---

## 8. Separating Responsibilities

The task manager should use the following modules:

| Module | Responsibility |
|---|---|
| `models.py` | Task data models and state |
| `storage.py` | Load and save JSON data |
| `service.py` | Task creation, IDs and business rules |
| `cli.py` | Parse commands and arguments |
| `reporting.py` | Format terminal output |

### Conceptual Data Flow

```text
CLI command
     ↓
Load stored state
     ↓
Service performs operation
     ↓
Update state
     ↓
Save changes to JSON
     ↓
Display result
```

Not every operation modifies data. For example, `list` normally only reads and displays tasks.

Business logic should depend on terminal formatting.

---

## 9. Testing Persistent Data

A task manager must work correctly across separate program executions.

Important test scenarios:

- Adding a task increases the task count.
- A newly created task receives a unique ID.
- Tasks remain available after reloading the JSON file.
- A missing data file produces empty state.
- Invalid JSON does not get overwritten.
- Multiple tasks preserve their individual values.

---

## 10. Safe Git Practice

For merge-conflict exercises:

- Use a separate disposable Git repository.
- Start from a clean committed state.
- Create two branches with conflicting changes.
- Inspect the conflict markers.
- Resolve the conflict manually.
- Examine tge resulting commit graph.

For the actual task manager:

- Work on `feature/add-task`.
- Implement the initial `add` and `list` commands.
- Test JSON persistence.
- Merge the completed feature into your starting branch.

Do not perform destructive Git experiments in the main learning repository.

---

Key Takeaways

- Branches are moveable references to commits.
- A fast-forward merge moves a branch reference forward.
- Diverged histories may require a merge commit.
- Merge conflicts require manual decisions when Git cannot combine changes.
- Conflict markers must be removed before completing a merge.
- `git log --graph` visualises commit relationships.
- CLI subcommands represent different application operations.
- JSON persistence alows data to survive program restarts.
- Missing and corrupted data files must be treated differently.
- `next_id` prevents deleted task IDs from being reused.
- Service logic, storage and terminal output should remain separated.
- Temporary files make persistence tests independent and reproducible.