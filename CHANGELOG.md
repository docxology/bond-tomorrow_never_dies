# Changelog

All notable changes to `compliance-bond-tomorrow_never_dies` are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Calendar Versioning](https://calver.org/).

## [Unreleased]

### Fixed

- Fixed six figure links and the measurement link in the committed CARVER
  manuscript. Snapshot regeneration and verification are explicit, and the
  combined manuscript retains the same link targets.

## [2026.12.29] (planned)

### Fixed

- Rebuilt the vendor record from the same bond-utilities commit. The checkout contains 14 source and metadata files. The previous record also listed 22 ignored Python cache files.

### Changed

- Use calendar versions in the form `YYYY.MM.DD`, with an optional same-day revision. Earlier release identifiers remain unchanged.

## [0.1.0] - 2026-12-26

### Added

- Docxology public-repository standard surfaces: `docs/`, `docs/manuscript/`,
  `docs/api/`, `docs/guides/`, verification notes, citation metadata, tests/CI
  baseline, and version alignment.
