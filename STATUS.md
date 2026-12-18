# STATUS: Chess Blunder Tracker CLI

## What was built

A local-first Python CLI for chess players to log blunders, missed tactics, and
patterns by opening, with JSON storage and CSV export. No account, API key, or
network access required. Built for Dylan Asdale / Asdale Dynamics, LLC.

Files:
- `blunder_tracker.py` — CLI module (add/list/patterns/export), stdlib only
- `tests/test_pattern_grouping.py` — 9 tests covering pattern grouping,
  blunder/missed_tactic counts, unknown-opening fallback, JSON persistence,
  bad-date rejection, CSV export, and CLI end-to-end runs
- `conftest.py` — makes the module importable under pytest
- `README.md` — usage instructions with copy-paste commands, credits Asdale
  Dynamics, LLC
- `LICENSE` — MIT, Copyright (c) 2026 Asdale Dynamics, LLC
- `pyproject.toml` — project metadata and console script entry point
- `.gitignore` — excludes caches and data files
- `idea.md` — product idea record (VERDICT: BUILD)
- `STATUS.md` — this file

## How to run it

You only need Python 3 (3.8+). No dependencies to install.

```bash
python3 blunder_tracker.py --help

python3 blunder_tracker.py add \
  --opening "Sicilian Defense" \
  --pattern blunder \
  --description "Blundered knight on f3" \
  --moves "e4 c5 Nf3 d6 d4 cxd4 Nxd4 Nf6 Nc3 a6" \
  --result loss \
  --date 2026-12-17

python3 blunder_tracker.py add \
  --opening "Sicilian Defense" \
  --pattern missed_tactic \
  --description "Missed fork on d5" \
  --date 2026-12-18

python3 blunder_tracker.py list
python3 blunder_tracker.py patterns
python3 blunder_tracker.py export --output blunders.csv
```

Default storage file: `chess_blunders.json` in the current folder. Override with
`--data <path>`.

## Verification results

- `python3 -m pytest`: 9 passed (module-level grouping/count/persistence/export
  tests plus CLI end-to-end add/list/patterns/export, empty-patterns, and
  bad-date tests).
- End-to-end manual run: add 3 entries, list newest-first, patterns summary
  (weakest openings first), export to CSV — all produced correct output.
- Python 3.13.5; standard library only, no dependencies to install, works
  offline.
- `pyproject.toml` defines a `chess-blunder-tracker` console script entry point
  (`blunder_tracker:main`).

## Known gaps

- No opening validation (any free-text opening name is accepted).
- No edit/delete commands for existing entries.
- No PGN parsing; moves are stored as free text.
- No deduplication of repeated blunders.
- Single-user local file; no sync across devices.
- No GitHub Actions / CI workflows (intentionally omitted per project rules).
