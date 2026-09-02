# GstLAL — Code Map

> **Provenance.** Mapped against gstlal at commit `52fab9d`, dated 2026-08-19, cloned from
> git.ligo.org, read 2026-09-02. Every path below is relative to the repository root. No
> path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

**Five independent autotools packages in one repository:**

```
gstlal/            # core: the shared GStreamer elements and library
gstlal-inspiral/   # the compact-binary search
gstlal-burst/      # the unmodelled burst search
gstlal-ugly/       # staging: not part of the stable interface
gstlal-ldas/       # cluster and data-centre integration
doc/
```

Each has the same internal shape:

```
<package>/
├── configure.ac, Makefile.am     # autotools: each builds separately
├── gst/                          # the C GStreamer elements
├── lib/                          # the C library
├── python/                       # the Python layer
├── bin/                          # the executables: the actual entry points
├── debian/, *.spec.in            # packaging
└── doc/
```

## Language mix

161 Python, 89 C, 82 headers. **The elements are C and the pipeline construction is
Python**, which is the division to keep in mind: a performance question is usually a C
question and a configuration question is usually a Python one.

## Subpackage guide

### `gstlal/` — the core
The shared GStreamer elements: whitening, resampling, segment handling, the data sources
and sinks. Everything else builds on these.

### `gstlal-inspiral/` — the compact-binary search
The pipeline that produces alerts. Contains the LLOID filtering, the coincidence logic, the
ranking statistic and the background estimation. **The ranking statistic is the part that
decides significance**, and it is the least portable part of any search.

`bin/` is where the executables live and is the practical starting point.

### `gstlal-burst/`
The unmodelled search, structurally parallel and scientifically closer to
[`../pycWB/SKILL.md`](../pycWB/SKILL.md) and
[`../bayeswave/SKILL.md`](../bayeswave/SKILL.md).

### `gstlal-ugly/`
Staging. **The name is the documentation.** Useful code lives here, and it is explicitly
not promoted, so an analysis depending on it should say so.

### `gstlal-ldas/`
Integration with data centres and cluster infrastructure.

## Build

GNU autotools per subpackage, against GStreamer, LAL and the usual LIGO stack. **There is
no pip install**, and the build order matters: `gstlal` first, then the others.

## Dependencies

GStreamer and its Python bindings, LAL and LALSuite, `numpy`, `scipy`,
`python-ligo-lw`, `gwpy`, HDF5, GSL. The GStreamer dependency is the one that makes this
harder to install than a pure-Python pipeline, and it is inseparable from the design.
