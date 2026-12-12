# Manuscript Status

- **Project:** bond-tomorrow_never_dies
- **Manuscript title:** Tomorrow Never Dies: CARVER — Special-Agent Mission Software
- **Location:** `docs/manuscript/` (canonical source). `output/manuscript/` holds token-resolved copies produced by `scripts/z_generate_manuscript_variables.py`; it is generated, never edited by hand.
- **Type:** Maintained film-package manuscript (9 section files: `00_abstract.md` … `07_scope_and_related_work.md`, `99_references.md`), plus `config.yaml`, `preamble.md`, `references.bib`, `layer_contract.yaml` and the `AGENTS.md` / `SYNTAX.md` sidecars.
- **Status file purpose:** Tracks publication-readiness of the content in this directory. The numbered sections are the maintained source; every metric and scenario parameter in them is a `{{TOKEN}}` hydrated from `config.yaml` and `src/tomorrow_never_dies/scenario.py`, so no result is hand-authored.
- **Current revision:** `HEAD bddaf994b765575970e7d0374a9cce8dc688fc44` (`git rev-parse HEAD` when this file was written).
- **Publication decision / evidence boundary:** `config.yaml` declares the paper identity, authors, keywords and the mission film/year/codename; it has no `publication:` block, no venue and no DOI. Nothing beyond that is claimed here.
