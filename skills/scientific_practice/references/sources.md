# Sources for the scientific-practice tree

Four works, four statuses, recorded individually because the source policy this repository
inherits is enforced per entry rather than assumed.

| Source | Year | Status | Where to read it |
|---|---|---|---|
| Poincaré, *La Science et l'Hypothèse* | 1902 | **public-domain** | Project Gutenberg, Internet Archive |
| Einstein, *On the Method of Theoretical Physics* | 1933 | copyrighted-readable | OUP; *Philosophy of Science* **1**(2), 163 |
| Platt, *Strong Inference* | 1964 | copyrighted-readable | *Science* **146**(3642), 347 |
| Feynman, *Cargo Cult Science* | 1974 | copyrighted-readable | `calteches.library.caltech.edu` |

**`copyrighted-readable` means readable at a stable public location and still in
copyright.** Those entries cite and never transcribe; `scripts/check_practice.py` enforces
a limit on quoted spans.

The Einstein status is the least clean of the four. The lecture was delivered in 1933 and
Einstein died in 1955, so in life-plus-seventy jurisdictions it has entered the public
domain, while the published editions carry their own rights. **It is recorded as
`copyrighted-readable`, the more restrictive reading**, because the cost of being wrong in
that direction is nothing and the cost in the other direction is a policy violation.

## Deliberately not used

**Chandrasekhar, *Truth and Beauty: Aesthetics and Motivations in Science*** (University of
Chicago Press) and **Pólya, *How to Solve It*** (Princeton University Press).

Both are strong candidates for this tree on content. Both are **commercial books**, and
`README.md` states that commercial texts are private cross-checking references only, a rule
that previously removed a standard graduate textbook from this repository entirely.
`source_status: commercial-excluded` fails the check, so neither can anchor an entry as it
stands.

**Both are reachable by re-anchoring.** Chandrasekhar's Nobel lecture and his journal
essays on beauty in science are open; the heuristics associated with Pólya, work backwards,
change the representation, solve a simpler problem, are ideas rather than expression, and
`CONTRIBUTING.md` already draws that line for equations. **Doing that properly means
finding the open source and building from it**, which is what was done when a polarization
convention was re-anchored from a textbook onto `ABCF`, and it has not been done here yet.

## Still needed

- **Medawar**, *Is the Scientific Paper a Fraud?* (1963). The argument that a paper's
  structure misrepresents the reasoning that produced it. **This repository is an unusually
  direct test of it**, since the files present clean derived results and the commit
  messages record the wrong turns, and both are in the same object.
- **Wigner**, *The Unreasonable Effectiveness of Mathematics in the Natural Sciences*
  (1960), *Comm. Pure Appl. Math.* **13**, 1.
- **Anderson**, *More Is Different* (1972), *Science* **177**, 393. Reductionism against
  emergence, which layer 03's modelling-approach hierarchy is a working example of.
- **Dirac** on mathematical beauty, for which an open lecture or journal source is needed
  rather than a collected volume.

Each needs its status established before ingestion, not after.
