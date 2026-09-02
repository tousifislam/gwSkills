# Stochastic background

**A stochastic background is the superposition of sources too numerous or too weak to
resolve individually.** It is not a signal in one detector: a single interferometer cannot
distinguish a background from its own noise. **The measurement is a cross-correlation
between detector pairs**, which is why the analysis unit is a baseline rather than a
detector.

`skills/knowledge/07_detection_and_inference/stochastic_background_detection.md` derives the
governing scaling: **sensitivity grows as the fourth root of observation time.** Doubling it
costs sixteen times the data. Everything below follows from that being expensive.

## The path

```
       strain, two or more detectors
                   |
             preprocessing
                   |
           notch the lines          <- Official_O3_HL_notchlist.txt
                   |
         delta-sigma cut            <- drop variance-inconsistent segments
                   |
      cross-correlate per baseline  <- Baseline, not Detector
                   |
        overlap reduction function
        tensor?  vector?  scalar?   <- a test of general relativity
                   |
             omega spectrum
             Y paired with sigma
                   |
       +-----------+-----------+
       |                       |
 statistical_checks      pygwb_pe (bilby)
 is this usable?         what does it constrain?
```

| Package | Role |
|---|---|
| [`../pygwb/SKILL.md`](../pygwb/SKILL.md) | The pipeline: cross-correlation, conditioning, checks, inference |
| [`../gwpy/SKILL.md`](../gwpy/SKILL.md) | The data layer underneath it |
| [`../bilby/SKILL.md`](../bilby/SKILL.md) | The sampler `pygwb_pe` calls |
| [`../gwfast/SKILL.md`](../gwfast/SKILL.md) | Forecasting a background from a predicted population |

## Two things that make a quoted limit meaningless without them

**The reference frequency and the spectral index.** `Omega_gw` is a spectrum evaluated
somewhere under an assumed shape. **Two limits at different reference frequencies or indices
are not comparable**, and `pygwb`'s `reweight_spectral_object` exists to convert.

**The assumed polarisation.** `pygwb`'s overlap reduction functions cover tensor, vector and
scalar bases plus a parity basis. General relativity permits two tensor polarisations; the
others have different angular dependence, so **searching in them is a null test of the
theory** and a limit inherits whichever was assumed.

## Where this connects to the rest of the tree

| Direction | Goes to |
|---|---|
| The same measurement at nanohertz | [`pulsar_timing.md`](pulsar_timing.md) |
| Backgrounds from unresolved compact binaries | [`../gwpopulation/SKILL.md`](../gwpopulation/SKILL.md) |
| Instrumental lines, the dominant contaminant | [`../iDQ/SKILL.md`](../iDQ/SKILL.md), [`../pyomicron/SKILL.md`](../pyomicron/SKILL.md) |
| Why the single-detector optimum does not apply | `skills/knowledge/07_detection_and_inference/matched_filtering_optimality.md` |
| Cosmological sources | `skills/ideas/cosmology/` |

## What is not mapped here

**Anisotropic background searches are a different analysis** and `pygwb`'s isotropic
workflow says so in its name. No anisotropic pipeline is mapped. LISA-band backgrounds and
the galactic confusion foreground are a separate problem again; see
[`../lisabeta/SKILL.md`](../lisabeta/SKILL.md) for the LISA side.
