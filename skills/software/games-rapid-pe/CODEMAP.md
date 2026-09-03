# games-rapid-pe: module guide

**Provenance.** Read at commit `f60badf`, 2024-10-08, on 2026-09-02. **If the code in front
of you disagrees with this map, the code wins.** This is a reproduction package, not a
library: there is no installable module and the sampler lives in PyCBC.

## Layout

| Path | Role |
|---|---|
| `precalc_mapping/` | **Stage one**: bank construction and prior-volume mapping |
| `example_bns/` | **Stage two**: one simulated binary neutron star, end to end |
| `fig1.png` | The paper's figure |
| `README.md` | The abstract, links, licence |

## `precalc_mapping/`

| File | Role |
|---|---|
| `bank.ini` | Prior volume and bank parameters |
| `bank.sh` | Generates a template bank tiling that volume |
| `map.py` | **Precalculates how the prior volume maps to each template** |
| `map.sh` | Driver for the above |
| `o3psd.txt` | The O3 power spectral density used |
| `README.txt` | Two-step description |

**`map.py` is the only substantive Python in the repository.**

The `README.txt` notes the bank priors are reused as the overall priors of the space,
"although not required".

## `example_bns/`

| File | Role |
|---|---|
| `run.sh` | **The five steps** |
| `get.sh` | Downloads the precalculated mapping via `gdown` |
| `injection.ini` | The simulated signal |
| `prior.ini` | Priors for inference |
| `o3asd.txt` | Amplitude spectral density |
| `requirements.txt` | `gdown`, and `pycbc` from git master |
| `test1.png` | Recovery plot |
| `README.txt` | The five steps in prose |

### `run.sh`, in order

1. Fetch the mapping file if absent
2. `pycbc_create_injections` with `injection.ini`, `--ninjections 1 --seed 10`
3. `pycbc_inference`, which simulates the data internally and runs the sampler
4. **A separate script reconstructs marginalized parameters**
5. Plot

`export OMP_NUM_THREADS=1` at the top.

## Reading order

1. `README.md`, for the efficiencies
2. `precalc_mapping/README.txt`, then `map.py`
3. `example_bns/run.sh`
4. PyCBC itself, for the sampler
