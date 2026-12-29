"""Check the CARVER manuscript's tracked and generated link targets.

The section checks always run. The Pandoc smoke test also exercises the
source, committed snapshot and hydrated tree when both binaries are available.
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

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


def _assert_asset_targets(sections: list[Path], root: Path) -> None:
    """Resolve the actual Markdown targets from the directory of each document."""
    figures = []
    counts = []
    for section in sections:
        text = section.read_text(encoding="utf-8")
        for link in _IMAGE_RE.findall(text):
            target = (section.parent / link).resolve()
            assert target.is_file(), f"{section.name}: {link}"
            assert target.parent == root / "output" / "figures"
            figures.append(target.name)
        counts.extend(
            (section.parent / link).resolve()
            for link in re.findall(r"\]\(([^)\s]*COUNTS\.md)\)", text)
        )
    assert sorted(figures) == sorted(EXPECTED_FIGURES)
    assert counts == [root / "docs" / "_generated" / "COUNTS.md"]
    assert counts[0].is_file()


def test_documented_render_uses_crossref_before_citeproc() -> None:
    """The documented recipe must pass pandoc-crossref before citeproc."""
    readme = (MANUSCRIPT_DIR / "README.md").read_text(encoding="utf-8")
    assert "--filter pandoc-crossref" in readme
    assert readme.index("--filter pandoc-crossref") < readme.index("--citeproc")


def test_figure_links_resolve_from_source_and_hydrated_manuscript() -> None:
    _regenerate()
    config = yaml.safe_load(
        (MANUSCRIPT_DIR / "config.yaml").read_text(encoding="utf-8")
    )
    snapshot = [MANUSCRIPT_DIR / name for name in config["files"]]
    sources = sorted(MANUSCRIPT_DIR.glob("[0-9]*.md"))
    assert snapshot == [MANUSCRIPT_DIR / "resolved" / p.name for p in sources]
    _assert_asset_targets(sources, PROJECT_ROOT)
    _assert_asset_targets(snapshot, PROJECT_ROOT)
    _assert_asset_targets([HYDRATED_DIR / p.name for p in sources], PROJECT_ROOT)


def test_snapshot_refresh_check_and_combined_links(tmp_path: Path) -> None:
    """Exercise the generator in isolation so no test rewrites tracked sections."""
    scripts = tmp_path / "scripts"
    scripts.mkdir()
    generator = scripts / GENERATOR.name
    shutil.copyfile(GENERATOR, generator)
    shutil.copytree(
        GENERATOR.parent / "_docxology_standard", scripts / "_docxology_standard"
    )
    source = shutil.copytree(MANUSCRIPT_DIR, tmp_path / "docs" / "manuscript")
    counts = Path("docs/_generated/COUNTS.md")
    (tmp_path / counts.parent).mkdir()
    shutil.copyfile(PROJECT_ROOT / counts, tmp_path / counts)

    def run(*args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(generator), *args],
            cwd=tmp_path,
            env={**os.environ, "PYTHONPATH": str(PROJECT_ROOT / "src")},
            capture_output=True,
            text=True,
            timeout=600,
            check=False,
        )

    snapshot = source / "resolved"
    results = snapshot / "03_results.md"
    results.write_text("stale", encoding="utf-8")
    ordinary = run()
    assert ordinary.returncode == 0, ordinary.stderr
    assert results.read_text(encoding="utf-8") == "stale"
    stale = run("--check-snapshot")
    assert stale.returncode == 1 and results.name in stale.stderr
    assert results.read_text(encoding="utf-8") == "stale"
    refresh = run("--write-snapshot")
    assert refresh.returncode == 0, refresh.stderr
    verified = run("--check-snapshot")
    assert verified.returncode == 0, verified.stderr
    _assert_asset_targets(sorted(snapshot.glob("[0-9]*.md")), tmp_path)

    renderer = PROJECT_ROOT / "scripts" / "render_manuscript.py"
    build = tmp_path / "output" / "manuscript"
    subprocess.run(
        [
            sys.executable,
            str(renderer),
            "--root",
            str(tmp_path),
            "--formats",
            "md",
        ],
        check=True,
        timeout=120,
    )
    _assert_asset_targets([build / "_combined_manuscript.md"], tmp_path)


@pytest.mark.skipif(
    not _PANDOC_AVAILABLE,
    reason="pandoc and pandoc-crossref are required for the render smoke check",
)
def test_manuscript_renders_cleanly_from_all_locations() -> None:
    _regenerate()
    for directory, metadata, bibliography in (
        (MANUSCRIPT_DIR, "config.yaml", "references.bib"),
        (MANUSCRIPT_DIR / "resolved", "../config.yaml", "../references.bib"),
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
