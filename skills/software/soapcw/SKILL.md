---
name: soapcw
description: >
  Bayley's SOAP, a Viterbi search for continuous waves that tracks a signal's frequency path
  through a time-frequency plane instead of matched-filtering a phase model. Load this when
  the phase model is the problem: SOAP costs almost nothing per template because it has no
  templates, and its line-aware statistic exists because the loudest tracks in real data are
  instrumental.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [continuous_waves, searches]
package: soapcw
mapped_against: "soapcw at commit c08dff8, 2025-12-19, read 2026-09-02"
repository: https://github.com/jcbayley/soapcw
repository_access: public
pypi: https://pypi.org/project/soapcw/
documentation: https://jcbayley.github.io/soapcw/
related: [PyFstat, cwinpy, gwpy, iDQ, pyomicron]
knowledge:
  - knowledge/07_detection_and_inference/coherent_and_semicoherent_searches.md
  - knowledge/07_detection_and_inference/continuous_waves_and_the_spindown_limit.md
  - knowledge/12_machine_learning/learned_classifiers_and_the_likelihood_ratio.md
  - knowledge/12_machine_learning/detector_characterization_and_noise_subtraction.md
---

# soapcw

`SOAP` applies the Viterbi algorithm to search for continuous gravitational waves,
tracking the most probable frequency path through a time-frequency plane of short Fourier
transforms. MIT licensed.

Three papers: the method, *Phys. Rev. D* **100**, 023006; a convolutional-network follow-up,
**102**, 083024; and parameter estimation, **106**, 083022.

## Search without a phase model

`skills/knowledge/07_detection_and_inference/coherent_and_semicoherent_searches.md` derives
that coherent sensitivity grows as `T^(1/2)` while cost grows as `T^5`, which forces all-sky
searches to be semi-coherent. SOAP sits outside that trade.

A matched-filter search enumerates phase models. SOAP instead finds, for a time-frequency
map, the most probable continuous track through it; the Viterbi recursion does this in time
linear in the number of time bins and frequency bins. There is no template bank, so no
template-bank cost and no template-bank coverage.

In exchange, SOAP does not assume a phase model and cannot exploit one. It is less sensitive than a coherent search that knows the right
model, and far more robust to signals whose frequency wanders in ways no model predicts,
which includes spin-wandering sources such as accreting neutron stars.

## Links

| | |
|---|---|
| Repository | https://github.com/jcbayley/soapcw |
| PyPI | https://pypi.org/project/soapcw/ |
| Documentation | https://jcbayley.github.io/soapcw/ |

An old LIGO-hosted copy at `git.ligo.org/joseph.bayley/soapcw` is marked in its README as no
longer maintained. Use the GitHub one.

## Conventions and traps

**The line-aware statistic is required on real data.** The loudest continuous tracks in real
interferometer data are instrumental lines, not astrophysical signals, and a plain Viterbi
search returns them. `src/soapcw/line_aware_stat/` compares the hypothesis of a signal
present in both detectors against a line present in one, a discrimination the plain
statistic cannot make.

**A SOAP detection statistic is already a two-detector statement.** Combining it again with
a coincidence requirement double-counts. See
`skills/knowledge/07_detection_and_inference/detection_thresholds_and_coincidence.md`.

**The CNN follow-up is a second stage, not an alternative.** `src/soapcw/cnn/` trains a
network on the Viterbi maps themselves, the `vitmap` images the README shows, to
separate astrophysical tracks from instrumental ones. `skills/knowledge/12_machine_learning/learned_classifiers_and_the_likelihood_ratio.md`
justifies folding that output into a ranking rather than using it as a cut.

**Both Keras and PyTorch backends ship**, `cnn/keras/` and `cnn/pytorch/`. Check which one
a given script imports; they are not guaranteed to be trained or maintained in step.

**Training data is generated, not observed.** `generate_train_data.py`,
`generate_gaussian_train_data.py`, `generate_test_data.py` and `narrowband_sfts.py` build
the training set. A classifier trained on Gaussian noise plus injections has not seen the
instrumental lines it is meant to reject; the real-data generators exist for this. Check
which was used.

**The input is SFTs**, as with [`../PyFstat/SKILL.md`](../PyFstat/SKILL.md).
`src/soapcw/cw/` loads and narrowbands them.

**`soap.pyx` is Cython**, the Viterbi recursion itself.

**The pipeline half is separate.** `src/soapcw_pipeline/` builds HTCondor DAGs and HTML
output, `make_dag_files_astro.py` for astrophysical searches and
`make_dag_files_lines.py` for line studies, a primary use of the code rather than a
diagnostic.

**Three detectors are listed as a TODO in the README.** Read the code before assuming a
three-detector combination is supported.

**The spindown limit applies.**
`skills/knowledge/07_detection_and_inference/continuous_waves_and_the_spindown_limit.md`
applies to any continuous-wave search regardless of method.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

Mapped against commit `c08dff8`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`src/soapcw/soap.pyx` for the recursion, then `line_aware_stat/` for the real-data statistic.

Probe: run the plain Viterbi statistic and the line-aware statistic over the same stretch of
real data and compare what each puts at the top. The difference between the two lists is the
instrumental population.
