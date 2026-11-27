# Logfile Parser

## Purpose

A small command line program that validates logs against a predefined structure.

Furthermore it analyzes the logfile incrementally and prints a short report.

## Requirements

- Python 3.12 or newer

## Installation

### Clone the repository:

```bash
git clone <repository-url>
```

### Create a virtual environment:

```powershell
python -m venv .venv
```

### Activate the virtual environment

```powershell
.venv\Scripts\Activate.ps1
```

### Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

## Run the program

```bash
python -m src.main <logfile-path> --top 5 --log-level WARNING
```

`--top` and `--log-level` are optional parameter.

To determine the exact functions of these parameter call `python -m src.main --help`.



## Example valid log lines

2026-11-22 21:01:47 DEBUG [api] Preparing response payload
2026-11-22 21:04:03 INFO [auth] User logged in successfully
2026-11-22 21:03:35 WARNING [cache] Cache entry is outdated
2026-11-22 21:04:57 CRITICAL [server] Server shutting down unexpectedly
2026-11-22 21:03:44 ERROR [api] Failed to process request

The exact business rules can be evaluated in `parser.py`.