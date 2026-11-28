import re

from access_log_summary.models import LogEntry

LOG_PATTERN = re.compile(r"(?P<method>POST|GET|PUT)"
                         r"\s(?P<path>/.*)"
                         r"\s(?P<http_status>[1-5][0-9]{2})"
                         r"\s(?P<duration>[0-9]+)ms")

def parse_line(line: str) -> LogEntry | None:
    match = LOG_PATTERN.fullmatch(line)
    if match is None:
        return None
    return LogEntry(
        method = match.group("method"),
        path = match.group("path"),
        http_status = int(match.group("http_status")),
        duration_in_ms = int(match.group("duration"))
    )

