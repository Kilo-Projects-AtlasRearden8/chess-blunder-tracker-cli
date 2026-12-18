"""Tests for the chess blunder tracker, focused on pattern grouping."""

import csv
import json
import os
import tempfile

import blunder_tracker


def _write_entries(path, entries):
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(entries, handle)


def test_group_by_opening_collects_all_entries():
    entries = [
        {"id": 1, "date": "2026-12-01", "opening": "Sicilian Defense",
         "pattern": "blunder", "description": "lost knight"},
        {"id": 2, "date": "2026-12-02", "opening": "Sicilian Defense",
         "pattern": "missed_tactic", "description": "missed fork"},
        {"id": 3, "date": "2026-12-03", "opening": "Queen's Gambit",
         "pattern": "blunder", "description": "hanging pawn"},
    ]
    groups = blunder_tracker.group_by_opening(entries)
    assert set(groups) == {"Sicilian Defense", "Queen's Gambit"}
    assert len(groups["Sicilian Defense"]) == 2
    assert len(groups["Queen's Gambit"]) == 1


def test_pattern_summary_counts_types():
    entries = [
        {"id": 1, "date": "2026-12-01", "opening": "Sicilian Defense",
         "pattern": "blunder", "description": "a"},
        {"id": 2, "date": "2026-12-02", "opening": "Sicilian Defense",
         "pattern": "blunder", "description": "b"},
        {"id": 3, "date": "2026-12-03", "opening": "Sicilian Defense",
         "pattern": "missed_tactic", "description": "c"},
    ]
    groups = blunder_tracker.group_by_opening(entries)
    lines = blunder_tracker.pattern_summary(groups)
    assert lines == ["Sicilian Defense: 3 entry(ies) (2 blunder(s), 1 missed tactic(s))"]


def test_group_by_opening_unknown_for_missing_opening():
    entries = [{"id": 1, "date": "2026-12-01", "pattern": "blunder", "description": "a"}]
    groups = blunder_tracker.group_by_opening(entries)
    assert groups == {"Unknown": entries}


def test_add_and_list_persist_to_json(tmp_path):
    data_file = os.path.join(tmp_path, "blunders.json")
    blunder_tracker.add_entry(
        data_file, "Sicilian Defense", "blunder", "blundered a knight",
        moves="e4 c5 Nf3", result="loss", date_str="2026-12-01",
    )
    blunder_tracker.add_entry(
        data_file, "Queen's Gambit", "missed_tactic", "missed a fork",
        date_str="2026-12-02",
    )
    entries = blunder_tracker.list_entries(data_file)
    assert len(entries) == 2
    assert entries[0]["id"] == 2  # newest first
    assert entries[0]["opening"] == "Queen's Gambit"
    assert entries[1]["id"] == 1

    with open(data_file, encoding="utf-8") as handle:
        stored = json.load(handle)
    assert len(stored) == 2


def test_add_rejects_bad_date(tmp_path):
    data_file = os.path.join(tmp_path, "blunders.json")
    try:
        blunder_tracker.add_entry(
            data_file, "Sicilian Defense", "blunder", "x", date_str="not-a-date",
        )
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError for bad date")


def test_export_csv_writes_header_and_rows(tmp_path):
    data_file = os.path.join(tmp_path, "blunders.json")
    output_file = os.path.join(tmp_path, "out.csv")
    blunder_tracker.add_entry(
        data_file, "Sicilian Defense", "blunder", "blundered a knight",
        moves="e4 c5", result="loss", date_str="2026-12-01",
    )
    blunder_tracker.export_csv(blunder_tracker.list_entries(data_file), output_file)

    with open(output_file, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
    assert len(rows) == 1
    assert rows[0]["opening"] == "Sicilian Defense"
    assert rows[0]["pattern"] == "blunder"
    assert rows[0]["moves"] == "e4 c5"
    assert reader.fieldnames == ["id", "date", "opening", "pattern",
                                 "description", "moves", "result"]
