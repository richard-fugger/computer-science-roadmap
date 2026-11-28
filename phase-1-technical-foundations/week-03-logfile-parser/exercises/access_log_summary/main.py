import argparse
import logging
from collections import Counter
from pathlib import Path

from access_log_summary.models import LogReport
from access_log_summary.parser import parse_line
from access_log_summary.reader import iter_lines
from access_log_summary.reporting import print_report

logger = logging.getLogger(__name__)

def parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("file")
    return parser.parse_args(argv)

def validate_file_path(path: Path) -> tuple[bool, str | None]:
    if not path.exists():
        return False, "Path does not exist."
    if not path.is_file():
        return False, "Path is not a file."
    return True, None

def main(argv: list[str] | None = None) -> int:
    logging.basicConfig(
        level = logging.WARNING,
        format="%(levelname)s - %(name)s - %(message)s"
    )
    
    args = parse_args(argv)
    path = Path(args.file)
    valid, message = validate_file_path(path)
    if not valid:
        logger.error(message)
        return 1

    LOG_REPORT = LogReport(
        http_status_groups = Counter(),
        slowest_request = None,
    )

    try:
        for line in iter_lines(path):
            entry = parse_line(line)
            LOG_REPORT.update(entry)

    except FileNotFoundError as error:
        logger.error(error)
        return 1
    except PermissionError as error:
        logger.error(error)
        return 1
    except UnicodeDecodeError as error:
        logger.error(error)
        return 1
    except OSError as error:
        logger.error(error)
        return 1

    else:
        print_report(LOG_REPORT)
        return 0


if __name__ == "__main__":
    raise SystemExit(main())