"""CARVER mission phase CLI: execute.

Thin orchestrator — executes the mission plan, prints the deterministic
outcome with full provenance, and persists the provenance-outcome sidecar
``output/data/carver_mission.json`` through the shared bond-utilities helper.
"""

from __future__ import annotations

import json
import sys
from datetime import UTC, date, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from bond_utilities.mission_io import (  # type: ignore[import-untyped]
    record_provenance_outcome,
)

from tomorrow_never_dies import CODENAME
from tomorrow_never_dies.manuscript_variables import load_mission_config
from tomorrow_never_dies.mission import MissionProvider
from tomorrow_never_dies.scenario import SCENARIO_PARAMS, SCENARIO_SEED

_PROJECT_ROOT = Path(__file__).resolve().parent.parent
_MISSION_PATH = _PROJECT_ROOT / "output" / "data" / "carver_mission.json"


def _committed_started_at() -> str:
    """Return a deterministic timestamp from the committed manuscript date."""
    config = load_mission_config(_PROJECT_ROOT)
    paper = config.get("paper")
    value = paper.get("date") if isinstance(paper, dict) else None
    if isinstance(value, datetime):
        day = value.date()
    elif isinstance(value, date):
        day = value
    elif isinstance(value, str) and value.strip():
        day = date.fromisoformat(value.strip())
    else:
        raise ValueError(
            "config.yaml must define paper.date for the deterministic sidecar"
        )
    return datetime(day.year, day.month, day.day, tzinfo=UTC).isoformat()


def main() -> int:
    """Execute the CARVER plan, print the outcome, and persist its provenance."""
    provider = MissionProvider()
    outcome = provider.execute(provider.plan(provider.brief()))
    record_provenance_outcome(
        mission_id="carver",
        seed=SCENARIO_SEED,
        version=outcome.provenance.package_version,
        input_payload=SCENARIO_PARAMS,
        outcome=dict(outcome.results),
        path=_MISSION_PATH,
        codename=CODENAME,
        started_at=_committed_started_at(),
    )
    print(f"Success: {outcome.success}")
    print("Results:")
    print(json.dumps(outcome.results, sort_keys=True, indent=2))
    provenance = outcome.provenance
    print("Provenance:")
    print(
        json.dumps(
            {
                "package_version": provenance.package_version,
                "seed": provenance.seed,
                "input_hash": provenance.input_hash,
                "wall_time_s": provenance.wall_time_s,
            },
            sort_keys=True,
            indent=2,
        )
    )
    print(f"Wrote {_MISSION_PATH}")
    return 0 if outcome.success else 1


if __name__ == "__main__":
    sys.exit(main())
