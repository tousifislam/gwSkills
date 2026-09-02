# Continuous waves

**A continuous wave is a nearly monochromatic signal lasting the whole observation**, from a
spinning neutron star with a non-axisymmetric deformation. The analysis problem is the
opposite of a compact binary's: the signal is always present and always far below the noise,
so sensitivity comes from integration time rather than from a loud moment.

`skills/knowledge/07_detection_and_inference/coherent_and_semicoherent_searches.md` derives
the constraint everything here is organised around: **coherent sensitivity grows as `T^(1/2)`
while coherent cost grows as `T^5`.** That single asymmetry explains why three quite
different packages exist.

## Which code, by what you know about the source

```
     what do you already know about the source?
                        |
   +--------------------+--------------------+
   |                    |                    |
 everything        sky position          nothing
 (timed pulsar)    but not phase        (all sky)
   |                    |                    |
 cwinpy              PyFstat              PyFstat
 targeted            directed             semi-coherent
 heterodyne          F-statistic          + follow-up
   |                    |                    |
   |                    |                 soapcw
   |                    |                 Viterbi track
   |                    |                    |
   +--------------------+--------------------+
                        |
              is the limit below the
                 spindown limit?
                    /        \
                  no          yes
                   |            |
            says nothing    constrains
             new about       the star's
             the star        ellipticity
```

| Package | Use it when |
|---|---|
| [`../cwinpy/SKILL.md`](../cwinpy/SKILL.md) | The pulsar's phase model is known from radio or X-ray timing |
| [`../PyFstat/SKILL.md`](../PyFstat/SKILL.md) | You need the F-statistic: directed, all-sky, transient, or with glitches |
| [`../soapcw/SKILL.md`](../soapcw/SKILL.md) | The phase model is the problem, or the source's frequency wanders |
| [`../lalsuite/SKILL.md`](../lalsuite/SKILL.md) | The layer underneath: `lalpulsar` is where the F-statistic itself lives |

## The data product is SFTs, not strain

All three consume **short Fourier transforms**. `PyFstat` and `soapcw` both ship SFT
generation for simulation; real searches read LVK SFT sets. **Strain-domain intuition about
segment lengths does not transfer**: the SFT length is already a coherence choice.

## The threshold that decides whether a result is a result

`skills/knowledge/07_detection_and_inference/continuous_waves_and_the_spindown_limit.md` is
the file to read before quoting any continuous-wave upper limit. **A limit that does not beat
the spindown limit constrains nothing that the pulsar's observed slowdown did not already
constrain.** Report the ratio, not the strain.

For a targeted search the spindown limit is computable in advance, which is why
`cwinpy` is where that threshold is most concrete.

## Where this connects to the rest of the tree

| Direction | Goes to |
|---|---|
| The neutron star's deformation | `skills/knowledge/08_black_hole_astrophysics/tov_equation_and_maximum_masses.md` |
| Instrumental lines, which dominate the loudest candidates | [`../iDQ/SKILL.md`](../iDQ/SKILL.md), [`../pyomicron/SKILL.md`](../pyomicron/SKILL.md) |
| Machine-learned follow-up | `skills/knowledge/12_machine_learning/learned_classifiers_and_the_likelihood_ratio.md` |
| Population statements across many pulsars | [`../gwpopulation/SKILL.md`](../gwpopulation/SKILL.md) |

## What is not mapped here

`lalpulsar` is a component of [`../lalsuite/SKILL.md`](../lalsuite/SKILL.md) rather than a
separate map, on the same principle as `lalsimulation`. Einstein@Home, the volunteer-computing
all-sky search, has no map.
