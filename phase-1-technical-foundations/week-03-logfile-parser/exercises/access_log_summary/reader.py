from collections.abc import Iterator
from pathlib import Path


def iter_lines(path: Path) -> Iterator[str]:
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            yield line.rstrip("\r\n")