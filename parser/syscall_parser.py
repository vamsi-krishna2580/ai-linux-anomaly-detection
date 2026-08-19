import re
import csv
import sys
from pathlib import Path


PATTERN = re.compile(
    r'^\s*(?P<pid>\d+)\s+'
    r'(?P<timestamp>\d{2}:\d{2}:\d{2}\.\d+)\s+'
    r'(?P<syscall>[a-zA-Z_][a-zA-Z0-9_]*)\('
    r'.*?\)\s+=\s+(?P<result>.*)$'
)


def parse_line(line):
    match = PATTERN.match(line)

    if not match:
        return None

    data = match.groupdict()
    result = data["result"].strip()

    # A negative return value means the syscall failed
    success = 0 if result.startswith("-1") else 1

    return {
        "pid": int(data["pid"]),
        "timestamp": data["timestamp"],
        "syscall": data["syscall"],
        "result": result,
        "success": success,
    }


def parse_file(input_path, output_path):
    parsed_rows = []
    skipped = 0

    with open(input_path, "r", errors="replace") as file:
        for line in file:
            row = parse_line(line)

            if row:
                parsed_rows.append(row)
            else:
                skipped += 1

    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "pid",
                "timestamp",
                "syscall",
                "result",
                "success",
            ],
        )

        writer.writeheader()
        writer.writerows(parsed_rows)

    print(f"Input : {input_path}")
    print(f"Parsed: {len(parsed_rows)}")
    print(f"Skipped: {skipped}")
    print(f"Output: {output_path}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(
            "Usage: python parser/syscall_parser.py "
            "<input_log> <output_csv>"
        )
        sys.exit(1)

    parse_file(
        Path(sys.argv[1]),
        Path(sys.argv[2]),
    )
