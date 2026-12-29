# Manuscript — CARVER (Tomorrow Never Dies, 1997)

The manuscript for the CARVER mission package: a deterministic study of six
paired models — disinformation propagation and narrative control,
stealth-vessel detection and pulse compression, GPS denial and RAIM
integrity.

## Sections

| File | Title |
|---|---|
| [`00_abstract.md`](00_abstract.md) | Abstract |
| [`01_introduction.md`](01_introduction.md) | Introduction |
| [`02_methodology.md`](02_methodology.md) | Methodology |
| [`03_results.md`](03_results.md) | Results |
| [`04_conclusion.md`](04_conclusion.md) | Conclusion |
| [`05_experimental_setup.md`](05_experimental_setup.md) | Experimental Setup |
| [`06_reproducibility.md`](06_reproducibility.md) | Reproducibility |
| [`07_scope_and_related_work.md`](07_scope_and_related_work.md) | Scope and Related Work |
| [`99_references.md`](99_references.md) | References |

* `config.yaml` — mission identity + paper metadata (tokens injected from here
  and from `src/tomorrow_never_dies/scenario.py`).
* `00_abstract.md` … `99_references.md` — numbered prose sections.
* `SYNTAX.md` — figure / citation / token reference.
* `layer_contract.yaml` — the import boundary, checked by
  `tests/test_package_surface.py`.

No section file contains a literal number: results *and* scenario parameters
are injected tokens, so the raw prose cannot go stale.

Regenerate the resolved tree (writing `output/data/manuscript_variables.json`,
`output/figures/*.png`, and `output/manuscript/*.md`):

```bash
uv run python scripts/z_generate_manuscript_variables.py
```

## Render

Render the source sections to a PDF with Pandoc, pandoc-crossref, and XeLaTeX:

```bash
cd docs/manuscript
pandoc --standalone --fail-if-warnings --pdf-engine=xelatex \
  --filter pandoc-crossref \
  --metadata-file=config.yaml \
  --citeproc --bibliography=references.bib \
  [0-9][0-9]_*.md -o working-draft.pdf
```

`--filter pandoc-crossref` must come before `--citeproc` so figure
cross-references resolve before the bibliography pass.

The token-resolved tree under `output/manuscript/` uses paths relative to its
own location and renders from that directory with the same filter ordering:

```bash
cd ../../output/manuscript
pandoc --standalone --fail-if-warnings --pdf-engine=xelatex \
  --filter pandoc-crossref \
  --metadata-file=../../docs/manuscript/config.yaml \
  --citeproc --bibliography=../../docs/manuscript/references.bib \
  [0-9][0-9]_*.md -o working-draft.pdf
```

Prerequisites: Pandoc with `--citeproc`, `pandoc-crossref`, a XeLaTeX
installation, plus `config.yaml` and `references.bib` in the source directory.
Output: `working-draft.pdf` in the directory you rendered from. A Pandoc
`-t latex --fail-if-warnings` smoke check runs in the test suite.

## Public-repository standard snapshot

The numbered `{{TOKEN}}` sources remain the canonical authoring inputs for the
repository's hydration pipeline (`scripts/z_generate_manuscript_variables.py`).
The resolved snapshot under `resolved/` is listed in `config.yaml` for the
docxology public-repository standard validator and renderer, so the manuscript
validates without unresolved template tokens. The ordinary generation command
only updates `output/`. To refresh the committed sections, use the interpreter
selected by [the project](../../.python-version) because the manuscript
records `PYTHON_VERSION`.

```bash
uv run --frozen python scripts/z_generate_manuscript_variables.py --write-snapshot
uv run --frozen python scripts/z_generate_manuscript_variables.py --check-snapshot
```

The first command regenerates figures and both section trees from the
numbered sources. The second compares snapshot bytes without writing files.
Review any obsolete snapshot filenames separately. The generator never
deletes a section.

From `resolved/` the six images point into `../../../output/figures/`.
Run the ordinary generation command before viewing figures on a fresh
checkout. The counts link points to
[the tracked measurements](../_generated/COUNTS.md). The standard renderer
rebases these links again when it combines sections in another directory.

