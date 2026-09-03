# BBHx: module guide

**Provenance.** Read at commit `a5838ae`, 2025-12-17, on 2026-09-02. Python over CUDA and C,
built with CMake. **If the code in front of you disagrees with this map, the code wins.**

## Layout

| Path | Role |
|---|---|
| `src/bbhx/waveforms/` | Source waveforms |
| `src/bbhx/response/` | **The LISA response** |
| `src/bbhx/waveformbuild.py` | **Waveform plus response into an observable** |
| `src/bbhx/likelihood.py` | Likelihood, including the heterodyned form |
| `src/bbhx/cutils/` | Compiled kernels, CPU and GPU |
| `src/bbhx/utils/` | Constants, transforms, interpolation helpers |
| `examples/`, `docs/`, `tests/` | |
| `cmake/`, `CMakeLists.txt` | Build |

## `waveforms/`

| File | Model |
|---|---|
| `phenomhm.py` | PhenomHM, frequency domain, higher modes |
| `ringdownphenomd.py` | PhenomD ringdown |

## `response/`

`fastfdresponse.py`, the **fast frequency-domain** LISA response. Contrast the generic
time-domain response in [`../fastlisaresponse/SKILL.md`](../fastlisaresponse/SKILL.md).

## The four categories the README names

```
waveforms  ->  response  ->  waveform building  ->  utilities
```

Each is intended to be replaceable without touching the others.

## Citation

Each class carries a `citation` attribute, and function docstrings carry the same. The
package as a whole asks for arXiv:2005.01827, arXiv:2111.01064 and its Zenodo record.
**Constituent parts have their own.**

## Reading order

1. `waveformbuild.py`
2. `response/fastfdresponse.py`
3. `waveforms/phenomhm.py`
4. `likelihood.py`, for the heterodyned form
