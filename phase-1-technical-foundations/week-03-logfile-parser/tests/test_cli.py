import pytest

from src.main import main, parse_args


def test_parse_args_defaults():
    args = parse_args(["example.log"])

    assert args.file == "example.log"
    assert args.top == 5
    assert args.log_level == "WARNING"

def test_parse_args_custom_values():
    args = parse_args(["example.log", "--top", "3", "--log-level", "CRITICAL"])

    assert args.file == "example.log"
    assert args.top == 3
    assert args.log_level == "CRITICAL"


def test_invalid_top():
    with pytest.raises(SystemExit) as error:
        parse_args(["example.log", "--top", "A"])

    assert error.value.code == 2

def test_invalid_log_level():
    with pytest.raises(SystemExit) as error:
        parse_args(["example.log", "--log-level", "INF"])
    
    assert error.value.code == 2

def test_file_not_exists(tmp_path):
    file_path = tmp_path / "test.log"
    exit_code = main([str(file_path)])

    assert exit_code == 1

def test_empty_file(tmp_path):
    file_path = tmp_path / "test.log"
    file_path.write_text("")

    exit_code = main([str(file_path)])

    assert exit_code == 0