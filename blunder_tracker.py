"""Chess blunder tracker CLI.

Local-first command line tool for chess players to log blunders, missed
tactics, and patterns by opening. Stores entries in a local JSON file and
can export them to CSV. No account, API key, or network access required.
"""

import argparse
import csv
import json
import os
import sys
from datetime import date, datetime
from pathlib import Path

PATTERN_TYPES = ("blunder", "missed_tactic")
DEFAULT_DATA_FILE = "chess_blunders.json"


def load_entries(data_file):
    """Load entries from the JSON data file. Returns an empty list if missing."""
    path = Path(data_file)
    if not path.exists():
        return []
    try:
        with path.open("r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (json.JSONDecodeError, OSError):
        return []
    if not isinstance(data, list):
        return []
    return [entry for entry in data if isinstance(entry, dict)]


def save_entries(entries, data_file):
    """Write entries to the JSON data file."""
    path = Path(data_file)
    with path.open("w", encoding="utf-8") as handle:
        json.dump(entries, handle, indent=2, ensure_ascii=False)
        handle.write("\n")


def next_id(entries):
    """Return the next unused integer id."""
    if not entries:
        return 1
    return max(int(entry.get("id", 0)) for entry in entries) + 1


def add_entry(data_file, opening, pattern, description, moves="", result="",
              date_str=None):
    """Add a new blunder/tactic entry and persist it. Returns the new entry."""
    entries = load_entries(data_file)
    if date_str is None:
        date_str = date.today().isoformat()
    # Validate the date format early so bad input fails loudly.
    datetime.strptime(date_str, "%Y-%m-%d")
    entry = {
        "id": next_id(entries),
        "date": date_str,
        "opening": opening.strip(),
        "pattern": pattern.strip(),
        "description": description.strip(),
        "moves": moves.strip(),
        "result": result.strip(),
    }
    entries.append(entry)
    save_entries(entries, data_file)
    return entry


def list_entries(data_file):
    """Return all entries sorted by date descending, then id descending."""
    entries = load_entries(data_file)
    return sorted(entries, key=lambda e: (e.get("date", ""), int(e.get("id", 0))),
                  reverse=True)


def group_by_opening(entries):
    """Group entries by opening, returning dict: opening -> list of entries."""
    groups = {}
    for entry in entries:
        groups.setdefault(entry.get("opening", "Unknown"), []).append(entry)
    return groups


def pattern_summary(groups):
    """Return summary text for grouped openings."""
    lines = []
    for opening in sorted(groups, key=lambda o: len(groups[o]), reverse=True):
        entries = groups[opening]
        blunders = sum(1 for e in entries if e.get("pattern") == "blunder")
        tactics = sum(1 for e in entries if e.get("pattern") == "missed_tactic")
        lines.append(
            f"{opening}: {len(entries)} entry(ies) "
            f"({blunders} blunder(s), {tactics} missed tactic(s))"
        )
    return lines


def export_csv(entries, output_file):
    """Write entries to a CSV file."""
    fieldnames = ["id", "date", "opening", "pattern", "description", "moves", "result"]
    with open(output_file, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for entry in entries:
            writer.writerow({field: entry.get(field, "") for field in fieldnames})


def build_parser():
    parser = argparse.ArgumentParser(
        prog="chess-blunder-tracker",
        description="Log chess blunders, missed tactics, and patterns by opening.",
    )
    parser.add_argument(
        "--data", default=DEFAULT_DATA_FILE,
        help=f"JSON storage file (default: {DEFAULT_DATA_FILE})",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Log a new blunder or missed tactic.")
    add_parser.add_argument("--opening", required=True, help="Chess opening name.")
    add_parser.add_argument(
        "--pattern", required=True, choices=PATTERN_TYPES,
        help="Pattern type: blunder or missed_tactic.",
    )
    add_parser.add_argument("--description", required=True, help="What went wrong.")
    add_parser.add_argument("--moves", default="", help="Move sequence (SAN or UCI).")
    add_parser.add_argument("--result", default="", help="Game result (e.g. loss).")
    add_parser.add_argument("--date", default=None, help="Date YYYY-MM-DD (default: today).")

    subparsers.add_parser("list", help="List all logged entries.")

    subparsers.add_parser("patterns", help="Group entries by opening and show a summary.")

    export_parser = subparsers.add_parser("export", help="Export entries to CSV.")
    export_parser.add_argument("--output", required=True, help="Output CSV path.")

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "add":
        try:
            entry = add_entry(
                data_file=args.data,
                opening=args.opening,
                pattern=args.pattern,
                description=args.description,
                moves=args.moves,
                result=args.result,
                date_str=args.date,
            )
        except ValueError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 1
        print(f"Logged entry #{entry['id']}: {entry['opening']} - {entry['pattern']}")
        return 0

    if args.command == "list":
        entries = list_entries(args.data)
        if not entries:
            print("No entries found.")
            return 0
        for entry in entries:
            print(f"#{entry['id']} {entry['date']} {entry['opening']} "
                  f"[{entry['pattern']}] {entry['description']}")
        return 0

    if args.command == "patterns":
        entries = load_entries(args.data)
        groups = group_by_opening(entries)
        if not groups:
            print("No entries found.")
            return 0
        for line in pattern_summary(groups):
            print(line)
        return 0

    if args.command == "export":
        entries = list_entries(args.data)
        export_csv(entries, args.output)
        print(f"Exported {len(entries)} entr{'y' if len(entries) == 1 else 'ies'} to {args.output}")
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
