from collections import Counter

from src.models import LogReport
from src.pipeline import iter_parsed_lines


def generate_logs(
        *,
        timestamps: list[str],
        levels: list[str],
        components: list[str],
        messages: list[str]
) -> list[str]:
    lines = []
    
    for x in range(len(timestamps)):
        lines.append(f"{timestamps[x]} {levels[x]} {components[x]} {messages[x]}")
        if x < len(timestamps) - 1:
            lines.append("\n")

    return lines
    

def test_correct_report_model_data(tmp_path):
    # Arrange
    file_path = tmp_path / "test.log"

    report = LogReport(
            path = file_path,
            total_lines = 0,
            valid_lines = 0,
            by_level = Counter(),
            by_component = Counter(),
            error_messages = Counter(),
            first_error = None,
            last_error = None
        )

    timestamps = ["2026-11-21 10:21:33", "2026-11-21 10:21:36", "2026-11-21 10:21:52", "2026-11-21 10:22:33", "2026-11-21 10:22:31", ]
    levels = ["ERROR", "WARNING", "ERROR", "INFO", "INVALID"]
    components = ["[auth]", "[auth]", "[db]", "[api]", "[db]"]
    messages = ["Invalid token", "Invalid log entry", "Invalid token", "Request started", "Connection slow"]

    lines = generate_logs(
        timestamps = timestamps,
        levels = levels,
        components = components,
        messages = messages
    )

    file_path.write_text("".join(lines), encoding="utf-8")

    # Act
    for line_number, parsed_line in iter_parsed_lines(report.path):
        report.update_report(parsed_line, line_number)

    # Assert
    assert report.total_lines == 5
    assert report.valid_lines == 4

    assert report.by_level["DEBUG"] == 0
    assert report.by_level["INFO"] == 1
    assert report.by_level["WARNING"] == 1
    assert report.by_level["CRITICAL"] == 0
    assert report.by_level["ERROR"] == 2

    assert report.by_component["[api]"] == 1
    assert report.by_component["[auth]"] == 2
    assert report.by_component["[db]"] == 1

    assert report.error_messages[messages[0]] == 2
    assert report.error_messages[messages[1]] == 0
    assert report.error_messages[messages[3]] == 0
    assert report.error_messages[messages[4]] == 0

def test_no_error_logs_results_first_and_last_error_none(tmp_path):
    file_path = tmp_path / "test.log"
    
    report = LogReport(
            path = file_path,
            total_lines = 0,
            valid_lines = 0,
            by_level = Counter(),
            by_component = Counter(),
            error_messages = Counter(),
            first_error = None,
            last_error = None
        )
    
    timestamps = ["2026-11-21 10:21:33", "2026-11-21 10:21:36", "2026-11-21 10:21:52", "2026-11-21 10:22:33", "2026-11-21 10:22:31", ]
    levels = ["INFO", "WARNING", "DEBUG", "INFO", "DEBUG"]
    components = ["[auth]", "[auth]", "[db]", "[api]", "[db]"]
    messages = ["Invalid token", "Invalid log entry", "Invalid token", "Request started", "Connection slow"]
    
    lines = generate_logs(
        timestamps = timestamps,
        levels = levels,
        components = components,
        messages = messages
    )
    
    file_path.write_text("".join(lines), encoding="utf-8")

    for line_number, parsed_line in iter_parsed_lines(report.path):
        report.update_report(parsed_line, line_number)

    assert report.first_error == None
    assert report.last_error == None
