# Pulsar timing

**A pulsar timing array measures nanohertz gravitational waves** by watching correlated
deviations in the arrival times of pulses from millisecond pulsars across the sky. The
wavelength is light-years; the detector is the Galaxy.

Two knowledge files govern everything below:
`skills/knowledge/07_detection_and_inference/pulsar_timing_residuals_and_noise.md`, in which
**the timing model absorbs the signal**, and
`skills/knowledge/07_detection_and_inference/hellings_downs_correlation.md`, in which
**the correlation, not the excess power, is the detection**.

## The path from pulses to a claim

```
  radio timing (TEMPO2 / PINT)          <- outside this tree
              |
        timing residuals
              |
   +----------+-----------+
   |                      |
 enterprise            hasasia
 build the model      forecast what an
 per pulsar and       array can reach
 across the array          |
   |                  (no data needed)
 enterprise_extensions
 numbered models 1, 2a, 3a ...
   |
 PTMCMCSampler
 sample it
   |
   +--> model_2a : common uncorrelated red noise
   |              "there is excess power"
   |
   +--> model_3a : Hellings-Downs correlated
                  "it is gravitational waves"
              |
        sky_scrambles.py
        is that Bayes factor calibrated?
```

| Package | Role |
|---|---|
| [`../enterprise/SKILL.md`](../enterprise/SKILL.md) | Builds the likelihood. Does not sample |
| [`../enterprise_extensions/SKILL.md`](../enterprise_extensions/SKILL.md) | The numbered models people actually run, plus the null tests |
| [`../PTMCMCSampler/SKILL.md`](../PTMCMCSampler/SKILL.md) | Samples it. The proposal cycle is the part you tune |
| [`../hasasia/SKILL.md`](../hasasia/SKILL.md) | Sensitivity curves and forecasts, no data required |

## The one comparison that matters

**`model_2a` against `model_3a`.** Both live in
[`../enterprise_extensions/SKILL.md`](../enterprise_extensions/SKILL.md)'s `models.py`.
The first says every pulsar shows excess low-frequency power; the second says that power is
correlated between pulsars in the specific angular pattern general relativity predicts.

`hellings_downs_correlation.md` derives why nothing weaker will do, and
`enterprise_extensions` supplies the alternatives that make it a test rather than an
assumption: monopole for clock errors, dipole for ephemeris errors, in `model_orfs.py`.

**The significance is calibrated by sky scrambles**, which randomise the pulsar positions and
destroy the true correlation while preserving everything else. **A correlation significance
quoted without that null is not calibrated.**

## Install trap

**`pip install enterprise` gets a Django library.** The package is `enterprise-pulsar`,
while the import stays `import enterprise`. Recorded in
[`../enterprise/SKILL.md`](../enterprise/SKILL.md).

## Where this connects to the rest of the tree

| Direction | Goes to |
|---|---|
| The sources: massive black hole binaries | `skills/knowledge/08_black_hole_astrophysics/massive_black_hole_binaries.md` |
| The `13/3` spectral index, from Peters | `skills/knowledge/07_detection_and_inference/pulsar_timing_residuals_and_noise.md` |
| Backgrounds in the ground-based band | [`stochastic_background.md`](stochastic_background.md) |
| Population inference on the source binaries | [`../gwpopulation/SKILL.md`](../gwpopulation/SKILL.md) |
| Sampling and convergence | `skills/knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md` |

## What is not mapped here

`libstempo`, `PINT` and `TEMPO2` produce the residuals this ecosystem starts from and have
no maps. `ceffyl` and `la_forge` have no maps. The `feather` pulsar format is read by
`enterprise` and `enterprise_extensions` but its writer is not mapped.
