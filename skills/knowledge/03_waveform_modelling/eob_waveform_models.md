---
id: eob-waveform-models
title: The two production EOB lineages, and what they are calibrated to
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: ramos-buades-et-al-2023
source_equations: []
requires: [effective-one-body-foundations, waveform-accuracy-requirements]
used_by: []
checks: scripts/check_eob.py
---

## Purpose

[[effective-one-body-foundations]] gives the 1999 construction. Its two production
families, SEOBNR and TEOBResumS, are calibrated to 442 and 611 NR simulations;
`SEOBNRv5PHM` is below 3% unfaithfulness in 99.8% of 1543 precessing cases, without
precessing calibration.

## Two lineages

| | SEOBNR | TEOBResumS |
|---|---|---|
| Current model here | `SEOBNRv5PHM` | multipolar `TEOBResumS` |
| Reference | Ramos-Buades et al. (2023) | Riemenschneider et al. (2021) |
| Scope | inspiral, merger, ringdown; multipolar; precessing spin | multipolar, modes to `l = m = 8` |
| Speed strategy | efficiency gains over `v4PHM` | post-adiabatic iteration of the EOB equations |
| NR calibration | 442 NR simulations | 611 NR simulations |

Both solve the same EOB dynamics. They differ in resummation choices, in what they
calibrate, and in how they get fast enough to use.

## What SEOBNRv5PHM is calibrated to, and what it is not

The non-precessing limit, `SEOBNRv5HM`, is calibrated to

- 442 numerical-relativity simulations,
- 13 waveforms from black hole perturbation theory, and
- non-spinning energy flux from second-order gravitational self-force theory.

The third ingredient is layer 04's formalism feeding directly into a production
inspiral model, and it is the same self-force theory
that independently validated dimensional regularization in
`skills/knowledge/02_binary_dynamics/first_law_and_self_force_comparison.md`.

`SEOBNRv5PHM` is not calibrated to precessing-spin NR waveforms, as Ramos-Buades et
al. state. The precessing sector is built by rotating a calibrated non-precessing
model, and its accuracy is validated against 1543 precessing NR waveforms rather than
tuned to them.

Per [[modelling-approach-domains]], a calibrated model is accurate where it was
calibrated and extrapolates elsewhere. Here the extrapolation is validated and
performs well, but it is not calibration.

## Unfaithfulness

Unfaithfulness against 1543 precessing-spin NR waveforms, `M = 20` to
`300 M_sun`, fraction of cases below each threshold:

| Model | below 3% | below 1% |
|---|---|---|
| SEOBNRv5PHM | 99.8% | 84.4% |
| SEOBNRv4PHM | 95.3% | 60.8% |
| IMRPhenomXPHM | 78.2% | 38.3% |

As failure rates above 3%: `0.2%`, `4.7%`, `21.8%`. v5PHM fails 23 times less often
than v4PHM and 109 times less often than the phenomenological XPHM.

TEOBResumS, against 611 NR simulations, `M = 10` to `200 M_sun` with Advanced
LIGO noise: unfaithfulness "well below 0.01", with 78.5% of cases below 0.001.

The two sets are not directly comparable: different NR catalogues, different mass
ranges, different noise curves, and TEOBResumS's quoted comparison is non-precessing.

Checked in `scripts/check_eob.py`: `check_model_ranking_and_failure_rates`.

## Usable SNR

Applying the single-source criterion `1 - M <~ 1/SNR^2` from
[[waveform-accuracy-requirements]]:

| Mismatch | Usable to SNR |
|---|---|
| `3e-2` | 5.8 |
| `1e-2` | 10 |
| `1e-3` | 32 |

A model at 1% unfaithfulness is systematics-limited above SNR 10. The 84.4% of
`v5PHM` cases below 1% are good to SNR 10; the other 15.6% are not. TEOBResumS's best
78.5% at `1e-3` reach SNR 32.

None of these reach the `1e-7` an MBHB population analysis would want, per
[[waveform-accuracy-requirements]]: current production models are four to five
orders of magnitude away from the strictest stated requirement.

