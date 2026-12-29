# Versioning and releases

Use calendar versions for development. Start with `YYYY.MM.DD` and append
a numeric revision for additional builds on the same day. The development
version is `2026.12.29`. Keep the package manifest, `__version__`,
`CITATION.cff`, CodeMeta, manuscript and first numbered changelog heading
in sync. A planned entry identifies work in progress. Add a release date
to the citation only when the software is released.

The previous citation for `0.1.0` recorded `2026-08-04`. Its
[repository-standard release notes](../releases/v0.1.0.md) are dated
`2026-12-26`. Keep both dates with that version.

Before release, run the checks in [the verification guide](../verification.md), add
or update release notes under `docs/releases/`, and tag only with maintainer
authorization. Never move or delete tags or minted DOIs.
