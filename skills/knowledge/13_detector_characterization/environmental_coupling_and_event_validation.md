---
id: environmental-coupling-and-event-validation
title: The environmental monitors exist so that a detection can be argued against, not only for
layer: 13_detector_characterization
version: 0.1.0
maturity: provisional
primary_source: arXiv:2101.09935
secondary_sources: ["arXiv:1602.03844"]
source_equations: []
requires:
  - data-quality-vetoes-and-the-marginal-event
used_by: []
checks:
  - scripts/check_environment.py
---

## Purpose

A gravitational-wave detector is a seismometer, a microphone and a magnetometer that
happens to be sensitive to spacetime. **The physical environment couples in**, and an
array of sensors exists to measure that coupling. This file is about what those sensors
are for, which is not what it first appears.

## The criterion, and it is a ratio

`ENV` states the goal of the physical environment monitoring programme: keep the **ambient
contribution of environmental noise below the background noise levels of the detectors**.

**That is a ratio, not an absolute.** Environmental noise is acceptable when it sits under
the instrument's own noise, and **the target therefore moves every time the detector
improves.** A coupling that was harmless at initial LIGO sensitivity can be limiting at
Advanced LIGO sensitivity without anything about the environment changing.

**So environmental mitigation is not a task that completes.** Each sensitivity improvement
re-opens it.

## Two uses, and the second is the one people miss

`ENV` names both.

**Mitigation.** Find a coupling, trace it to a source, remove or damp it. This is the
obvious use and it is how the noise gets smaller.

**Validation.** When a candidate arrives, the environmental sensors are evidence about
whether it was environmental. **This is the use that matters for a detection claim**, and
it works in a direction the strain channel cannot: the monitors can show that nothing in
the environment was doing anything at that moment.

`GW150914DQ` is the worked example. For GW150914 the collaboration published a dedicated
paper on transient noise, and its conclusion is stated as an exclusion: **"We have ruled
out environmental influences and non-Gaussian instrument noise at either LIGO detector as
the cause of the observed gravitational wave signal."**

**The detection argument is partly an argument from the absence of an alternative**, and
the environmental array is what makes that absence measurable rather than assumed.

## Why coupling functions are needed and not just sensors

A magnetometer reading is not a strain. **To say whether a magnetic transient could have
produced a given strain excursion you need the coupling function**, measured by deliberate
injection: shake, sound or magnetically drive the instrument at known amplitude and measure
the response in strain.

**Without a measured coupling function an environmental sensor can only say "something
happened", not "something happened that was large enough".** The injection campaigns are
therefore the substance of the programme.

## The correlated-noise question, which is specific to networks

Independent detectors sharing an environmental influence is the one failure mode that
coincidence does not protect against.
`skills/knowledge/07_detection_and_inference/detection_thresholds_and_coincidence.md`
records why coincidence works, and its assumption is independence.

**Globally correlated magnetic fields, Schumann resonances, are the standard concern**, and
they matter most for the stochastic search, where
`skills/knowledge/07_detection_and_inference/stochastic_background_detection.md` derives
that the statistic is a cross-correlation between sites. **A correlated environmental
signal is exactly what that statistic is built to find.**

`GW150914DQ` addresses the transient version of the same question, investigating
"potential correlated or uncorrelated sources of transient noise".

## Assumptions and domain of validity

1. **`ENV` covers Advanced LIGO through the first three observing runs.** Virgo and KAGRA
   have their own programmes; see `what_detchar_does_and_at_what_latency.md`.
2. **"Below the background noise" is the stated criterion**, so environmental noise is not
   eliminated, it is kept subdominant.
3. **Coupling functions are measured at specific times and locations** and can change with
   the instrument's configuration.
4. **An exclusion is only as strong as the sensor coverage.** A coupling path with no
   sensor near it is not ruled out by the array.
5. **`GW150914DQ` is one event.** Its conclusion is about that event, not a general
   guarantee.
6. **Nothing here quantifies a coupling.** The file is about the logic of the programme.

## Failure modes

1. **Reading environmental monitoring as noise reduction only.** Its role in validating
   events is the one that reaches a detection claim.
2. **Treating an environmental sensor reading as a strain.** A coupling function is
   required.
3. **Assuming an environmental target is absolute.** It is a ratio to the instrument noise
   and moves with it.
4. **Assuming coincidence protects against environmental noise.** It protects against
   independent noise, and correlated fields are the exception.
5. **Reading "ruled out" as universal.** It is an event-specific conclusion resting on the
   sensors that existed.
6. **Assuming a coupling measured in one run applies in the next.**
7. **Ignoring the environment for continuous-wave and stochastic searches**, where
   persistent rather than transient coupling is what matters. See
   `skills/software/soapcw/SKILL.md` on instrumental lines dominating the loudest
   candidates.

## Boundary of this source

This file takes the monitoring criterion, the two uses and the role in event validation
from `ENV`, and the exclusion conclusion from `GW150914DQ`. Not used: the sensor hardware,
the individual coupling measurements and their magnitudes, the specific noise sources
tracked down, and the future-run plans in `ENV`; and the detailed background estimation and
the specific data-quality investigations in `GW150914DQ`.

## Source

`ENV`: Nguyen, P., Schofield, R. M. S., Effler, A., Austin, C., Adya, V. *et al.* (2021).
"Environmental Noise in Advanced LIGO Detectors." *Classical and Quantum Gravity* **38**,
145001. arXiv:2101.09935v2. **Open access preprint.**

`GW150914DQ`: The LIGO Scientific Collaboration and the Virgo Collaboration (2016).
"Characterization of transient noise in Advanced LIGO relevant to gravitational wave signal
GW150914." *Classical and Quantum Gravity* **33**, 134001. arXiv:1602.03844v3. **Open
access preprint.**

Software: `skills/software/pyomicron/` finds transients across channels and
`skills/software/iDQ/` turns auxiliary channels into a data-quality statistic.