Checked in `scripts/check_eob.py`: `check_snr_ceilings_from_faithfulness`.

## Next-to-quasicircular corrections and post-adiabatic iteration

**Next-to-quasicircular corrections (NQC).** TEOBResumS applies NR-informed
multiplicative corrections that depend on the radial momentum, correcting the
factorized quasicircular waveform near merger. Riemenschneider et al. show that they
must be applied consistently to both the waveform and the radiation reaction, and
that doing so removes the need for iterative procedures.

**Post-adiabatic iteration.** A method for approximating the solution of the EOB
Hamiltonian equations quickly, instead of integrating them.

Name collision. "Post-adiabatic" here means a fast solver for the EOB equations of
motion. In `skills/knowledge/02_binary_dynamics/post_adiabatic_hereditary_integrals.md`
it means an asymptotic expansion for evaluating post-Newtonian tail integrals. Both
are standard usage.

## LALSuite approximant lookup

In lalsimulation 6.2.0, the model names above do not all resolve:

```
GetApproximantFromString("SEOBNRv5PHM")  ->  36, which is "EOBNR"
GetApproximantFromString("SEOBNRv5HM")   ->  36, which is "EOBNR"
GetApproximantFromString("XXEOBNRXX")    ->  36, which is "EOBNR"
GetApproximantFromString("SEOBNRv99")    ->  36, which is "EOBNR"
GetApproximantFromString("NOTAMODEL")    ->  raises RuntimeError
```

The lookup does substring matching. Any unregistered name that contains a registered
one resolves to that one, with no warning. `SEOBNRv5HM` and `SEOBNRv5PHM` are not
registered in this build, both contain `EOBNR`, and both therefore return the
2007-era non-spinning `EOBNR` model with no error.

Id 36 also reports not implemented in either the time or frequency domain here, so
the failure surfaces later and elsewhere.

Always round-trip an approximant name:

```python
i = lalsim.GetApproximantFromString(name)
assert lalsim.GetStringFromApproximant(i) == name
```

`SEOBNRv4PHM`, `SEOBNRv5_ROM` and `TEOBResumS` round-trip correctly in this build
and `SEOBNRv5PHM` does not. This is version dependent: newer LALSuite registers the
v5 family. The substring behaviour is the durable part.

Checked in `scripts/check_eob.py`: `check_lal_approximant_lookup_is_substring_matching`.

## Failure modes

1. **Trusting `GetApproximantFromString` without round-tripping.** It substring
   matches and raises no error.
2. **Reading "calibrated to 442 NR simulations" as covering precession.**
   `SEOBNRv5PHM` is not calibrated to precessing NR.
3. **Comparing SEOBNR and TEOBResumS percentages directly.** Different catalogues,
   mass ranges and noise curves.
4. **Confusing the two meanings of "post-adiabatic".**
5. **Treating a 1% unfaithfulness model as adequate at high SNR.** It is
   systematics-limited above SNR 10.
6. **Assuming an EOB model is accurate outside its calibration range** merely
   because the formalism is non-perturbative. The formalism is; the calibration is
   not.
7. **Quoting a headline faithfulness fraction without its mass range.**

## Boundary of this source

Both papers are model-description papers and their numbers are tied to the NR
catalogues, mass ranges and detector noise of their time. The EOB dynamics itself,
the resummations, the flux, and the ringdown attachment are in the underlying model
papers, not here.

## Source

Ramos-Buades, A., Buonanno, A., Estellés, H., Khalil, M., Mihaylov, D. P.,
Ossokine, S., Pompili, L. and Shiferaw, M. (2023). "SEOBNRv5PHM: Next generation of
accurate and efficient multipolar precessing-spin effective-one-body waveforms for
binary black holes." arXiv:2303.18046.

Riemenschneider, G., Rettegno, P., Breschi, M., Albertini, A., Gamba, R.,
Bernuzzi, S. and Nagar, A. (2021). "TEOBResumS: assessment of consistent
next-to-quasicircular corrections and post-adiabatic approximation in multipolar
binary black holes waveforms." arXiv:2104.07533.

Both open access. LALSuite behaviour established by running lalsimulation 6.2.0.
