# lisaanalysistools: module guide

**Provenance.** Read at commit `3b0a949`, 2026-05-05, on 2026-09-02. The distribution is
`lisaanalysistools`; the import is `lisatools`. **If the code in front of you disagrees with
this map, the code wins.**

## Layout

| Path | Role |
|---|---|
| `src/lisatools/sources/` | **Source models**: `bbh`, `emri`, `gb` |
| `src/lisatools/sampling/` | Likelihood, prior, moves, stopping criteria |
| `src/lisatools/sensitivity.py` | **Sensitivity curves** |
| `src/lisatools/stochastic.py` | Stochastic and confusion foreground |
| `src/lisatools/detector.py` | Instrument model |
| `src/lisatools/orbit_files/` | **Constellation trajectories** |
| `src/lisatools/analysiscontainer.py` | The analysis object |
| `src/lisatools/datacontainer.py` | The data object |
| `src/lisatools/diagnostic.py` | Convergence and validation |
| `src/lisatools/cutils/`, `utils/` | |
| `LATW/` | **Workshop tutorials**, the on-ramp |
| `examples/`, `docs/`, `CHANGELOG` | |

## `sources/`

| Path | Source class |
|---|---|
| `bbh/` | Massive black hole binaries, via `BBHx` |
| `emri/` | Extreme mass ratio inspirals, via `FastEMRIWaveforms` |
| `gb/` | Galactic binaries |
| `waveformbase.py` | **The plug-in contract** |
| `defaultresponse.py` | Default response wiring |
| `utils.py` | |

**Three source classes because a global fit needs all three simultaneously**, with
unresolved galactic binaries acting as confusion noise for the others.

## `sampling/`

| File | Role |
|---|---|
| `likelihood.py` | |
| `prior.py` | |
| `moves/` | **Proposal moves, including trans-dimensional ones** |
| `stopping.py` | Stopping criteria |
| `utility.py` | |

## Reading order

1. `LATW/`, the workshop material
2. `analysiscontainer.py` and `datacontainer.py`
3. `sensitivity.py`, then `stochastic.py`
4. `sources/waveformbase.py`
5. `sampling/moves/`
