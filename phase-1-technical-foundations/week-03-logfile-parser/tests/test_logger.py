import logging

from src.main import main


def test_logging_invalid_line(tmp_path, caplog):
    file_path = tmp_path / "test.log"
    file_path.write_text(
        "2026-08-15 10:21:31 INFO [api] Request started\n"
        "2026-0815 10:21:33 ERROR [auth] Invalid token\n"
        "2026-08-15 10:21:35 ERROR [auth] Invalid token"
    )

    with caplog.at_level(logging.WARNING):
        exit_code = main([str(file_path)])

    assert exit_code == 0
    assert "Invalid log entry in line 2" in caplog.text