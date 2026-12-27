import sys
import json
from pathlib import Path


def percent_errors(total, errors):
    if total < 0 or errors < 0 or errors > total:
        raise ValueError("Invalid counts")

    if total == 0:
        return 0.0

    return round((errors / total) * 100, 2)


def summarize_log(file_path):
    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError(f"Log file not found: {file_path}")

    counts = {
        "INFO": 0,
        "WARNING": 0,
        "ERROR": 0
    }

    lines = path.read_text().splitlines()

    for line in lines:
        for level in counts:
            if line.startswith(level + " "):
                counts[level] += 1
                break

    total = len(lines)
    errors = counts["ERROR"]

    return {
        **counts,
        "total_entries": total,
        "error_rate_percent": percent_errors(total, errors)
    }


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python foundation_log_summary.py <logfile>")
        sys.exit(1)

    try:
        result = summarize_log(sys.argv[1])
        print(json.dumps(result, indent=4))
    except (FileNotFoundError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)
