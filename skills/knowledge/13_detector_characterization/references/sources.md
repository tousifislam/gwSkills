# Sources for layer 13

Fifteen papers were supplied for this layer, in five groups. **Seven knowledge files use
eleven of them.** The four not yet used are recorded at the end, with what they would
carry.

## Detector characterisation and data quality

### `DQV`
The LIGO Scientific Collaboration and the Virgo Collaboration (2018). "Effects of Data
Quality Vetoes on a Search for Compact Binary Coalescences in Advanced LIGO's First
Observing Run." *Class. Quantum Grav.* **35**, 065010. arXiv:1710.02185v4. **Open access
preprint.**

The only place the collaboration published a before-and-after false alarm rate for the
same event. Used for the whole of `data_quality_vetoes_and_the_marginal_event.md`.

### `DCT` and `DCR`
Acernese, F. *et al.* (Virgo Collaboration) (2023). "Virgo Detector Characterization and
Data Quality: tools", *Class. Quantum Grav.* **40**, 185006, arXiv:2210.15634v2; and
"... : results from the O3 run", **40**, 185005, arXiv:2210.15633v2. **Open access
preprints.**

Companion papers, split deliberately into reusable tools and run-specific results. Used
for the latency structure and the tool categories in
`what_detchar_does_and_at_what_latency.md`.

### `DCO4`
Arnaud, N. (2022). "LIGO-Virgo detector characterization and data quality (DetChar): from
the O3 performance to the O4 preparation." arXiv:2204.03566v1. **Open access preprint.**

A Moriond proceedings covering LIGO and Virgo jointly. Used for the three-latency division
and the alert-vetting timescale.

### `S6`
The LIGO Scientific Collaboration and The Virgo Collaboration (2015). "Characterization of
the LIGO detectors during their sixth science run." *Class. Quantum Grav.* **32**, 115012.
arXiv:1410.7764v2. **Open access preprint.**

Pre-detection era, included for the taxonomy rather than the numbers: noise "often
localized in time or frequency", which is the split between vetoes and notches.

### `GUIDE`
The LIGO Scientific Collaboration and the Virgo Collaboration (2020). "A guide to
LIGO-Virgo detector noise and extraction of transient gravitational-wave signals."
*Class. Quantum Grav.* **37**, 055002. arXiv:1908.11170v3. **Open access preprint.**

Written for a broad scientific audience, and explicitly to address publicly raised concerns
about the noise properties. Used for that framing only.

### `GW150914DQ`
The LIGO Scientific Collaboration and the Virgo Collaboration (2016). "Characterization of
transient noise in Advanced LIGO relevant to gravitational wave signal GW150914."
*Class. Quantum Grav.* **33**, 134001. arXiv:1602.03844v3. **Open access preprint.**

Used for its exclusion conclusion in `environmental_coupling_and_event_validation.md`.

## Environmental noise

### `ENV`
Nguyen, P., Schofield, R. M. S., Effler, A., Austin, C., Adya, V. *et al.* (2021).
"Environmental Noise in Advanced LIGO Detectors." *Class. Quantum Grav.* **38**, 145001.
arXiv:2101.09935v2. **Open access preprint.**

Used for the ratio criterion, the two uses of the monitoring array, and the role in event
validation.

## Detector performance and noise budgets

### `ALIGO`
The LIGO Scientific Collaboration (2015). "Advanced LIGO." *Class. Quantum Grav.* **32**,
074001. arXiv:1411.4547v1. **Open access preprint.**

The design paper. Used for the topology, the factor of ten near `100 Hz`, and the move of
the low-frequency wall from `40` to `10 Hz`.

### `O3P`
Buikema, A., Cahillane, C., Mansell, G. L. *et al.* (LIGO Instrument Science) (2020).
"Sensitivity and Performance of the Advanced LIGO Detectors in the Third Observing Run."
*Phys. Rev. D* **102**, 062003. arXiv:2008.01301v2. **Open access preprint.**

Used twice: for duty factors and BNS ranges in
`duty_factor_and_coincident_observing_time.md`, and for the O3 upgrade list in
`the_noise_budget_and_where_sensitivity_comes_from.md`.

## Calibration

### `CALV`
Virgo Collaboration (2022). "Calibration of Advanced Virgo and reconstruction of detector
strain h(t) during the Observing Run O3." *Class. Quantum Grav.* **39**, 045006.
arXiv:2107.03294v3. **Open access preprint.**

The primary source for `calibration_uncertainty_and_what_it_biases.md`: `5%` amplitude,
`35 mrad` phase, `10 us` timing, frequency independent over `20` to `2000 Hz` with an
exception near `50 Hz`, and the photon calibrator as reference.

### `CAL15`
The LIGO Scientific Collaboration (2017). "Calibration of the Advanced LIGO detectors for
the discovery of the binary black-hole merger GW150914." *Phys. Rev. D* **95**, 062003.
arXiv:1602.03845v2. **Open access preprint.**

Used for the LIGO O1 budget, `< 10%` in magnitude and `< 10` degrees in phase over `20 Hz`
to `1 kHz`.

### `CALLL`
Wade, M., Betzwieser, J., Bhattacharjee, D. *et al.* (2025). "Toward Low-Latency,
High-Fidelity Calibration of the LIGO Detectors with Enhanced Monitoring Tools."
arXiv:2508.08423v2. **Open access preprint.**

Used for the latency axis and the frame-type consequence.

## Detector physics

### `QMT`
Danilishin, S. L. and Khalili, F. Ya. (2012). "Quantum Measurement Theory in
Gravitational-Wave Detectors." *Living Rev. Rel.* **15**, 5. arXiv:1203.1706v2. **Open
access.**

Used for the two quantum noises, the standard quantum limit and its surmountability.

### `ITGW`
Bond, C., Brown, D., Freise, A. and Strain, K. (2016). "Interferometer Techniques for
Gravitational-Wave Detection." *Living Rev. Rel.* **19**, 3. arXiv:0909.3661v3. **Open
access.**

A 207-page textbook-style review. **Barely used**: only the point that the optical topology
shapes the response deliberately. It is the largest untapped source in this layer.

## What each source still holds

**This layer is a first increment and the sources are far from exhausted.**

| Source | Not yet used |
|---|---|
| `ITGW` | Essentially all of it: cavity theory, modal expansion, sideband treatment, the `Finesse` examples |
| `QMT` | The linear measurement formalism, two-photon formalism, and the specific SQL-evasion schemes |
| `ALIGO` | Suspension and isolation design, optical layout specifics |
| `O3P` | The per-detector limiting-noise discussion, which is the noise budget proper |
| `ENV` | The individual coupling measurements and the noise sources tracked down |
| `DCT`, `DCR` | Every specific tool, and the O3 Virgo results |
| `GUIDE` | Its analysis descriptions and its responses to specific claims |
| `CALV`, `CAL15` | The calibration method itself, and the systematic-error methodology |
| `S6` | The S6-era noise sources |

**No file in this layer derives an individual noise curve**, which is the largest single
gap and would need `O3P` and `ITGW` read together.
