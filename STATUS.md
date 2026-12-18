# STATUS: Chess Blunder Tracker CLI

## What was built

A local-first Python CLI for chess players to log blunders, missed tactics, and
patterns by opening, with JSON storage and CSV export. No account, API key, or
network access required. Built for Dylan Asdale / Asdale Dynamics, LLC.

Files:
- `blunder_tracker.py` — CLI module (add/list/patterns/export)
- `tests/test_pattern_grouping.py` — tests for pattern grouping and persistence
- `conftest.py` — makes the package importable under pytest
- `README.md` — usage instructions with copy-paste commands
- `LICENSE` — MIT, Copyright (c) 2026 Asdale Dynamics, LLC
- `pyproject.toml` — project metadata
- `.gitignore` — excludes caches and data files
- `idea.md` — product idea record (VERDICT: BUILD)
- `STATUS.md` — this file

## How to run it

```bash
python3 blunder_tracker.py --help

python3 blunder_tracker.py add \
  --opening "Sicilian Defense" \
  --pattern blunder \
  --description "Blundered knight on f3" \
  --date 2026-12-17

python3 blunder_tracker.py list
python3 blunder_tracker.py patterns
python3 blunder_tracker.py export --output blunders.csv
```

Default storage file: `chess_blunders.json` in the current folder. Override with
`--data <path>`.

## Verification results

- `python3 -m pytest`: 6 passed (pattern grouping by opening, blunder vs.
  missed_tactic counts, unknown-opening fallback, JSON persistence, bad-date
  rejection, CSV export header and rows).
- End-to-end manual run: add 3 entries, list (newest first), patterns summary,
  export to CSV — all produced correct output.
- Python 3.13.5; standard library only, no dependencies to install.

## Known gaps

- No opening validation (any free-text opening name is accepted).
- No edit/delete commands for existing entries.
- No PGN parsing; moves are stored as free text.
- No deduplication of repeated blunders.
- Single-user local file; no sync across devices.
