"""Command line: python3 -m worklog total FILE"""

import argparse

from worklog.duration import format_duration
from worklog.entries import parse_lines, projects, total


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="worklog")
    commands = parser.add_subparsers(dest="command", required=True)
    total_command = commands.add_parser("total", help="print the time of all entries")
    total_command.add_argument("file")
    projects_command = commands.add_parser("projects", help="print the name of each project once")
    projects_command.add_argument("file")
    arguments = parser.parse_args(argv)

    with open(arguments.file, encoding="utf-8") as file:
        entries = parse_lines(file)
    if arguments.command == "projects":
        for name in projects(entries):
            print(name)
        return 0
    print(format_duration(total(entries)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
