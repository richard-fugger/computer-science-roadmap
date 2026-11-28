from collections import Counter
from dataclasses import dataclass


@dataclass(frozen=True)
class LogEntry:
    method: str
    path: str
    http_status: int
    duration_in_ms: int

@dataclass(frozen=False)
class LogReport:
    http_status_groups: Counter
    slowest_request: LogEntry | None
    total_lines: int = 0
    valid_lines: int = 0
    

    def update(self, entry: LogEntry | None) -> None:
        self.total_lines += 1
        if entry is None:
            return
        self.valid_lines += 1
        self.http_status_groups[str(entry.http_status)[:1]] += 1
        if self.slowest_request is None or self.slowest_request.duration_in_ms < entry.duration_in_ms:
            self.slowest_request = entry