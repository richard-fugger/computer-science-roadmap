import argparse
import random
from datetime import datetime, timedelta
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("output_directory")
    parser.add_argument("--log-lines", type=int, default=100)
    args = parser.parse_args()

    if args.log_lines < 5:
        print("--log-lines must be greater than 4.")
        return

    if args.log_lines > 10_000_000:
        print("--log-lines must be smaller than 10 000 000")
        return


    debug_messages = [
        "DEBUG [auth] Validating access token",
        "DEBUG [api] Parsing request parameters",
        "DEBUG [db] Executing user lookup query",
        "DEBUG [cache] Checking cache for existing entry",
        "DEBUG [auth] Loading user session",
        "DEBUG [api] Preparing response payload",
    ]

    info_messages = [
        "INFO [auth] User logged in successfully",
        "INFO [api] Request completed successfully",
        "INFO [db] Database connection established",
        "INFO [server] Server started successfully",
        "INFO [auth] User logged out",
        "INFO [cache] Cache entry updated",
    ]

    warning_messages = [
        "WARNING [auth] Multiple failed login attempts detected",
        "WARNING [api] Request processing time exceeded threshold",
        "WARNING [db] Database query execution is slow",
        "WARNING [cache] Cache entry is outdated",
        "WARNING [server] High memory usage detected",
        "WARNING [auth] Access token will expire soon",
    ]

    critical_messages = [
        "CRITICAL [db] Primary database is unavailable",
        "CRITICAL [server] Server shutting down unexpectedly",
        "CRITICAL [auth] Authentication service is unavailable",
        "CRITICAL [system] Critical memory exhaustion detected",
        "CRITICAL [db] Database corruption detected",
        "CRITICAL [server] All application workers have crashed",
    ]

    error_messages = [
        "ERROR [auth] Invalid access token",
        "ERROR [api] Failed to process request",
        "ERROR [db] Database connection failed",
        "ERROR [server] Failed to load configuration file",
        "ERROR [auth] User authentication failed",
        "ERROR [cache] Failed to update cache entry",
    ]

    invalid_messages = [
        "CRITICAL Primary database is unavailable",
        "ERROR [cache] ",
        "[server] High memory usage detected",
        "INFO  [server] Server started successfully",
        "CRITICAL [] All application workers have crashed",
    ]

    invalid_timestamps = [
        "2026-11-2210:20:30",
        "2026-22 10:20:30",
        "2026-11-22 10:20",
        "2026-11-22 10:20:3",
        "11-22 10:20:30",
    ]

    all_messages = debug_messages + info_messages + warning_messages + critical_messages + error_messages + invalid_messages
    timestamp = datetime(2026, 11, 22, 21, 1, 0)
    timestamp_additions = (range(51))
    now = datetime.now().strftime("%Y-%m-%d-%H-%M-%S")
    output_path = Path(args.output_directory) / f"{now}_generated_entries.log"
    invalid_timestamp_indicators = (range(101))
    try:
        with open(output_path, "w", encoding="utf-8") as file:
            for x in range(args.log_lines):
                random_timestamp_indicator = random.choice(invalid_timestamp_indicators)

                if random_timestamp_indicator <= 90:
                    random_second_addition = random.choice(timestamp_additions)
                    timestamp += timedelta(seconds=random_second_addition)
                    timestamp_str = timestamp.strftime("%Y-%m-%d %H:%M:%S")
                else:
                    timestamp_str = random.choice(invalid_timestamps)

                random_message = random.choice(all_messages)   

                file.write(f"{timestamp_str} {random_message}")
                if x < args.log_lines - 1:
                    file.write("\n")

    except PermissionError as error:
        print(error)
        return
    except OSError as error:
        print(error)
        return


if __name__ == "__main__":
    main()