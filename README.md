# Chess Blunder Tracker CLI

A local-first command line tool for chess players to log blunders, missed
tactics, and patterns by opening. Entries are stored in a local JSON file and
can be exported to CSV. No account, API key, or network access required.

Built by Dylan Asdale for **Asdale Dynamics, LLC** (Indiana). Part of the LLC's
open-source tools for practical, beginner-friendly software.

## Usage

Run with Python 3 (no dependencies to install):

```bash
# Clone or download this folder, then run:
python3 blunder_tracker.py --help
```

Log a blunder:

```bash
python3 blunder_tracker.py add \
  --opening "Sicilian Defense" \
  --pattern blunder \
  --description "Blundered knight on f3" \
  --moves "e4 c5 Nf3 d6 d4 cxd4 Nxd4 Nf6 Nc3 a6" \
  --result loss \
  --date 2026-12-17
```

Log a missed tactic:

```bash
python3 blunder_tracker.py add \
  --opening "Sicilian Defense" \
  --pattern missed_tactic \
  --description "Missed fork on d5" \
  --date 2026-12-18
```

List all logged entries (newest first):

```bash
python3 blunder_tracker.py list
```

Group entries by opening and see your weakest patterns:

```bash
python3 blunder_tracker.py patterns
```

Export everything to CSV:

```bash
python3 blunder_tracker.py export --output blunders.csv
```

Use a different storage file:

```bash
python3 blunder_tracker.py --data /path/to/my_blunders.json add \
  --opening "Queen's Gambit" --pattern blunder --description "Hung a pawn"
```

## Commands

| Command | Purpose |
|---------|---------|
| `add` | Log a new blunder or missed tactic |
| `list` | List all entries, newest first |
| `patterns` | Group entries by opening with counts |
| `export` | Write all entries to a CSV file |

### `add` options

`--opening` (required), `--pattern` (required: `blunder` or `missed_tactic`),
`--description` (required), `--moves`, `--result`, `--date` (YYYY-MM-DD,
defaults to today).

### `export` options

`--output` (required): path for the generated CSV file.

### `--data` option

Available on every command; defaults to `chess_blunders.json` in the current
folder.

## How it works

- Entries are appended to a local JSON file (`chess_blunders.json` by default).
- Each entry gets an id, date, opening, pattern type, description, moves, and result.
- `patterns` groups entries by opening and counts blunders vs. missed tactics,
  so you can see which openings cost you the most points.
- `export` writes all entries to CSV with columns:
  `id, date, opening, pattern, description, moves, result`.
- Everything stays on your machine. No cloud, no registration, no keys.

## Tests

Run the test suite offline with pytest:

```bash
python3 -m pytest
```

Tests cover pattern grouping by opening, blunder/missed-tactic counts, JSON
persistence, bad-date rejection, and CSV export.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.

## About

Dylan Asdale is a registered nurse turned AI author and founder of Asdale
Dynamics, LLC. He writes beginner-friendly AI manuals and builds practical
local-first tools. Learn more at dylanasdale.github.io.
