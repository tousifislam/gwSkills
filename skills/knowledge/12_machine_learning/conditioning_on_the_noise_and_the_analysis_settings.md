---
id: conditioning-on-the-noise-and-the-analysis-settings
title: A network conditioned on the noise still has the distribution of noises frozen
layer: 12_machine_learning
version: 0.1.0
maturity: provisional
primary_source: Wildberger et al. (2023), arXiv:2211.08801; Kofler et al. (2026), arXiv:2512.02968
source_equations: []
requires:
  - amortized-inference-and-the-training-prior
used_by: []
checks:
  - scripts/check_dingo.py
---

## Purpose

[[amortized-inference-and-the-training-prior]] lists the power spectral density among the
things frozen into a trained network and gives retraining as the remedy. **The `DINGO`
family's answer was to condition on it instead, and the interesting result is that this
does not remove the problem, it moves it up one level.** This file is that move and what
it costs.

## The circularity

Conditioning on the power spectral density lets one network serve many events with
different noise. But `WDB` identify the catch precisely:

> training such networks requires knowing in advance the distribution of PSDs expected to
> be observed, and therefore can only take place once all data to be analyzed have been
> gathered.

**A network that can only be trained after the observing run is over is useless for low
latency**, which is the application the speed was for. Conditioning replaced a fixed
spectrum with a fixed *distribution* of spectra, and the distribution is not known in
advance because detector sensitivity changes with commissioning.

**This is the general shape of the problem and it recurs.** Every conditioning variable
in [[neural-posterior-estimation-in-practice]]'s table has a distribution that was itself
frozen. Conditioning buys a wider box, not an unbounded one.

## The fix, and how little it needed

`WDB` build a probabilistic forecast of future spectra. The result is the striking part:
using spectra from O2 **plus a single spectrum from the beginning of O3**, they train a
network that performs accurate inference throughout O3, validated on **`37` real events**.

**One spectrum from the new run was enough.** That says something about the problem rather
than about the method: detector spectra are highly structured, drift slowly, and change
mostly in overall scale rather than in shape, so a forecast anchored on one sample plus a
previous run's variability covers a year. **It is not a general licence**, and a
commissioning change that alters the shape rather than the scale would break it.

## Conditioning on the analysis settings

`KDG`'s `DINGO-T1` extends the same idea from the noise to the **analysis configuration**:
which detectors are in the network, the overall frequency range, and localized frequency
cuts. Their motivation is worth quoting in substance: such variations "accommodate
imperfect observations or are required for specialized tests".

**Both halves of that are real.** A detector drops out, or a band is contaminated by a
known artefact, and the analysis must proceed without it. Separately, a systematic study
of *how* the configuration affects the posterior requires running many configurations,
which with one network per configuration is impossible and with a conditioned network is
routine. A single flexible model analyzes **`48` binary black holes from O3** across a
range of configurations.

**This is the same trade again.** The set of configurations the network can be evaluated
at is the set it was trained over, and a genuinely novel configuration is out of
distribution. What changed is that the set is now large enough to contain the
configurations people actually want.

## Flow matching, which is a different axis

`WDB2`'s flow matching posterior estimation replaces discrete normalizing flows with
continuous ones. The claim is architectural freedom: discrete flows constrain the network
to be invertible with a tractable Jacobian, continuous ones do not, which "provides
enhanced flexibility for complex data modalities".

The measured gain on gravitational-wave inference is **`30 %` less training time with
substantially improved accuracy**. **A `30 %` training saving is not the reason to
adopt it**; the reason is that removing the architectural constraint is what makes the
transformer models of `DINGO-T1` and `DINGO-Pop` possible at all, and those are where the
capability gains are.

## Inputs and output

Input: strain, plus every conditioning variable the network expects. Output: a posterior.
**Every conditioning variable is also a way to be out of distribution**, so the input
list is simultaneously the list of things that can silently go wrong.

## Assumptions and domain of validity

The forecast result is for the O2-to-O3 transition, one detector network, and spectra
that drift rather than change character. The `37`-event validation is real data and is
the strongest form of evidence available, but it is one run. `DINGO-T1`'s flexibility
spans the configurations it was trained over, which the paper enumerates.

## Conventions

`PSD` for the one-sided noise power spectral density. `WDB` denotes Wildberger, Dax,
Green et al. (2023); `WDB2` Wildberger, Dax, Buchholz et al. (2023); `KDG` Kofler, Dax,
Green et al.

## Failure modes

1. **Assuming conditioning removes the frozen assumption.** It replaces a fixed value
   with a fixed distribution, and the distribution is still frozen.
2. **Training a noise-conditioned network on a completed run and using it for low
   latency.** That is the circularity `WDB` exist to break.
3. **Extrapolating the "one new spectrum was enough" result.** It worked because O3's
   spectra were O2's rescaled; a shape change would not be covered.
4. **Treating a detector dropout as a minor configuration change.** It changes the
   network geometry, and layer 01 shows a two-detector network has degenerate sky
   regions a three-detector one does not.
5. **Adopting flow matching for the `30 %` training saving.** The reason is the
   architectural freedom, which is what the transformer models needed.
6. **Assuming a frequency cut is harmless because the band is wide.** Where the
   information sits depends on the source;
   `skills/knowledge/03_waveform_modelling/tidal_phase_and_the_love_number.md` shows tidal
   information is almost all at the top of the band.
7. **Reading configuration flexibility as robustness to unmodelled data.** A glitch is
   not a configuration.

## Boundary of this source

`WDB` build the forecast and validate it on O3; `KDG` build the flexible model. **Neither
states that conditioning moves the frozen assumption up one level rather than removing
it, which is the pattern across the whole family**; that is set out here. Neither paper
treats what happens when the conditioning variable is genuinely out of distribution, nor
whether the sample-efficiency diagnostic of
[[importance-sampling-and-the-sample-efficiency]] detects it.

## Source

Wildberger, J., Dax, M., Green, S. R., Gair, J., Pürrer, M., Macke, J. H., Buonanno, A.
and Schölkopf, B. (2023). "Adapting to noise distribution shifts in flow-based
gravitational-wave inference." arXiv:2211.08801. **Open access.**

Kofler, A., Dax, M., Green, S. R., Wildberger, J., Gupte, N., Macke, J. H., Gair, J.,
Buonanno, A. and Schölkopf, B. (2026). "Flexible Gravitational-Wave Parameter Estimation
with Transformers." arXiv:2512.02968v2. **Open access.**

Wildberger, J. B., Dax, M., Buchholz, S., Green, S. R., Macke, J. H. and Schölkopf, B.
(2023). "Flow Matching for Scalable Simulation-Based Inference." arXiv:2305.17161v2.
**Open access.** See `references/sources.md`.
