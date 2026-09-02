# gwpy — Code Map

> **Provenance.** Mapped against gwpy 8.1, commit `38653ff`, dated 2026-08-28, read
> 2026-09-02. Every path below is relative to the repository root. No path here is tied to
> any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
gwpy/
├── types/               # Array, Series, Index: the base classes everything inherits
├── timeseries/          # TimeSeries, TimeSeriesDict, StateVector
├── frequencyseries/     # FrequencySeries, and the ASD/PSD products
├── spectrogram/         # Spectrogram, time-frequency arrays
├── signal/              # filtering, spectral estimation, q-transform
├── segments/            # DataQualityFlag, SegmentList
├── table/               # EventTable, and the event-file readers
├── detector/            # Channel, ChannelList, detector geometry
├── astro/               # sensitivity ranges, inspiral range
├── io/                  # readers and writers: GWF, HDF5, LOSC, NDS2
├── plot/                # GPS-aware axes and the plotting classes
├── time/                # GPS conversions, tconvert
├── cli/                 # the gwpy command-line tools
├── utils/               # shared helpers, env handling
├── log/                 # logging
├── testing/             # test utilities exposed for downstream packages
└── typing.py
```

## Module guide

### `types/` — read this first
`Array`, `Series` and `Index`. Every data object in the package inherits from these, and
they are `astropy` `Quantity` subclasses, which is where the units come from. The epoch,
sample rate and channel metadata live here, so understanding this directory explains the
behaviour of everything else.

### `timeseries/` — the workhorse
`TimeSeries`, `TimeSeriesDict` and `StateVector`. The methods most analyses use:

| method | note |
|---|---|
| `fetch_open_data` | GWOSC, no credentials, release-dependent |
| `get`, `fetch` | collaboration data, needs credentials |
| `read`, `write` | GWF, HDF5, and the rest through `io/` |
| `asd`, `psd` | spectral estimates, `fftlength` matters |
| `whiten` | **an analysis choice**, not preprocessing |
| `bandpass`, `highpass`, `lowpass` | filters with transients |
| `resample` | filters then decimates; edges are not trustworthy |
| `q_transform` | the time-frequency view used for event inspection |
| `spectrogram` | into `spectrogram/` |

`StateVector` carries the data-quality bits, which is how a segment becomes usable or not.

### `signal/` — filtering and spectra
The filter design, the spectral estimators behind `asd` and `psd`, and the q-transform
implementation. **The window and overlap defaults live here**, and they set what an ASD
means.

### `segments/` — when the data are usable
`DataQualityFlag` and `SegmentList`, with set operations. An analysis that ignores segments
is an analysis over intervals where the detector was not observing.

### `detector/` — geometry and channels
`Channel` and `ChannelList` for naming, plus detector location and orientation. Cross-check
against `lal` before combining, per the `SKILL.md` note.

### `astro/` — sensitivity
Inspiral range and related figures of merit. Useful for turning a PSD into a horizon
distance, which is the quantity most sensitivity discussions actually want.

### `io/` — the readers
GWF frame files, HDF5, GWOSC, NDS2. The frame reader is the one that needs external
libraries and is the usual source of an install problem.

### `plot/`
GPS-aware axes. `gwpy.plot.Plot` rather than a bare `matplotlib` figure is what gives a
correct time axis.

## Dependencies

`numpy`, `scipy`, `astropy`, `matplotlib`, `h5py`, `dqsegdb2`, `ligo-segments`,
`python-ligo-lw`. Frame reading needs `LDAStools-frameCPP` or `lalframe`, which is an
optional and commonly missing piece.

## Scope of this map

`gwpy` is large, 319 Python files. This map covers the parts an analysis touches. The
`cli/`, `testing/` and `log/` trees are real and are not described here beyond their
names; **absence from this map is not absence from the package.**
