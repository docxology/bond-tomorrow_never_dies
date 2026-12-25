"""Status-document consistency checks — issue #22.

The generated counts table is the evidence for the TODO header, and the
project skill is the agent entry point. These tests keep both from drifting.
"""

from __future__ import annotations

import re
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
TDO_PATH = PROJECT_ROOT / "TODO.md"
COUNTS_PATH = PROJECT_ROOT / "docs" / "_generated" / "COUNTS.md"
SKILL_PATH = PROJECT_ROOT / ".agents" / "skills" / "tomorrow-never-dies" / "SKILL.md"

CLOSED_ITEMS = (
    "C1",
    "C2",
    "C3",
    "V1",
    "V2",
    "V3",
    "V4",
    "D1",
    "D2",
    "E2",
    "E3",
    "R1",
    "R2",
    "R3",
    "R4",
    "R5",
)


def _open_work() -> str:
    text = TDO_PATH.read_text(encoding="utf-8")
    _, rest = text.split("## Open work\n", 1)
    return rest.split("\n## ", 1)[0]


def test_todo_header_matches_generated_counts() -> None:
    """The TODO header must quote the live generated-counts table."""
    counts = COUNTS_PATH.read_text(encoding="utf-8")
    header = " ".join(
        TDO_PATH.read_text(encoding="utf-8").split("## Recently closed", 1)[0].split()
    )

    passing = re.search(r"\| Passing tests \| (\d+) \|", counts)
    coverage = re.search(
        r"\| Coverage \(line \+ branch, `src/`\) \| ([\d.]+)% \|", counts
    )
    totals = re.search(r"\| Statements / branches measured \| (\d+) / (\d+) \|", counts)
    measured = re.search(r"Measured (\d{4}-\d{2}-\d{2}) on Python ([\d.]+)", counts)
    assert passing and coverage and totals and measured

    assert f"{passing.group(1)} passed" in header
    assert f"{coverage.group(1)}% line+branch" in header
    assert f"{totals.group(1)} statements / {totals.group(2)} branches" in header
    assert f"re-measured {measured.group(1)} (Python {measured.group(2)}" in header


def test_open_work_contains_no_closed_items() -> None:
    """Closed backlog entries belong in the dated history, not Open work."""
    open_work = _open_work()
    for item in CLOSED_ITEMS:
        assert f"**{item} " not in open_work, item


def test_skill_lists_all_pure_domain_modules_and_no_removed_now_api() -> None:
    skill = SKILL_PATH.read_text(encoding="utf-8")
    assert "now=" not in skill
    for module in (
        "media_manipulation.py",
        "narrative_control.py",
        "stealth_detection.py",
        "radar_waveform.py",
        "gps_denial.py",
        "gnss_integrity.py",
    ):
        assert module in skill, module
