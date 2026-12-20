"""Command line: python3 -m worklog total FILE, python3 -m worklog days FILE"""

import argparse

from worklog.duration import format_duration
from worklog.entries import parse_lines, total, totals_per_day


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="worklog")
    commands = parser.add_subparsers(dest="command", required=True)
    total_command = commands.add_parser("total", help="print the time of all entries")
    total_command.add_argument("file")
    days_command = commands.add_parser("days", help="print the time of each day")
    days_command.add_argument("file")
    arguments = parser.parse_args(argv)

    with open(arguments.file, encoding="utf-8") as file:
        entries = parse_lines(file)
    if arguments.command == "days":
        for day, minutes in totals_per_day(entries).items():
            print(f"{day.isoformat()} {format_duration(minutes)}")
        return 0
    print(format_duration(total(entries)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
