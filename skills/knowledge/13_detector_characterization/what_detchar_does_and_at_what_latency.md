---
id: what-detchar-does-and-at-what-latency
title: Detector characterisation is three jobs at three latencies, and confusing them is the usual error
layer: 13_detector_characterization
version: 0.1.0
maturity: provisional
primary_source: arXiv:2210.15634
secondary_sources: ["arXiv:2210.15633", "arXiv:2204.03566", "arXiv:1410.7764", "arXiv:1908.11170"]
source_equations: []
requires:
  - data-quality-vetoes-and-the-marginal-event
  - environmental-coupling-and-event-validation
used_by: []
checks:
  - scripts/check_detchar_workflow.py
---

## Purpose

"Detector characterisation" names a set of activities that share a group and not a
timescale. Its three jobs run online, within minutes and offline, with different
deadlines, error tolerances and consumers, and a statement from one latency does not
stand in for another.

## The three latencies

`DCT` states the structure plainly: DetChar activities "operate at various latencies (from
near real-time to vet the public alerts to offline analyses)", and `DCO4` gives the same
division for LIGO and Virgo together.

| latency | job | consumer |
|---|---|---|
| Online | tag data so search pipelines can analyse it in real time | the searches |
| Minutes | vet a public alert, "few tens of minutes at most" | astronomers pointing telescopes |
| Offline | define the final dataset and the final event list | the catalogue |

These produce different answers about the same second of data, and all three are
correct: the online tag is what was known then, the offline flag what is known now.
The question "was the data good at time T" therefore needs a latency. A public alert retracted after
quick vetting is the next stage doing its job, not a contradiction of the online tag.

Checked in `scripts/check_detchar_workflow.py`: `check_the_three_latencies_are_ordered_and_distinct`,
`check_later_stages_have_strictly_more_information`.

## The full span, from hardware to catalogue

`DCT` also states the range: DetChar activities "take place during each phase of the
operation of the instruments (upgrade, tuning and optimization, data taking)" and "are
required at all steps of the dataflow (from data acquisition to the final list of GW
events)".

The span begins at instrument hardware and ends at a published catalogue;
`skills/knowledge/07_detection_and_inference/search_pipeline_architecture.md` covers only
the middle of it.

## Tools and results are separate papers

The Virgo O3 documentation was split into two companion articles, `DCT` for the tools and
`DCR` for the results. A DetChar tool is reusable across runs and instruments, while a
result is specific to a run.

`DCT`'s tool categories list what the work consists of:

- data access and bookkeeping
- global monitoring of the instruments and of the data processing
- studies of the global properties of the noise
- identification and follow-up of noise features, transient and continuous
- quick processing of the public alerts

Two of the five are bookkeeping and monitoring, a proportion invisible in the physics
literature.

Checked in `scripts/check_detchar_workflow.py`: `check_tools_and_results_were_split_deliberately`,
`check_the_tool_categories_are_mostly_not_physics`.

## The historical baseline, and the public-facing one

`S6` characterises the LIGO detectors in 2009 to 2010, before any detection, and supplies
the frame used throughout `13_detector_characterization`: sensitivity "limited by a
combination of noise sources inherent to the instrumental design and its environment,
often localized in time or frequency, that couple into the gravitational-wave readout".

"Localized in time or frequency" is the taxonomy. Transients get vetoes, per
`data_quality_vetoes_and_the_marginal_event.md`; persistent lines get notched, per
`skills/software/pygwb/SKILL.md` and the continuous-wave codes.

Checked in `scripts/check_detchar_workflow.py`: `check_the_noise_taxonomy_partitions_by_localisation`.

`GUIDE` is the public-facing counterpart, written to explain detector noise and the
analysis to a broad scientific audience and to "address concerns that have been raised
about various properties of LIGO-Virgo detector noise and the correctness of our analyses".
It was written because the noise properties were publicly disputed: the detection
argument rests on characterisation that had to be made legible to outsiders.

## Assumptions and domain of validity

1. `DCT` and `DCR` are Virgo O3. LIGO's organisation is similar and not identical;
   `DCO4` covers both.
2. The latency boundaries are approximate. "Few tens of minutes at most" is `DCO4`'s
   phrasing for alert vetting.
3. `S6` predates the advanced detectors and is included for the taxonomy, not for its
   numbers.
4. `GUIDE` is a response document as well as a review, and its framing reflects that.
5. Nothing here is a list of noise sources. Those are instrument- and run-specific and
   live in the papers.
6. The tool categories are `DCT`'s own, not a derived taxonomy.

## Failure modes

1. **Quoting an online data-quality tag as the final word**, or the reverse.
2. **Reading an alert retraction as a failure.** Quick vetting is a stage, and retraction is
   that stage working.
3. **Assuming a DetChar result transfers between instruments or runs.** Tools transfer;
   results do not, which is why they were published separately.
4. **Treating "detector characterisation" as a data-analysis activity.** It starts at the
   hardware.
5. **Expecting the same veto configuration across searches.** They are search-specific.
6. **Using `S6`-era noise-source lists for advanced detectors.**
7. **Assuming the final event list is the online candidate list.** They differ by design.

## Boundary of this source

This file takes the latency structure and tool categories from `DCT`, the results and tools
split from `DCR`, the LIGO-Virgo joint framing and the alert-vetting timescale from `DCO4`,
the noise taxonomy from `S6`, and the public-response framing from `GUIDE`. Not used: every
specific tool, every specific noise source, the O3 performance figures in `DCR`, the O4
preparation list in `DCO4`, and the analysis descriptions in `GUIDE`.

## Source

`DCT`: Acernese, F. *et al.* (Virgo Collaboration) (2023). "Virgo Detector Characterization
and Data Quality: tools." *Classical and Quantum Gravity* **40**, 185006.
arXiv:2210.15634v2. Open access preprint.

`DCR`: Acernese, F. *et al.* (Virgo Collaboration) (2023). "Virgo Detector Characterization
and Data Quality: results from the O3 run." *Classical and Quantum Gravity* **40**, 185005.
arXiv:2210.15633v2. Open access preprint.

`DCO4`: Arnaud, N. (2022). "LIGO-Virgo detector characterization and data quality
(DetChar): from the O3 performance to the O4 preparation." arXiv:2204.03566v1. Open
access preprint.

`S6`: The LIGO Scientific Collaboration and The Virgo Collaboration (2015).
"Characterization of the LIGO detectors during their sixth science run." *Classical and
Quantum Gravity* **32**, 115012. arXiv:1410.7764v2. Open access preprint.

`GUIDE`: The LIGO Scientific Collaboration and the Virgo Collaboration (2020). "A guide to
LIGO-Virgo detector noise and extraction of transient gravitational-wave signals."
*Classical and Quantum Gravity* **37**, 055002. arXiv:1908.11170v3. Open access
preprint.

Software: `skills/software/gwcelery/`'s `detchar.py` is the online tagging and alert-vetting
path, `skills/software/iDQ/` and `skills/software/pyomicron/` are tools of the kind `DCT`
catalogues.
