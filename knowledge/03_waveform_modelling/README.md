# Layer 03: Waveform modelling

Eight knowledge files, 32 checks, all passing. Anchored on the LISA Consortium
Waveform Working Group white paper, arXiv:2311.01300v3.

This layer answers a different kind of question from layers 01 and 02. Those
derive physics. This one carries the **engineering judgement that connects a
waveform model to an analysis**: how accurate a model has to be, what an
inaccurate one costs, which formalism applies where, and why LISA cannot be
treated as a scaled-up ground-based problem.

## Files

| File | Source | Exists to prevent |
|---|---|---|
| `waveform_accuracy_requirements.md` | LWG 3.2 | Quoting one accuracy number for all LISA sources |
| `fitting_factor_and_detection_rate.md` | LWG 3.2.1, Eq. (6) | Reading a high fitting factor as evidence of an accurate model |
| `modelling_approach_domains.md` | LWG 4, Fig. 2 | Treating PN and PM as the same expansion |
| `lisa_analysis_regime.md` | LWG 3.1, Eq. (5) | Scaling ground-based analysis practice to LISA |
| `effective_one_body_foundations.md` | BD IV, V, (4.22)-(5.6) | Assuming EOB adds physics rather than resumming it |
| `eob_waveform_models.md` | RB, RIE | Trusting `GetApproximantFromString` without round-tripping |

## The criteria, in one place

```
single source        1 - M  <~  1 / SNR^2
population of N_s    1 - M  <~  1 / ( N_s SNR^2 )
detection rate       scales as F^3
```

For MBHBs, `O(10)` sources at `O(1000)` SNR gives a mismatch target of `1e-7`.
**[verified]** But `LWG` says plainly that these thresholds "are likely to be much
too conservative for many applications", and that requirements must be established
per science goal. At the other end, **2PN waveforms already suffice for 90 percent
of LISA-relevant stellar-origin black hole binaries.** The spread is four orders of
magnitude, and a single number for "LISA waveform accuracy" does not exist.

## The bridge

`effective_one_body_foundations.md` is the join this repository was missing. Layer
02 ends with a PN series that visibly fails near merger, and layer 04 begins with a
settled Kerr remnant; EOB spans them. **[verified]**: solving the effective metric
`A(u) = 1 - 2u + 2 nu u^3` gives a finite ISCO at every mass ratio, including
`nu = 0.25` where `knowledge/02_binary_dynamics/orbital_stability_criterion.md`
shows the 3PN criterion finds no ISCO at all.

And the reason is not what it looks like. At the equal-mass ISCO the EOB
deformation is **0.76 percent** of the leading term while the PN 3PN term is
**16 percent** and *growing* with order. **EOB wins by solving a finite function
exactly, not by having a bigger correction.**

## Three results worth the click

**The MBHB requirement is below what a standard match calculation can measure.**
Putting `LWG` Sec. 3.2.2 beside the discrete time-grid floor from
`knowledge/07_detection_and_inference/mismatch_in_practice.md`, the time-grid floor: the `1e-7` target is **17,000
times below** the default `pycbc.filter.match` floor of `1.7e-3`, and still **227
times below** the `2.3e-5` floor that sub-sample interpolation reaches. **[verified]**
Neither source states this; it follows from putting them side by side. A claim to
have met the MBHB requirement using a default `match` call is measuring the time
grid, not the waveform.

**A phase error converts to a mismatch as `delta_phi^2 / 24`.** `LWG` draws its
applicability figure in cumulative phase error and states its requirements in
mismatch, without connecting the two. Derived and verified here. Applying it to the
figure's own contours: `pi/4` is a mismatch of `2.6e-2` and `pi/16` is `1.6e-3`,
which support SNRs of only about **6 and 25**. Those contours describe modest-SNR
accuracy, not the regime the MBHB requirement lives in.

**A high fitting factor is compatible with a large parameter bias, and often
causes it.** The fitting factor maximizes over the model's full parameter vector,
so a model can recover a signal well at *wrong* parameters. Use the match at fixed
parameters to judge accuracy and the fitting factor to judge detectability; they
are different questions with requirements orders of magnitude apart.

## A note on the source

This is a **review**, not a primary source, and it is used for what a review does
best: criteria, taxonomy, and the statement of what makes the problem structurally
different. It is roughly 140 pages with over 100 contributors, and this layer
deliberately covers only Secs. 3 and the introduction to 4. The state of each
modelling approach, waveform acceleration, beyond-GR modelling and the LISA source
classes are all named in `references/sources.md` as not yet covered.

`LWG` sets no final requirements, and says so repeatedly. **Nothing in this layer
should be read as a LISA requirement.**

## Boundary

No quasi-normal modes or post-merger physics (LWG 4.4, layer 04). No LISA response
or time-delay interferometry, which `LWG` does not cover and which layer 06 will
need. `gw-detector-response` in this repository is explicitly the long-wavelength
ground-based case and does not apply to LISA.
