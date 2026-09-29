---
name: gwpy
description: >
  The general-purpose Python library for gravitational-wave data: fetching strain,
  time and frequency series with units and epochs attached, spectrograms, segments,
  detector geometry and plotting. Load this before touching real detector data. Covers
  the unit and epoch bookkeeping that is the reason to use it, the difference between
  open and authenticated data access, and the resampling and whitening choices that
  quietly become part of an analysis.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [data_access, detector_characterization]
package: gwpy
mapped_against: "gwpy 8.1, commit 38653ff, 2026-08-28, read 2026-09-02"
repository: https://github.com/gwpy/gwpy
repository_access: public
pypi: https://pypi.org/project/gwpy/
documentation: https://gwpy.github.io/docs/
related: [pycbc, lalsuite, bilby, ringdown, pyomicron]
knowledge:
  - knowledge/07_detection_and_inference/matched_filtering_optimality.md
  - knowledge/07_detection_and_inference/search_pipeline_architecture.md
  - knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md
  - knowledge/12_machine_learning/detector_characterization_and_noise_subtraction.md
---

# gwpy

`gwpy` is the general-purpose data library of the field; most other packages here use it or
duplicate part of it. Its value is the bookkeeping: a `TimeSeries` carries its sample rate,
its epoch in GPS time, its units and its channel name, so operations that go wrong without
warning elsewhere raise here.

## Links

| | |
|---|---|
| Repository | https://github.com/gwpy/gwpy |
| PyPI | https://pypi.org/project/gwpy/ |
| Documentation | https://gwpy.github.io/docs/ |

## Entry point

```python
from gwpy.timeseries import TimeSeries

data = TimeSeries.fetch_open_data("H1", 1126259446, 1126259478)
asd = data.asd(fftlength=4)
white = data.whiten(4, 2)
q = data.q_transform(outseg=(1126259462.2, 1126259462.5))
```

`fetch_open_data` reaches GWOSC and needs no credentials. `TimeSeries.get` and `.fetch`
reach collaboration data and do.

## Conventions and traps

**Times are GPS, and an epoch is attached to the data.** Slicing, resampling and
concatenating all update it. A bare `numpy` array extracted with `.value` loses the epoch,
and putting it back into a `TimeSeries` with the wrong `t0` shifts the signal without any
error.

**Units propagate.** `TimeSeries` is an `astropy` `Quantity` subclass, so strain is
dimensionless and an ASD is `1/sqrt(Hz)`. An operation that mixes units raises rather than
returning a plausible number, which is the reason to keep data in `gwpy` types rather than
converting early.

**`whiten` and `bandpass` are analysis choices.** They change the data the next step sees,
and their parameters, the FFT length and the overlap, set the effective filter. Two analyses
whitened differently are two analyses, as
`skills/knowledge/07_detection_and_inference/search_pipeline_architecture.md` argues for
pipelines generally.

**`resample` filters before decimating and the filter has a transient.** The first and last
samples of a resampled series are not trustworthy; crop after resampling, not before.

**`fetch_open_data` returns a specific data release.** Its sample rate, calibration version
and available segments depend on the release, so a result is reproducible only with both the
GPS range and the release recorded.

**Detector geometry is in `gwpy.detector`.** Compare against `lal`'s stored values before
mixing: `skills/knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md` records
a `1000` km discrepancy in the published formula for the same quantity, so check rather than
assume that two libraries agree.

**Plotting is opinionated.** `gwpy.plot` sets GPS-aware axes; a plot made outside it usually
has the wrong time axis.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). In short: `timeseries/` and `frequencyseries/` hold the data
types, `types/` the shared `Array` machinery beneath them, `spectrogram/` the time-frequency
products, `segments/` the data-quality intervals, `table/` event tables, `signal/` filtering
and spectral estimation, `detector/` geometry and channels, `io/` the readers, and `astro/`
sensitivity ranges.

## Falling back to exploration

This map describes `gwpy 8.1`. Follow the protocol in
[`../EXPLORATION.md`](../EXPLORATION.md): read `gwpy/types/array.py` for what every data
object inherits, then `gwpy/timeseries/timeseries.py` for the methods. Check the version with

```python
import gwpy
print(gwpy.__version__)
```

Probe: fetch the GW150914 segment with `fetch_open_data`, take a Q-transform around the
merger, and confirm the chirp appears at the expected time. A wrong time axis means the epoch
was lost somewhere.
