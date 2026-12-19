"""Command line: python3 -m worklog total FILE"""

import argparse

from worklog.duration import format_duration
from worklog.entries import longest, parse_lines, total


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="worklog")
    commands = parser.add_subparsers(dest="command", required=True)
    total_command = commands.add_parser("total", help="print the time of all entries")
    total_command.add_argument("file")
    longest_command = commands.add_parser("longest", help="print the longest entry")
    longest_command.add_argument("file")
    arguments = parser.parse_args(argv)

    with open(arguments.file, encoding="utf-8") as file:
        entries = parse_lines(file)
    if arguments.command == "longest":
        entry = longest(entries)
        print(f"{entry.day.isoformat()} {entry.project} {format_duration(entry.minutes)}")
        return 0
    print(format_duration(total(entries)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
