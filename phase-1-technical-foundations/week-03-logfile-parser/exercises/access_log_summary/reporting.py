from access_log_summary.models import LogReport


def print_sep(count: int = 10) -> None:
    print("-" * count)

def print_report(report: LogReport) -> None:
    print("Log Report:")
    print_sep()
    print(f"Total lines: {report.total_lines}")
    print(f"Valid lines: {report.valid_lines}")
    print(f"Invalid lines: {report.total_lines - report.valid_lines}")
    print_sep()
    if report.http_status_groups:
        print("HTTP-Status groups:")
        for group, count in report.http_status_groups.items():
            print(f"\t{group}xx: {count}")
        print_sep()
    if report.slowest_request is not None:
        print("Slowest request:")
        print(f"\tPath: {report.slowest_request.path}")
        print(f"\tDuration: {report.slowest_request.duration_in_ms}ms")