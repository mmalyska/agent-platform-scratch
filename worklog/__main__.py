"""Command line: python3 -m worklog total FILE"""

import argparse

from worklog.duration import format_duration
from worklog.entries import for_project, parse_lines, total


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="worklog")
    commands = parser.add_subparsers(dest="command", required=True)
    total_command = commands.add_parser("total", help="print the time of all entries")
    total_command.add_argument("file")
    total_command.add_argument("--project", help="count only this project (exact name)")
    arguments = parser.parse_args(argv)

    with open(arguments.file, encoding="utf-8") as file:
        entries = parse_lines(file)
    if arguments.project is not None:
        entries = for_project(entries, arguments.project)
    print(format_duration(total(entries)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
