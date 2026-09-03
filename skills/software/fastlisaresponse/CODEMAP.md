# fastlisaresponse: module guide

**Provenance.** Read at commit `cf17d4a`, 2026-03-18, from the repository `lisa-on-gpu`, on
2026-09-02. **If the code in front of you disagrees with this map, the code wins.**

## Layout

| Path | Role |
|---|---|
| `src/fastlisaresponse/response.py` | **The library**, essentially all of it |
| `src/fastlisaresponse/cutils/` | Compiled kernels, CPU and GPU |
| `src/fastlisaresponse/utils/` | Helpers |
| `src/fastlisaresponse/git_version.py.in` | Version stamped at build time |
| `examples/`, `scripts/`, `docs/`, `tests/` | |
| `CMakeLists.txt`, `pyproject.toml` | CMake build through scikit-build style packaging |

**The package is one substantive module.** That is unusual and it is a good sign: the
response is a single well-defined operation, and the complexity is in the kernels.

## What it consumes and produces

```
input   :  h_plus(t), h_cross(t)  +  sky position, polarisation
           orbit / constellation trajectory
           TDI generation and channel set
output  :  TDI observables as a function of time
```

**Orbits are an input, not a constant.** Orbit files are supplied by the caller;
[`../lisaanalysistools/SKILL.md`](../lisaanalysistools/SKILL.md) ships a set.

## Reading order

1. `src/fastlisaresponse/response.py`
2. `examples/`
3. `cutils/`, only if performance or a device question arises
