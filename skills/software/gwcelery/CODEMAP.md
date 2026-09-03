# gwcelery: module guide

**Provenance.** Read at commit `ef971a8`, 2026-09-01, on 2026-09-02. A Celery application:
workers, a broker, beat schedules. **If the code in front of you disagrees with this map,
the code wins**, and this package changes materially between observing runs.

## Layout

| Path | Role |
|---|---|
| `src/gwcelery/tasks/` | **The pipeline**, one module per stage |
| `src/gwcelery/conf/` | Per-environment configuration |
| `src/gwcelery/kafka/`, `igwn_alert/` | Alert transport |
| `src/gwcelery/tools/`, `util/` | |
| `src/gwcelery/templates/`, `static/` | The web view |
| `src/gwcelery/sentry/` | Error reporting |
| `src/gwcelery/data/` | Packaged data |
| `doc/`, `Dockerfile`, `cron.sh` | |

## `tasks/`, by stage

### Ingest and clustering

| Module | Role |
|---|---|
| `gracedb.py` | The GraceDB client tasks |
| `superevents.py` | **Cluster pipeline triggers into one superevent** |
| `core.py` | Task base classes and orchestration primitives |

### Annotation

| Module | Produces |
|---|---|
| `bayestar.py` | The rapid sky map |
| `skymaps.py` | Sky map handling and plots |
| `em_bright.py` | `HasNS`, `HasRemnant` |
| `p_astro.py` | Probability the candidate is astrophysical |
| `mchirp_estimates.py` | Quick chirp-mass estimate |
| `gwskynet.py` | Machine-learned sky-map-based classification |
| `detchar.py` | Data-quality state, and vetoes |

### External coincidence

| Module | Role |
|---|---|
| `external_triggers.py` | Ingest GRB and neutrino alerts |
| `raven.py` | **Joint significance with an external trigger** |
| `external_skymaps.py` | External instrument localizations |

### Output

| Module | Role |
|---|---|
| `orchestrator.py` | **The sequence** |
| `circulars.py` | Draft GCN circular text |
| `alerts.py` | Send alerts |
| `rrt_utils.py` | Rapid response team support |
| `inference.py` | **Full parameter estimation**, later than the alert |

### Testing and infrastructure

| Module | Role |
|---|---|
| `first2years.py`, `first2years_external.py` | **Replay historical events** |
| `igwn_alert.py` | IGWN alert listener |
| `condor.py` | HTCondor submission |

## Reading order

1. `tasks/superevents.py`
2. `tasks/orchestrator.py`
3. `tasks/bayestar.py`, then `em_bright.py` and `p_astro.py`
4. `tasks/raven.py`
5. `tasks/circulars.py` and `alerts.py`
