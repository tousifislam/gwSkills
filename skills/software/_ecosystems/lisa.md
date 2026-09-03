# LISA

**A space-based detector in a band no ground-based instrument reaches**, roughly `0.1 mHz` to
`1 Hz`. Almost every analysis habit from the ground-based band has to be unlearned, and
`skills/knowledge/03_waveform_modelling/lisa_analysis_regime.md` names the three reasons:
signal dominated rather than data mining, a parameter space too large for a grid, and
**inference that is a joint fit**.

## The three unlearnings

**The observable is TDI, not strain.** Laser frequency noise sits orders of magnitude above
the signal and is cancelled by time-delay interferometry combinations. A TDI amplitude is not
a strain amplitude.

**The response is not an antenna pattern.** The arms are long compared with the wavelength at
the top of the band, so the response is frequency dependent; the constellation orbits during
a year-long signal, so it is time dependent too, and that modulation is how LISA localises.

**There is no trigger.** Sources overlap and never separate. The unit of analysis is the
whole data stream, and unresolved galactic binaries are a confusion foreground that is part
of the noise for everything else.

## The stack

```
      source waveform                    the instrument
   +---------------------+        +-----------------------------+
   | BBHx      massive   |        | fastlisaresponse            |
   |           binaries  |        |   generic, time domain      |
   | FastEMRI  EMRIs     |  --->  | BBHx response               |
   |   Waveforms         |        |   fast, frequency domain,   |
   | lisatools gb        |        |   massive binaries only     |
   +---------------------+        +-----------------------------+
                    |                        |
                    +-----------+------------+
                                |
                        lisaanalysistools
                   sensitivity, orbits, containers,
                   trans-dimensional sampling
                                |
                         THE GLOBAL FIT
                    all sources at once, and the
                    confusion foreground that is
                    both noise and signal
```

| Package | Role |
|---|---|
| [`../BBHx/SKILL.md`](../BBHx/SKILL.md) | Massive black hole binary waveforms, and a fast frequency-domain response |
| [`../fastlisaresponse/SKILL.md`](../fastlisaresponse/SKILL.md) | **Generic** time-domain response, for anything long-lived |
| [`../lisaanalysistools/SKILL.md`](../lisaanalysistools/SKILL.md) | The environment: sensitivity, orbits, sources, sampling |
| [`../FastEMRIWaveforms/SKILL.md`](../FastEMRIWaveforms/SKILL.md) | Extreme mass ratio inspirals |
| [`../lisabeta/SKILL.md`](../lisabeta/SKILL.md) | An independent stack: response, Fisher, and full inference |
| [`../gwfast/SKILL.md`](../gwfast/SKILL.md) | Fisher forecasting, ground-based and beyond |

## Two responses, and they are not interchangeable

**`BBHx`'s is fast and frequency-domain, specialised to sources that sweep through the band.**
**`fastlisaresponse`'s is generic and time-domain, for sources that sit in band for years.**
Same author, different jobs. Choosing by convenience rather than by source class is the
error.

## Install traps in this corner of the field

**`pip install lisatools`** gets a Lifetime ISA portfolio tracker. The package is
`lisaanalysistools`, while the import stays `lisatools`.

**`fastlisaresponse` lives in a repository called `lisa-on-gpu`.** Searching for one will not
find the other.

## The sensitivity curve is not a property of the instrument alone

The galactic confusion foreground depends on how many binaries the analysis has already
resolved and removed, so **LISA's sensitivity improves as the analysis proceeds**. A quoted
curve is conditional on an assumed subtraction level. **This has no ground-based analogue**
and it is the single most important thing to internalise about the band.

## Where this connects to the rest of the tree

| Direction | Goes to |
|---|---|
| How accurate a LISA waveform must be | `skills/knowledge/03_waveform_modelling/waveform_accuracy_requirements.md` |
| Why the sparse-grid trick works | `skills/knowledge/03_waveform_modelling/multibanding_and_the_phase_curvature.md` |
| The massive binaries themselves | `skills/knowledge/08_black_hole_astrophysics/massive_black_hole_binaries.md` |
| EMRI physics | `skills/ideas/waveform_modelling/generic_emri_waveforms.md` |
| The global fit as an open problem | `skills/ideas/data_analysis/` |
| Backgrounds, in the other band | [`stochastic_background.md`](stochastic_background.md) |

## What is not mapped here

**The LISA Data Challenge tooling** is reached through `lisabeta`'s `ldc1` module and has no
map of its own. `lisainstrument` and `pytdi`, the instrument simulator and TDI library, are
not mapped. `eryn`, the trans-dimensional sampler `lisaanalysistools` is built around, has no
map. `BBHx`'s galactic-binary counterpart `GBGPU` is not mapped.
