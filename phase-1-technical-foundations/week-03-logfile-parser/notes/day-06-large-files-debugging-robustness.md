# Day 6 - Large Files, Debugging, and Robustness

## 1. Processing Large Files

Large files should be processed incrementally instead of loading their entire content into memory.

Three common approaches:

| Method | Behavior |
|---|---|
| `file.read()` | Reads all remaining content into one string |
| `file.readlines()` | Reads all remaining lines into a list |
| `for line in file` | Reads and processes lines incrementally |

Example:

```python
with open("sample.log", "r", encoding="utf-8") as file:
    for line in file:
        process(line)
```

This avoids storing the entire logfile in memory.

**Important:** Streaming primarily reduces memory consumption. It does not automatically make a program faster.

---

## 2. Generating Synthetic Test Data

Synthetic test data is artificially generated date used to test software under controlled conditions.

For the logfile parser, a large test file should contain:

- Multiple log levels
- Different components
- Repeadet error messages
- Intentionally invalid lines
- Thousands of entries

When generating large files:

1. Open the ouput file using `with`
2. Generate one log line per iteration
3. Write each line directly to the file
4. Avoid creating a list containing all generated lines

Example output structure:

```text
output/
└── large_test.log
```

Large generated files should be excluded from Git using `.gitignore`.

---

## 3. Measuring Execution Time

Python's `time` module provides `perf_counter()` for measuring elapsed time.

```python
import time

start = time.perf_counter()

# Code to measure

end = time.perf_counter()

elapsed = end - start
print(f"Elapsed: {elapsed:.3f} seconds")
```

`perf_counter()` uses a high-resolution clock suitable for measuring durations.

When comparing performance:

- Use comparable input data
- Measure the same operation
- Run measurable multiple times
- Avoid including unreleated work, such as generating test data

Performance measurements can vary between runs.

---

## 4. Memory Consumption

Streaming avoids storing every raw log line or parsed `LogEntry`.

However, other data structures still consume memory.

Examples:

```python
by_level = Counter()
by_component = Counter()
error_messages = Counter()
```

Memory usage depends on the number of distinct key retained.

For example:

- Five possible log levels → a small, bounded Counter
- Millions of unique error messages → potentially large Counter

Therefore:
**Streaming does not necessarily mean O(1) total memory usage.**

It reduces the memory needed for reading the input, while aggregation structures may still grow.

### tracemalloc (Optional)

Pyhton's `tracemalloc` module can track memory allocations made by Python.

Useful functions:

```python
tracemalloc.start()
tracemalloc.get_traced_memory()
tracemalloc.stop()
```

`get_traced_memory()` returns current and peak traced memory usage in bytes.

This is useful for approximate comparisons, but does not measure every kind of process memory.

---

## 5. Systematic Debugging

Debugging should focus on identifying the **root cause**, not merely the visible symptom.

Recommended workflow:

1. **Reproduce** the problem consistently
2. **Describe** the expected and actual behaviour
3. **Write a failing test** for the problem
4. **Set a breakpoint** near the suspected code
5. **Inspect veriables** and the Call Stack
6. **Identify** the first incorrect state change
7. **Fix** the underlying problem
8. **Run the test again** to verify the correction

Example:

```text
Given:
A logfile containing one invalid line.

Expected:
invalid_lines = 1

Actual:
invalid_lines = 0
```

A debugger can help determine where the invalid line was lost or counted incorrectly

---

## 6. Debugger Concepts

| Concept | Purpose |
|---|---|
| Breakpoint | Pause execution at a specific line |
| Step Into | Enter a called function |
| Step Over | Execute a line without entering calls |
| Step Out | Finish the current function |
| Variables | Inspect current values and types |
| Call Stack | Identify the active chain of function calls |
| Continue | Resume execution |

**Root cause vs. symptom:**

An incorrect statistic may appear in `reporting.py`, even though the faulty calculation happened earlier in `models.py`.

---

## 7. Robustness and Adge Cases

Robust software handles expected invalid inputs without unpredictable behaviour.

Importnant test cases:

| Test case | Expected behavior |
|---|---|
| Valid log entry | Correct LogEntry |
| Invalid timestamp | Invalid line |
| Unknown log level | Invalid line |
| Empty file | Zero counts, no crash |
| Only invalid lines | No valid entries |
| Repeated errors | Correct frequencies |
| No errors | Error timestamps are `None` |
| Missing file | Clear error and nonzero exit code |
| Invalid CLI arguments | Helpful error message |
| Large file | Incremental processing |

A useful invariant for the report is:

```text
total_lines = valid_entries + invalid_lines
```

This relationship should remain true for every processed logfile.

---

## Key Takeaways

- Large files should be processed incrementally
- `read()` and `readlines()` load remaining content into memory
- `perf_counter()` measures elapsed execution time
- `tracemalloc` can provide approximately Python memory measurements
- Streaming reduces input memory usage, but Counters may still grow
- Debugging should begin with a reproducible problem
- A failing test helps verify that a bug has been fixed
- Breakpoints and the Call Stack help identify root causes
- Robust programs distinguish invalid input from runtime failures
- Correctness, memory usage, and performance are separate concerns