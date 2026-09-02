# Astrophysics: what is missing

Seven open problems, anchored on the LISA Consortium's astrophysics white paper
(Amaro-Seoane et al., Living Reviews in Relativity **26**, 2, arXiv:2203.06016) and on
the NASA Astro2020 decadal white papers.

## Files

| File | The gap, in one number |
|---|---|
| `massive_black_hole_seeds.md` | A `100` solar mass seed needs a **`95 %` duty cycle since the Big Bang** |
| `hierarchical_black_hole_growth.md` | A globular cluster retains only mass ratios above `0.84`, with zero spin |
| `multiband_binary_evolution.md` | `19.2` years of warning, and four decades of frequency lever arm |
| `dense_cluster_dynamics.md` | Eccentricity is `0.60` where LISA looks and `9e-4` where LIGO looks |
| `massive_black_hole_environments.md` | The final parsec, whose failure mode is a waveform systematic |
| `galactic_ultracompact_binaries.md` | `5.15e4` resolvable, from the same calculation that gives the noise |
| `intermediate_mass_black_holes.md` | `1e3` to `1e4` solar masses merge at `4.4` to `0.44` Hz, where nothing looks |

## What these five share

**Three of them are blocked on the same unmeasured quantity.** The delay between a galaxy
or cluster interaction and the resulting merger multiplies every predicted rate, so a rate
measurement constrains the product of a formation model and a delay model and neither
separately. That is why the seeds file argues for the mass function rather than the rate,
and why the cluster file argues for eccentricity rather than the rate.

**One source class was only ever treated as noise.** Galactic ultracompact binaries
appear in `../data_analysis/overlapping_lisa_sources.md` purely as the confusion
foreground. They are also the largest catalogue any gravitational-wave instrument will
produce, and **the same threshold gives both**: integrating the population above the
`1.089` mHz confusion boundary gives `5.15e4` resolvable systems, which is the tens of
thousands the white papers expect, obtained from a bandwidth and a power law.

**And one of them is not really an astrophysics problem.** The environment that hardens a
massive black hole binary is still there when it radiates, and
`../waveform_modelling/environmental_effects_in_waveforms.md` establishes that such a term
is exactly degenerate with a modified-gravity dipole. **The uncertainty in the final parsec
is therefore a term in the fundamental-physics error budget**, carried by neither
community as such.
