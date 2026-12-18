# Chess Blunder Tracker CLI

A friendly, local-first command line tool for chess players who want to stop
repeating the same mistakes. Log your blunders and missed tactics, group them
by opening, and export them to CSV — all on your own computer, with no account,
no API key, and no internet required.

Built by Dylan Asdale for **Asdale Dynamics, LLC** (Indiana). Part of the
LLC's open-source tools for practical, beginner-friendly software.

## The problem it solves

You lose a game to a blunder in the opening, tell yourself you'll review it
later, and then forget exactly what went wrong. A week later you play the same
opening and make the same mistake. This tracker gives you one small place to
write down each blunder and missed tactic, tag it by opening, and see which
openings are costing you the most points — so you can study the right things.

## Usage

You only need Python 3. There's nothing to install.

```bash
python3 blunder_tracker.py --help
```

### Log a blunder

```bash
python3 blunder_tracker.py add \
  --opening "Sicilian Defense" \
  --pattern blunder \
  --description "Blundered my knight on f3 and lost it for nothing" \
  --moves "e4 c5 Nf3 d6 d4 cxd4 Nxd4 Nf6 Nc3 a6" \
  --result loss \
  --date 2026-12-17
```

### Log a missed tactic

```bash
python3 blunder_tracker.py add \
  --opening "Sicilian Defense" \
  --pattern missed_tactic \
  --description "Missed a fork on d5 that would have won a piece" \
  --date 2026-12-18
```

### See all your entries (newest first)

```bash
python3 blunder_tracker.py list
```

### Group by opening and spot your weakest patterns

```bash
python3 blunder_tracker.py patterns
```

### Export to CSV (for spreadsheets, chess coaches, or your own records)

```bash
python3 blunder_tracker.py export --output blunders.csv
```

### Use a different storage file

```bash
python3 blunder_tracker.py --data /path/to/my_blunders.json add \
  --opening "Queen's Gambit" --pattern blunder --description "Hung a pawn on c4"
```

## Commands

| Command | What it does |
|---------|--------------|
| `add` | Log a new blunder or missed tactic |
| `list` | Show every entry, newest first |
| `patterns` | Group entries by opening with blunder/tactic counts |
| `export` | Write all entries to a CSV file |

### `add` options

`--opening` (required) — the opening name, e.g. "Sicilian Defense".

`--pattern` (required) — either `blunder` or `missed_tactic`.

`--description` (required) — what went wrong, in your own words.

`--moves` (optional) — the move sequence (SAN or UCI).

`--result` (optional) — the game result, e.g. "loss" or "draw".

`--date` (optional) — date in `YYYY-MM-DD` format. Defaults to today.

### `export` options

`--output` (required) — path for the generated CSV file.

### `--data` option

Works on every command. Points to your JSON storage file, which defaults to
`chess_blunders.json` in the current folder.

## How it works

- Every entry is saved to a local JSON file (`chess_blunders.json` by default).
- Each entry gets an id, date, opening, pattern type, description, moves, and result.
- `patterns` groups everything by opening and counts blunders versus missed
  tactics, so your weakest openings show up first.
- `export` writes all entries to CSV with columns:
  `id, date, opening, pattern, description, moves, result`.
- Everything stays on your machine. No cloud, no registration, no keys.

## Tests

Run the test suite offline with pytest:

```bash
python3 -m pytest
```

Tests cover grouping entries by opening, counting blunders versus missed
tactics, saving and loading JSON, rejecting bad dates, exporting to CSV, and
running the commands end to end through the CLI.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.

## About

Dylan Asdale is a registered nurse turned AI author and founder of Asdale
Dynamics, LLC. He writes beginner-friendly AI manuals and builds practical,
local-first tools. Learn more at dylanasdale.github.io.
