from collections import Counter
from datetime import datetime

from src.models import LogReport
from src.pipeline import iter_parsed_lines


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
            first_error = datetime.max,
            last_error = datetime.min
        )

    timestamps = ["2026-11-21 10:21:33", "2026-11-21 10:21:36", "2026-11-21 10:21:52", "2026-11-21 10:22:33", "2026-11-21 10:22:31", ]
    levels = ["ERROR", "WARNING", "ERROR", "INFO", "INVALID"]
    components = ["[auth]", "[auth]", "[db]", "[api]", "[db]"]
    messages = ["Invalid token", "Invalid log entry", "Invalid token", "Request started", "Connection slow"]

    lines = []

    for x in range(5):
        lines.append(f"{timestamps[x]} {levels[x]} {components[x]} {messages[x]}")
        if x < 4:
            lines.append("\n")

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