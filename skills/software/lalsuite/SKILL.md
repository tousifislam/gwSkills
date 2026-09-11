---
name: lalsuite
description: >
  LALSuite, the LIGO/Virgo/KAGRA algorithm library: the reference implementation of most
  waveform approximants, detector response, GPS time handling, physical constants in SI,
  and the NR-calibrated remnant fits. Load this before calling any SimInspiral waveform
  routine, converting between approximant names and enums, or relying on LAL's parameter
  and unit conventions.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [waveform_modelling, searches, parameter_estimation]
package: lal, lalsimulation
mapped_against: "lalsuite 7.26"
repository: https://git.ligo.org/lscsoft/lalsuite
repository_access: public
pypi: https://pypi.org/project/lalsuite/
documentation: https://lscsoft.docs.ligo.org/lalsuite/
related: [pycbc, pyseobnr, gwsurrogate, cogwheel]
---

# LALSuite

The library everything else in gravitational wave data analysis is defined against. For
this tree its importance is less the code than the conventions: when a paper and a code
disagree about a sign, a frame, or an angle, "what does LAL do" is usually the question
that settles what a number means in practice.

Two knowledge files document those conventions in detail:
[`conventions_and_units`](../../knowledge/01_fundamentals/conventions_and_units.md) and
[`antenna_patterns_and_network_geometry`](../../knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md). Read those before assuming
LAL's polarization angle or sky-angle conventions match a textbook's.

## Links

| | |
|---|---|
| Repository | https://git.ligo.org/lscsoft/lalsuite |
| PyPI | https://pypi.org/project/lalsuite/ |
| Install | `pip install lalsuite` (or conda) |
| Import | `import lal`, `import lalsimulation` |
| Documentation | https://lscsoft.docs.ligo.org/lalsuite/ |

## What it is for

| Task | Where to go |
|---|---|
| Time-domain waveform | `lalsimulation.SimInspiralChooseTDWaveform` |
| Frequency-domain waveform | `SimInspiralChooseFDWaveform` |
| Modes rather than polarizations | `SimInspiralChooseTDModes`, `SimInspiralChooseFDModes` |
| Modern Python interface | `lalsimulation.gwsignal` |
| Approximant name to enum | `GetApproximantFromString`, `GetStringFromApproximant` |
| What approximants exist | `SimInspiralImplementedTDApproximants`, `...FDApproximants` |
| Antenna patterns | `lal.antenna`, and `lal`'s detector structures |
| GPS and UTC time | `lal.gpstime` |
| NR remnant fits | `lalsimulation.nrfits.eval_fits.eval_nrfit` |
| Spin tilts at infinite separation | `lalsimulation.tilts_at_infinity` |

## Minimal use

```python
import lal
import lalsimulation as ls

approx = ls.GetApproximantFromString("IMRPhenomXHM")
hp, hc = ls.SimInspiralChooseTDWaveform(
    m1=30 * lal.MSUN_SI, m2=20 * lal.MSUN_SI,
    s1x=0, s1y=0, s1z=0.3, s2x=0, s2y=0, s2z=-0.1,
    distance=400e6 * lal.PC_SI,
    inclination=0.0, phiRef=0.0,
    longAscNodes=0, eccentricity=0, meanPerAno=0,
    deltaT=1.0 / 4096, f_min=20.0, f_ref=20.0,
    params=None, approximant=approx)
```

## Conventions and traps

- **Everything is SI.** Masses in kilograms, distance in metres, frequencies in hertz.
  `m1=30` is thirty kilograms and will run. Multiply by `lal.MSUN_SI` and
  `lal.PC_SI`. Wrapper packages (`pyseobnr`, `pycbc`) take solar masses and megaparsecs
  instead, which is where the mistake usually enters.
- **Approximant enum values are not stable across releases.** Convert from the string at
  runtime; never hard-code the integer. The values listed in the code map are for the
  mapped version only.
- `f_ref` is not `f_min`. Spins are defined at `f_ref`, so a spin quoted without its
  reference frequency is incomplete, and changing `f_ref` changes the physical system.
- The polarization angle follows `ABCF` exactly, `psi_LAL = +psi_ABCF`, verified in
  `skills/knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md`.
  Other treatments in the literature use the opposite sign. Mixing them is silent,
  because the observed strain is correct in either convention until you do.
- `SimInspiralChooseTDWaveform` returns `REAL8TimeSeries` objects whose epoch carries the
  time offset. Reconstructing the time array from `deltaT` alone loses it.

## Structure

`CODEMAP.md` in this directory is an abbreviated map covering waveform generation,
`gwsignal`, the NR remnant fits, and the constants. LALSuite is far larger than the map;
that is deliberate.

## Falling back to exploration

Mapped against **lalsuite 7.26**.

```python
import lal, lalsimulation as ls
print(lal.VCSInfoString if hasattr(lal, "VCSInfoString") else lal.__file__)
print(ls.SimInspiralImplementedTDApproximants())   # the authoritative list
```

For approximants and enum values, always ask the installed library rather than this map.
Go to [`../EXPLORATION.md`](../EXPLORATION.md) for the general protocol; for LALSuite
specifically, the SWIG-generated Python has real docstrings, so `help(ls.SomeFunction)`
gives the C signature and argument order directly.
