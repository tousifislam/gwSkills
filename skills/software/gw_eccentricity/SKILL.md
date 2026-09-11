---
name: gw_eccentricity
description: >
  Measures eccentricity and mean anomaly from a gravitational waveform by six different
  definitions, all of which are valid and none of which agrees with the others. Load this
  before quoting an eccentricity, comparing eccentricities between papers, or building an
  eccentric model. Covers the method-dependence that is the package's whole point, the
  reference-time and reference-frequency interfaces, and the small-eccentricity regime
  where extrema finding fails.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [waveform_modelling]
package: gw_eccentricity
mapped_against: "gw_eccentricity at commit 9cc4b8f, 2026-09-01, read 2026-09-02"
repository: https://github.com/vijayvarma392/gw_eccentricity
repository_access: public
pypi: https://pypi.org/project/gw-eccentricity/
documentation: repository README and arXiv:2302.11257
related: [gwModels, gwMiner, gwsurrogate, teobresums, lalsuite]
knowledge:
  - knowledge/02_binary_dynamics/quasi_keplerian_eccentricities.md
  - knowledge/02_binary_dynamics/eccentricity_evolution.md
  - knowledge/03_waveform_modelling/eccentric_surrogates_and_the_radial_phase.md
  - knowledge/03_waveform_modelling/eccentric_phenom_models.md
---

# gw_eccentricity

Shaikh, Varma and collaborators' `gw_eccentricity` measures eccentricity and mean anomaly
from a waveform. **Its design is the negative result.**
`skills/knowledge/02_binary_dynamics/quasi_keplerian_eccentricities.md` establishes that
there is no single gauge-independent scalar eccentricity extending the Newtonian
definition; this package responds by implementing **six** and asking you to choose.

Reference: arXiv:2302.11257, Sec. III, which describes the methods.

## Links

| | |
|---|---|
| Repository | https://github.com/vijayvarma392/gw_eccentricity |
| PyPI | https://pypi.org/project/gw-eccentricity/ |
| Documentation | repository README and arXiv:2302.11257 |

## Entry point

```python
import gw_eccentricity

print(gw_eccentricity.get_available_methods())
# ['Amplitude', 'Frequency', 'ResidualAmplitude',
#  'ResidualFrequency', 'AmplitudeFits', 'FrequencyFits']

result = gw_eccentricity.measure_eccentricity(
    tref_in=..., dataDict=..., method="Amplitude")
```

`measure_eccentricity` takes **either** `tref_in` **or** `fref_in`, never both, and the
eccentricity it returns is a function of that reference point.

## Conventions and traps

**The method is a required scientific choice, not a default.** `method="Amplitude"` is the
signature default and is not a recommendation. **Six methods, six numbers, all correct
under their own definition.** A published eccentricity without its method named is not
reproducible and is not comparable to another paper's, which is the practical face of the
result recorded in
`skills/negative_results/REGISTRY.md` under no unique relativistic eccentricity.

**Amplitude and Frequency fail at small eccentricity, which is where you most want them.**
The docstring says so directly: the secular growth of amplitude and frequency dominates
the eccentricity modulation near merger, so extrema finding struggles. **The regime where
the measurement is hardest is the regime where eccentricity is most likely to be small
and most interesting.** The `Residual` and `Fits` methods exist for this.

**Eccentricity is quoted at a reference point and it decays.**
`skills/knowledge/02_binary_dynamics/eccentricity_evolution.md` establishes the decay, so
`e` without `tref` or `fref` attached is meaningless. Two papers quoting different values
for the same system may agree perfectly.

**`num_orbits_to_exclude_before_merger` defaults to `2`.** The last two orbits are dropped
before the measurement. Changing it changes the answer, and the default is a choice about
where the definition stops being trustworthy rather than a numerical detail.

**Precession changes what is being measured.** With `precessing=True` the amplitude and
phase are built from symmetric and antisymmetric combinations of the `(2,2)` and `(2,-2)`
modes **in the coprecessing frame**, following Eqs. (48) and (49) of arXiv:1701.00550,
rather than from the `(2,2)` mode alone. **So the precessing and non-precessing numbers
are not the same quantity**, and `frame` must be set consistently with `dataDict`.

**`dataDict` is a specific structure, not a waveform object.** Use
`gw_eccentricity.load_data.load_waveform` to build it rather than assembling it by hand.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `eccDefinition.py` is the base class,
six `eccDefinitionUsing*.py` files are the methods, `gw_eccentricity.py` is the public
interface, `compare_methods.py` compares them against each other, and `rational_fit.py`
carries the rational-function machinery the `Fits` methods use.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `9cc4b8f`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`gw_eccentricity/gw_eccentricity.py` for the interface, then `eccDefinition.py` for what
every method shares, then the specific method file.

**The best probe is the package's own comparison.** `compare_methods.py` and
`compute_errors_between_methods` measure the disagreement between definitions on the same
waveform. Run it before quoting any single number: **the spread between methods is the
uncertainty on the concept, not on the measurement.**
