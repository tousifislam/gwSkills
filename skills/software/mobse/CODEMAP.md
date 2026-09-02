# mobse: module guide

**Provenance.** Read at commit `07f0d13`, 2022-03-19, on 2026-09-02. Fortran, built by
`src/Makefile`. **If the code in front of you disagrees with this map, the code wins.** Note
the README's own convention: `(*)` marks a routine upgraded from BSE, `(+)` marks a new one,
so a name shared with BSE does not imply shared behaviour.

## Layout

| Path | Role |
|---|---|
| `src/` | All Fortran, plus the `Makefile` |
| `input/` | Input files and compile-time headers |
| `massfile`, `metfile` | Mass and metallicity grids for batch runs |
| `popsyn_runs.sh`, `wrapper_mosse.sh` | Batch drivers |

## Drivers

| File | Role |
|---|---|
| `mobse.f` | One binary, writes data files. BSE's `bse.f` |
| `mosse.f` | One single star. SSE's `sse.f` |
| `popsyn.f` | A population of binaries. BSE's `popbin.f` |
| `evolv2.f` | Binary evolution loop |
| `evolv1.f` | Single star evolution loop |

## The physics that makes it MOBSE rather than BSE

| File | Holds |
|---|---|
| `mlwind.f` | **Mass-loss rates, metallicity dependent** |
| `eddington.f` | **The Eddington factor**, the mechanism of Giacobbo, Mapelli & Spera 2018 |
| `kick.f` | **Natal kicks**, the subject of Giacobbo & Mapelli 2020 |
| `fallback.f` | Fallback onto the proto-remnant, setting remnant mass |
| `pisn.f` | **Pair and pulsational pair instability**, the upper mass gap |
| `comenv.f` | Common envelope, using `alpha1` and `lambda` |
| `BHspin.f` | **Black hole spins** |
| `NSspin.f`, `NSspinup.f` | Neutron star spins and spin-up |
| `WRspinup.f` | Wolf-Rayet spin-up |

## Inherited stellar evolution machinery

| File | Holds |
|---|---|
| `star.f`, `hrdiag.f` | Stellar tracks and the HR diagram position |
| `zcnsts.f`, `zfuncs.f` | Metallicity-dependent fitting coefficients |
| `mrenv.f`, `corerd.f`, `dgcore.f` | Envelope and core structure |
| `gntage.f` | Age of a giant given its core mass |
| `mix.f` | Stellar mergers |
| `rl.f` | Roche lobe radius |
| `instar.f`, `deltat.f` | Initialisation and timestep selection |
| `ran3.f` | Random numbers, seeded by `idum` |
| `spectrum.f` | Spectral output |

## `input/`

| File | Role |
|---|---|
| `binary.in` | One binary. **Positional, five lines, no keywords** |
| `single.in` | One star |
| `popsyn.in` | `N`, then `index m1 m2 period ecc Z max_time` per line |
| `popsyn_const.in` | The flag block for a population run |
| `const_mobse.h` | **Compile-time** parameters; changing these needs a rebuild |
| `zdata.h` | Metallicity coefficient tables |
| `spectrum.in` | Spectral output configuration |

**Note the split: `const_mobse.h` is compiled in, the `.in` files are read at run time.**
The README calls the parameter file `const_bse.h`, and the file in the tree is
`const_mobse.h`. Trust the tree.

## The `binary.in` column order

```
line 1   m_zams1  m_zams2  max_time  period  type1  type2  Z  ecc
line 2   neta  bwind  hewind  alpha1  lambda
line 3   ceflag  tflag  ifflag  wdflag  bhflag  nsflag  piflag  spinflag
         baveraflag  mxns  idum
line 4   pts1  pts2  pts3
line 5   sigma1  sigma2  beta  xi  acc2  epsnov  eddfac  gamma
```

Shipped values: `alpha1 = 0.1`, `lambda = 0.1`, `sigma1 = sigma2 = 265.0`, `mxns = 3.0`,
`eddfac = 1.0`, `pts = 0.05, 0.01, 0.02`, and on line 1 a `24.8 + 20.0` solar mass pair at
`Z = 0.0016`. Below the comment block the file carries three commented alternative first
lines, the most massive being `69.4 + 37.4` at `Z = 0.0002` and `e = 0.49`.

**Line 3's shipped values are `bhflag = 3`, `nsflag = 2`, `piflag = 1`, `spinflag = 4`,
`baveraflag = 0`.** Those five integers select the remnant-mass, pair-instability and spin
prescriptions, and they are the model.

## Reading order

1. The README's annotated file list, for what diverges from BSE
2. `input/binary.in`, with its comment block
3. `mlwind.f` and `eddington.f`
4. `kick.f` and `fallback.f`
5. `comenv.f`, then `BHspin.f`
