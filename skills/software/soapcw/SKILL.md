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

`SOAP` applies the **Viterbi algorithm** to search for continuous gravitational waves,
tracking the most probable frequency path through a time-frequency plane of short Fourier
transforms. MIT licensed.

Three papers: the method, *Phys. Rev. D* **100**, 023006; a convolutional-network follow-up,
**102**, 083024; and parameter estimation, **106**, 083022.

## Why it is a different kind of search

`skills/knowledge/07_detection_and_inference/coherent_and_semicoherent_searches.md` derives
that coherent sensitivity grows as `T^(1/2)` while cost grows as `T^5`, which forces all-sky
searches to be semi-coherent. **SOAP steps outside that trade rather than optimising within
it.**

A matched-filter search enumerates phase models. **SOAP enumerates nothing.** It asks, for a
time-frequency map, which continuous track through it is most probable, and the Viterbi
recursion answers that in time linear in the number of time bins and frequency bins.
**There is no template bank, so there is no template-bank cost and no template-bank
coverage.**

The trade is real and it is the other way round: **SOAP does not assume a phase model, so it
cannot exploit one.** It is less sensitive than a coherent search that knows the right
model, and far more robust to signals whose frequency wanders in ways no model predicts,
which includes spin-wandering sources such as accreting neutron stars.

## Links

| | |
|---|---|
| Repository | https://github.com/jcbayley/soapcw |
| PyPI | https://pypi.org/project/soapcw/ |
| Documentation | https://jcbayley.github.io/soapcw/ |

**There is an old LIGO-hosted copy at `git.ligo.org/joseph.bayley/soapcw`, and the README
says in shouting capitals that it is no longer maintained.** Use the GitHub one.

## Conventions and traps

**The line-aware statistic is the point, not a refinement.** `src/soapcw/line_aware_stat/`
exists because **the loudest continuous tracks in real interferometer data are instrumental
lines**, not astrophysical signals. A naive Viterbi search returns them. The line-aware
statistic compares the hypothesis of a signal present in **both** detectors against a line
present in one, which is the discrimination the plain statistic cannot make.

**So a SOAP detection statistic is already a two-detector statement**, and combining it
again with a coincidence requirement double-counts. See
`skills/knowledge/07_detection_and_inference/detection_thresholds_and_coincidence.md`.

**The CNN follow-up is a second stage, not an alternative.** `src/soapcw/cnn/` trains a
network on the **Viterbi maps** themselves, the `vitmap` images the README shows, to
separate astrophysical tracks from instrumental ones. `skills/knowledge/12_machine_learning/learned_classifiers_and_the_likelihood_ratio.md`
is what licenses folding that output into a ranking rather than using it as a cut.

**Both Keras and PyTorch backends ship**, `cnn/keras/` and `cnn/pytorch/`. **Check which one
a given script imports**; they are not guaranteed to be trained or maintained in step.

**Training data is generated, not observed.** `generate_train_data.py`,
`generate_gaussian_train_data.py`, `generate_test_data.py` and `narrowband_sfts.py` build
the training set. **A classifier trained on Gaussian noise plus injections has not seen the
instrumental lines it is meant to reject**, which is why the real-data generators exist
alongside; check which was used.

**The input is SFTs**, as with [`../PyFstat/SKILL.md`](../PyFstat/SKILL.md).
`src/soapcw/cw/` loads and narrowbands them.

**`soap.pyx` is Cython**, the Viterbi recursion itself.

**The pipeline half is separate.** `src/soapcw_pipeline/` builds HTCondor DAGs and HTML
output, `make_dag_files_astro.py` for astrophysical searches and
`make_dag_files_lines.py` for line studies. **Two DAG generators because the line study is
a first-class use of the code**, not a diagnostic.

**Three detectors are listed as a TODO in the README.** Read the code before assuming a
three-detector combination is supported.

**A null result still meets the spindown limit or it does not.**
`skills/knowledge/07_detection_and_inference/continuous_waves_and_the_spindown_limit.md`
applies to any continuous-wave search regardless of method.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `c08dff8`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`src/soapcw/soap.pyx` for the recursion, then `line_aware_stat/`, because that is where the
method becomes usable on real data.

A good probe: run the plain Viterbi statistic and the line-aware statistic over the same
stretch of real data and look at what the plain one puts at the top. **The gap between the
two lists is the instrumental population**, and it is the reason the second statistic exists.
