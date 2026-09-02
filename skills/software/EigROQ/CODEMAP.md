# EigROQ: module guide

**Provenance.** Read at commit `84758b3`, 2023-07-26, on 2026-09-02. The repository is two
Python files and a two-line README. **If the code in front of you disagrees with this map,
the code wins.**

## Layout

| File | Role |
|---|---|
| `EigROQ.py` | The entire library, roughly a thousand lines, flat functions |
| `Use_EigROQ.py` | The driver, and the only worked example |
| `README.md` | Two lines |

There is no package, no `__init__.py`, no tests, no licence and no version.

## `EigROQ.py`, by stage

### Parameter handling and waveforms

| Function | Role |
|---|---|
| `spherical_to_cartesian` | Spin angles to components; noted in the source as taken from PyROQ |
| `chi_eff`, `chi_p` | Effective inspiral and precession spins from a parameter point |
| `generate_a_normalized_waveform_from_parampoint` | One LAL waveform, normalised |
| `generate_waveforms` | Batch generation, optionally multiprocess |
| `generate_initial_params` | The seed grid, `3` points per dimension by default |

**`generate_initial_params` defaults to `NMc=3, Neta=3, Ns1=3, Nth1=3, Ns2=3, Nth2=3,
Niota=3`.** Three points per dimension in seven dimensions is `2187` seeds, and it is the
same arithmetic as
`skills/knowledge/03_waveform_modelling/the_dimensionality_wall_in_surrogate_training.md`.

### Basis construction

| Function | Role |
|---|---|
| `M_AB` | The Gram matrix of the training set |
| `sorted_eig_M_AB` | Its eigendecomposition, sorted |
| `compute_eigen_vecs_wf` | Eigenvectors pushed back into the waveform domain and normalised |
| `ortho_to_basis` | Orthogonalisation against an existing basis |
| `EIG_ROB` | The driver: enrich, diagonalise, accept to tolerance |
| `generate_params_over_tol` | Finds training points exceeding the tolerance, to enrich with |

### Empirical interpolation

| Function | Role |
|---|---|
| `create_EIM_orto` | Standard greedy node selection with Gram-Schmidt norm updates |
| `create_EIM_walk_Frob` | **Local walk minimizing `\|\|A^(-1)\|\|_F`**, rank-one inverse update |
| `create_EIM_walk_train` | Local walk minimizing training-set EIM error, weighted |
| `norm22` | Matrix norm helper |
| `Compute_And_Save_EIM` | Persists nodes and the interpolation matrix |
| `compute_EIM_err`, `U_EIM_AB` | EIM error over the training set |
| `EIG_EIM` | The driver tying basis to nodes at `EIM_tol` |

**`create_EIM_walk_Frob` is the function to read.** Its inner loop tries `new_emp_node =
old + demp` for `demp` in `[-1, 1]` and keeps walking in a direction while the objective
falls. The `O(n^2)` update is the three-line rank-one formula near the end of the loop;
the naive alternative reinverts at `O(n^3)` per trial.

### Assembly and validation

| Function | Role |
|---|---|
| `EigROQ` | Top level: builds one basis, linear or quadratic, and its EIM |
| `ROQparams` | Writes the parameter ranges, including unused `ecc` and `lambda` slots |
| `mismatch` | ROQ mismatch given linear and quadratic nodes and bases |
| `TestROQ` | Random validation, `Ntests=1e7` by default, histogrammed |

**`ROQparams` accepts `ecc_low`, `ecc_high`, `lambda1_low`, `lambda2_high` and defaults
them all to zero.** The slots exist in the output format; nothing in this code builds an
eccentric or tidal basis.

## Defaults worth knowing

| Parameter | Default | Note |
|---|---|---|
| `approximant` | `IMRPhenomPv2` | Precessing, no higher modes |
| `f_min`, `f_max` | `20`, `1024` Hz | Ground-based band |
| `Nwave` | `20000` | Initial training set size |
| `ROB_tol0` to `ROB_tolf` | `1e-2` to `1e-6` | Staged, not a single tolerance |
| `EIM_tol` | `1e-4` | |
| `Nmax0` to `Nmaxf` | `1e6` to `1e7` | Training set caps per stage |
| `max_rounds` | `100` | Cap on walk rounds |
| `max_weight` | `1e4` | Cap on one training element's influence |
| `psd_name` | `aLIGOO3LowT1800545` | Validation PSD, an O3 design curve |

## Reading order

1. `Use_EigROQ.py`, all of it
2. `EigROQ`, line 789, the driver
3. `create_EIM_orto`, then `create_EIM_walk_Frob`
4. `TestROQ`, because the validation is the load-bearing part
