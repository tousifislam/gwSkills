---
name: gwtails
description: >
  Fits late-time power-law tails in the post-merger amplitude of a binary black hole
  waveform, by least squares or by MCMC, and locates where the tail regime begins. Load
  this when analysing post-merger or late-ringdown decay, testing for a t^-n tail, or
  distinguishing tail behaviour from quasinormal ringing.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [ringdown_and_remnants]
package: gwtails
mapped_against: "gwtails 0.1.0, repository state of 2026-02-25"
repository: https://github.com/tousifislam/gwtails
repository_access: public
pypi: https://pypi.org/project/gwtails/
documentation: https://tousifislam.github.io/gwtails/
related: [qnmfits, BHPTutils, gw_remnant]
---

# gwtails

Late-time tails are the part of the signal after the quasinormal ringing has decayed,
where the amplitude falls as a power law rather than exponentially. `gwtails` fits that
power law, both as a direct least-squares fit and as a Bayesian posterior over the tail
parameters, and provides the diagnostics for deciding where the tail starts.

## Links

| | |
|---|---|
| Repository | https://github.com/tousifislam/gwtails |
| PyPI | https://pypi.org/project/gwtails/ |
| Install | `pip install gwtails` |
| Import | `import gwtails` |
| Documentation | https://tousifislam.github.io/gwtails/ |
| Key papers | [2511.21897](https://arxiv.org/abs/2511.21897), [2511.21898](https://arxiv.org/abs/2511.21898), [2405.19006](https://arxiv.org/abs/2405.19006) |

## What it is for

| Task | Where to go |
|---|---|
| Least-squares power-law fit | `tails.PostMergerAmplitudeFit` |
| Bayesian tail parameters | `bayesian_tails.TailFitMCMC` (emcee, corner) |
| Where does the tail start | `auxiliary.find_tail_start` |
| Fit quality | `auxiliary.calculate_chi_square`, `reduced_chi2` |

## Minimal use

```python
from gwtails import PostMergerAmplitudeFit, TailFitMCMC

fit = PostMergerAmplitudeFit(time, amplitude)
fit.fit_tail()

mcmc = TailFitMCMC(time, amplitude)
mcmc.run()
```

## Conventions and traps

- The tail exponent depends strongly on the fitting window, and the window choice is the
  dominant systematic. A fit that does not report its start time is not reportable.
- Tails live many orders of magnitude below the peak. Numerical floor, extraction radius,
  and finite-difference noise all reach the tail regime before the tail does; confirm the
  waveform is resolved there before believing an exponent.
- The overlap with the ringdown is genuinely ambiguous. Both a sum of decaying QNMs and a
  power law can fit an intermediate window. See `qnmfits` for the other half of the
  problem.

## Structure

`CODEMAP.md` in this directory maps the three modules and their public entry points.

## Falling back to exploration

Mapped against **gwtails 0.1.0** (repository state of 2026-02-25).

```python
import gwtails
print(getattr(gwtails, "__version__", "?"), gwtails.__file__)
```

Go to [`../EXPLORATION.md`](../EXPLORATION.md) the moment a name here does not exist, a
signature disagrees, the installed version differs, or you are about to say this package
cannot do something. This map lists what was found; it never proves what is absent.
