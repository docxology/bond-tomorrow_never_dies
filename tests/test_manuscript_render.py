"""Manuscript render smoke tests — issue #18.

These bind the documented Pandoc + pandoc-crossref recipe and the relative
figure links from both source (`docs/manuscript/`) and hydrated
(`output/manuscript/`) trees. The Pandoc smoke check is skipped only when the
two binaries are unavailable on the host; the link and recipe checks always
run.
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MANUSCRIPT_DIR = PROJECT_ROOT / "docs" / "manuscript"
HYDRATED_DIR = PROJECT_ROOT / "output" / "manuscript"
GENERATOR = PROJECT_ROOT / "scripts" / "z_generate_manuscript_variables.py"

EXPECTED_FIGURES = {
    "disinformation_propagation.png",
    "narrative_control.png",
    "stealth_detection.png",
    "waveform_pulse_compression.png",
    "gps_denial.png",
    "raim_detection.png",
}

EXPECTED_LABELS = {
    "fig:disinformation",
    "fig:narrative",
    "fig:stealth",
    "fig:waveform",
    "fig:gps",
    "fig:raim",
}

_IMAGE_RE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
_PANDOC_AVAILABLE = (
    shutil.which("pandoc") is not None and shutil.which("pandoc-crossref") is not None
)


def _regenerate() -> None:
    result = subprocess.run(
        [sys.executable, str(GENERATOR)],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
        timeout=600,
        check=False,
    )
    assert result.returncode == 0, result.stderr


def _assert_image_targets_resolve(root: Path) -> None:
    targets: list[str] = []
    for section in sorted(root.glob("[0-9]*.md")):
        for target in _IMAGE_RE.findall(section.read_text(encoding="utf-8")):
            targets.append(target)
            assert (root / target).resolve().is_file(), f"{section.name}: {target}"
    assert {Path(target).name for target in targets} == EXPECTED_FIGURES


def test_documented_render_uses_crossref_before_citeproc() -> None:
    """The documented recipe must pass pandoc-crossref before citeproc."""
    readme = (MANUSCRIPT_DIR / "README.md").read_text(encoding="utf-8")
    assert "--filter pandoc-crossref" in readme
    assert readme.index("--filter pandoc-crossref") < readme.index("--citeproc")


def test_figure_links_resolve_from_source_and_hydrated_manuscript() -> None:
    _assert_image_targets_resolve(MANUSCRIPT_DIR)
    _regenerate()
    _assert_image_targets_resolve(HYDRATED_DIR)


@pytest.mark.skipif(
    not _PANDOC_AVAILABLE,
    reason="pandoc and pandoc-crossref are required for the render smoke check",
)
def test_manuscript_renders_cleanly_from_both_locations() -> None:
    _regenerate()
    for directory, metadata, bibliography in (
        (MANUSCRIPT_DIR, "config.yaml", "references.bib"),
        (
            HYDRATED_DIR,
            "../../docs/manuscript/config.yaml",
            "../../docs/manuscript/references.bib",
        ),
    ):
        result = subprocess.run(
            [
                "pandoc",
                "--standalone",
                "--fail-if-warnings",
                "--filter",
                "pandoc-crossref",
                "--metadata-file",
                metadata,
                "--citeproc",
                f"--bibliography={bibliography}",
                *sorted(path.name for path in directory.glob("[0-9][0-9]_*.md")),
                "-t",
                "latex",
            ],
            cwd=directory,
            capture_output=True,
            text=True,
            timeout=120,
            check=False,
        )
        assert result.returncode == 0, result.stderr
        latex = result.stdout
        assert "@fig:" not in latex
        refs = set(re.findall(r"\\ref\{(fig:[^}]+)\}", latex))
        labels = set(re.findall(r"\\label\{(fig:[^}]+)\}", latex))
        assert refs == labels == EXPECTED_LABELS
        images = re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]*)\}", latex, re.S)
        assert {Path(image.strip()).name for image in images} == EXPECTED_FIGURES
        for image in images:
            assert (directory / image.strip()).resolve().is_file(), image
