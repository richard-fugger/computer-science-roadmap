import argparse
import logging
from collections import Counter
from pathlib import Path

from src.models import LogReport
from src.pipeline import iter_parsed_lines
from src.reporting import print_report

logger = logging.getLogger(__name__)

def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("file", help="File path of the file to be analyzed")
    parser.add_argument("--top", type=int, default=5, help="Determines the number of the most frequent error messages displayed")
    parser.add_argument("--log-level", choices=["DEBUG", "INFO", "WARNING", "CRITICAL", "ERROR"], default="WARNING", help="Determines the log level at which logs should be captured")
    return parser.parse_args(argv)

def is_valid_log_file_path(path: Path) -> tuple[bool, str | None]:
    if not path.exists():
        logger.error("File path does not exist")
        return False, "File path does not exist."
    if not path.is_file():
        logger.error("Path is no file.")
        return False, "Path does not point to a file."
    if path.suffix != ".log":
        logger.error("File extension is not log: %s", path.suffix)
        return False, f"File extension is not .log: {path.suffix}"
    logger.info("File path is valid.")
    return True, None

def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)

    logging.basicConfig(
        level = args.log_level,
        format="%(levelname)s - %(name)s - %(message)s"
    )
    logger.info("Program execution started.")
    
    valid, message = is_valid_log_file_path(Path(args.file))
    if not valid:
        print(message)
        return 1

    if args.top < 1:
        logger.error("CLI argument --top is smaller than 1: %s", args.top)
        print("--top must be greater than 0.")
        return 3

    report = LogReport(
        path = Path(args.file).resolve(),
        total_lines = 0,
        valid_lines = 0,
        by_level = Counter(),
        by_component = Counter(),
        error_messages = Counter(),
        first_error = None,
        last_error = None
    )

    try:
        for line_number, parsed_line in iter_parsed_lines(report.path):
            report.update_report(parsed_line, line_number)

    except FileNotFoundError as error:
        logger.error(error)
        print(f"File not found: {report.path}")
        return 4
    except PermissionError as error:
        logger.error(error)
        print(f"Permission to access file was denied: {report.path}")
        return 5
    except UnicodeDecodeError as error:
            logger.error(error)
            print(f"An encoding error occured while accessing the file: {report.path}")
            return 6
    except OSError as error:
        logger.error(error)
        print(f"An error occured while accessing the file: {report.path}")
        return 7

    else:
        logger.info("File analyzed successfully.")
        print_report(report, args.top)
        return 0


if __name__ == "__main__":
    raise SystemExit(main())