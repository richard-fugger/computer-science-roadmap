from access_log_summary.main import main


def test_empty_file_returns_correct_report_values(tmp_path, capsys):
    path = tmp_path / "empty.log"
    path.write_text("", encoding="utf-8")

    code = main([str(path)])
    output = capsys.readouterr().out

    assert code == 0
    assert "Total lines: 0" in output
    assert "Valid lines: 0" in output
    assert "Invalid lines: 0" in output
    assert "HTTP-Status groups:" not in output
    assert "Slowest request" not in output


def test_missing_file_returns_exit_code_greater_than_zero(tmp_path):
    path = tmp_path / "sample.log"

    code = main([str(path)])

    assert code > 0