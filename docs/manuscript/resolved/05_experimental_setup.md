# Experimental Setup

## Scenario configuration

All results derive from one canonical, deterministic scenario
(`src/tomorrow_never_dies/scenario.py`), parameterised in
`manuscript/config.yaml` and `SCENARIO_PARAMS`, executed with a fixed seed
7:

Every value below is an injected token read out of `SCENARIO_PARAMS` itself,
not a transcription of it: changing a parameter rewrites this section on the next
regeneration, so the setup can never describe a run that did not happen.

* **Media**: a 120-node small-world network; a broadcast reaching
  30% of it, per-exposure persuasion 0.12, per-edge
  social spread 0.05, over 15 rounds.
* **Narrative**: bounded-confidence opinion dynamics over
  120 agents with confidence radius 0.10, a
  manufactured line at 0.85, media weight
  0.10, broadcast reach 40%, over
  20 rounds; the critical-reach search targets a
  50% belief share.
* **Stealth**: a monostatic radar with a 10 GHz (X-band)
  carrier and 4 coherently integrated pulses; a reference RCS of
  1 m² and a stealth RCS of 0.01 m² at a
  false-alarm probability of 1e-06 and a 0.9 detection
  target.
* **Waveform**: an LFM chirp (10.0 MHz bandwidth,
  50 µs, 40 MHz sampling) for
  pulse compression, compared against an unmodulated pulse of equal peak power
  *and equal range resolution* (0.10 µs) and against the
  Barker-13 phase code.
* **GPS**: a 24-satellite Walker-delta constellation in
  6 planes at 55° inclination, seen from a
  receiver at 15°N 115°E in the
  South China Sea (elevation mask 10°, leaving
  8 satellites in view at the modelled epoch), a
  1 W jammer at
  100 km standoff, a clean C/N0 of 45
  dB-Hz, and a maritime dependency network of 7 systems.
* **Integrity**: RAIM at a false-alarm rate of 1e-05, a
  missed-detection rate of 0.001, a measurement sigma of
  3 m, and a maritime alert limit of
  556 m (0.3 NM); the detection probe is a
  20 m measurement bias.

## Software environment

* Package: Tomorrow Never Dies: CARVER — Special-Agent Mission Software, version 2026.12.29, maintained by
  Daniel Ari Friedman.
* Python: 3.15.2.
* Determinism: fixed seed 7; no wall-clock anywhere in the
  persisted tree — not in mission outcomes (`wall_time_s = 0`) and not in this
  manuscript, which carries the committed manuscript date rather than a
  generation timestamp; no untracked random draws.

## Regeneration

```bash
# Canonical results + figures + resolved manuscript:
uv run python scripts/z_generate_manuscript_variables.py
# Full mission lifecycle via the protocol:
uv run python scripts/run_mission.py
```

Manuscript date 2026-08-04 (`paper.date` in `manuscript/config.yaml`).
This is the committed date of the manuscript, not the time of the last
regeneration: re-running the command above on an unchanged tree rewrites the
same bytes, which it could not do if this line moved with the clock.
