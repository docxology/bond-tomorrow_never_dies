"""CARVER manuscript variable hydration + figure rendering.

Thin orchestrator: computes the ``{{TOKEN}}`` map from
``manuscript/config.yaml`` and the real domain modules, writes it to
``output/data/manuscript_variables.json``, renders the concept figures under
``output/figures/``, and writes the resolved manuscript tree to
``output/manuscript/``. Fails loudly when any ``{{TOKEN}}`` in a numbered
prose section remains unresolved. Use --write-snapshot to refresh the
committed copies or --check-snapshot to compare them without writing.

Strict by design: there is no draft mode — every token in the prose sections
must resolve, because the metrics are computed, not hand-authored.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from _docxology_standard.manuscript import rebase_section_links

from tomorrow_never_dies.figures import render_figures
from tomorrow_never_dies.manuscript_variables import generate_variables

_TOKEN_RE = re.compile(r"\{\{\s*([A-Za-z0-9_]+)\s*\}\}")


def main() -> int:
    """Hydrate manuscript variables, render figures, resolve the prose tree."""
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--write-snapshot", action="store_true", help="refresh the tracked sections"
    )
    mode.add_argument(
        "--check-snapshot",
        action="store_true",
        help="check the snapshot without writing",
    )
    args = parser.parse_args()
    project_root = Path(__file__).resolve().parent.parent
    variables = generate_variables(project_root)
    manuscript_dir = project_root / "docs" / "manuscript"
    sections: dict[str, str] = {}
    unresolved: list[str] = []
    for section in sorted(manuscript_dir.glob("[0-9]*.md")):
        text = section.read_text(encoding="utf-8")
        resolved = _TOKEN_RE.sub(lambda m: variables.get(m.group(1), m.group(0)), text)
        sections[section.name] = resolved
        leftovers = sorted(set(_TOKEN_RE.findall(resolved)))
        if leftovers:
            unresolved.append(f"{section.name}: {leftovers}")

    if not sections:
        print("No numbered manuscript sections found", file=sys.stderr)
        return 1
    if unresolved:
        print("UNRESOLVED TOKENS:")
        for entry in unresolved:
            print(f"  {entry}")
        return 1

    snapshot = manuscript_dir / "resolved"
    if args.check_snapshot:
        expected = {
            name: rebase_section_links(text, manuscript_dir, snapshot).encode("utf-8")
            for name, text in sections.items()
        }
        actual = {p.name: p.read_bytes() for p in snapshot.glob("[0-9]*.md")}
        stale = [
            name
            for name in sorted(expected.keys() | actual.keys())
            if expected.get(name) != actual.get(name)
        ]
        if stale:
            print(f"Stale snapshot sections: {', '.join(stale)}", file=sys.stderr)
            return 1
        print(f"Verified {len(expected)} snapshot sections")
        return 0

    data_dir = project_root / "output" / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    variables_path = data_dir / "manuscript_variables.json"
    variables_path.write_text(
        json.dumps(variables, sort_keys=True, indent=2) + "\n", encoding="utf-8"
    )
    figures = render_figures(project_root)
    resolved_dir = project_root / "output" / "manuscript"
    destinations = [resolved_dir]
    if args.write_snapshot:
        destinations.append(snapshot)
    for directory in destinations:
        directory.mkdir(parents=True, exist_ok=True)
        for name, text in sections.items():
            rebased = rebase_section_links(text, manuscript_dir, directory)
            (directory / name).write_text(rebased, encoding="utf-8", newline="\n")

    print(f"wrote {variables_path}")
    for directory in destinations:
        print(f"resolved {len(sections)} prose sections -> {directory}")
    for name, path in sorted(figures.items()):
        print(f"figure {name}: {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
