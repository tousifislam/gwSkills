# Sources for the scientific-practice tree

Four works, four statuses, recorded individually because the source policy this repository
inherits is enforced per entry rather than assumed.

| Source | Year | Status | Where to read it |
|---|---|---|---|
| Poincaré, *La Science et l'Hypothèse* | 1902 | **public-domain** | Project Gutenberg, Internet Archive |
| Pólya, *On Plausible Reasoning* | 1950 | **open-access** | ICM 1950 Proceedings Vol. 1, 739, at `mathunion.org` |
| Wigner, *Unreasonable Effectiveness* | 1960 | copyrighted-readable | *Comm. Pure Appl. Math.* **13**(1), 1 |
| Medawar, *Is the Scientific Paper a Fraud?* | 1963 | copyrighted-readable | *The Listener* **70**, 377 |
| Anderson, *More Is Different* | 1972 | copyrighted-readable | *Science* **177**(4047), 393 |
| Dirac, *The Relation between Mathematics and Physics* | 1939 | copyrighted-readable | *Proc. Roy. Soc. Edinburgh* **59**, 122 |
| Chandrasekhar, Nobel Lecture | 1983 | **open-access** | `nobelprize.org` |
| Popper, *Ein Kriterium des empirischen Charakters theoretischer Systeme* | 1932 | copyrighted-readable | *Erkenntnis* **3**, 426; DOI 10.1007/bf01886434 |
| Kuhn, *Historical Structure of Scientific Discovery* | 1962 | copyrighted-readable | *Science* **136**(3518), 760; DOI 10.1126/science.136.3518.760 |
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

## Two commercial books, re-anchored rather than excluded

**Chandrasekhar, *Truth and Beauty*** (University of Chicago Press) and **Pólya, *How to
Solve It*** (Princeton University Press) were the obvious sources for two entries here and
are **commercial books**. `source_status: commercial-excluded` fails this tree's check, so
neither could anchor a file, exactly as a standard graduate textbook was previously removed
from this repository entirely.

**Both were re-anchored on open primary sources by the same authors, and in both cases the
open source turned out to be the better one.**

**Chandrasekhar** is now anchored on his **1983 Nobel Lecture**, freely published by the
Nobel Foundation. It closes by arguing that the simple is the seal of the true, and it
argues it **through black holes**: a single two-parameter family describing every
stationary black hole exactly, and the unexpected exact solvability of the standard
equations of mathematical physics in that spacetime. *Truth and Beauty* makes the aesthetic
case in general; the lecture makes it about the objects this repository is built on, which
is more useful here and more checkable.

**Pólya** is now anchored on **On Plausible Reasoning**, his address to the 1950
International Congress of Mathematicians, whose proceedings the International Mathematical
Union publishes freely. *How to Solve It* is about finding a solution; the address is about
the asymmetry between refutation and confirmation, which is the distinction this
repository's entire test discipline rests on. **That is a closer fit, not a substitute.**

Availability was verified before either was written, per the rule below rather than after.

**The general point.** A commercial source being the best-known statement of an idea does
not make it the only statement. Re-anchoring cost two searches and improved both entries,
which is the same outcome as when a polarization convention was moved from a textbook onto
`ABCF`.

## Two more canonical works, re-anchored the same way

**Popper, *The Logic of Scientific Discovery*** (Routledge) and **Kuhn, *The Structure of
Scientific Revolutions*** (University of Chicago Press) are commercial books and were
refused for the same reason as Chandrasekhar's and Pólya's.

**Popper** is anchored on his **1932 note in *Erkenntnis***, two pages, which states the
demarcation criterion two years before *Logik der Forschung*. It is the earlier and more
citable statement of the same idea.

**Kuhn** is anchored on his **1962 paper in *Science***, published the same year as the
book and narrower: it argues only that discovery is a process rather than an event, which
is exactly the claim its entry needs, and it leaves the paradigm framework aside.

**Four re-anchorings now, four improvements.** In every case the journal source was
narrower, more citable and a better fit than the famous book. That is enough of a pattern
to treat the commercial-source rule as a feature: it forces a search that has so far always
found something better.

**A source erratum, recorded per this repository's practice.** The Crossref metadata for
the Popper note renders its title with long-s OCR artefacts, as *"Ein Kriterium des
empirifchen Charakters theoretifcher Syfteme"*. The correct reading is *empirischen* and
*theoretischer Systeme*. A metadata error propagates into every citation that copies it.

## Still needed

- **Weinberg** on how theoretical physics develops, for which an open lecture or essay is
  needed rather than a trade book.
- **Heisenberg**, *Physics and Philosophy*, and **Schrödinger**, *Science and Humanism*.
  Both are commercial volumes and would need the same re-anchoring treatment as
  Chandrasekhar and Pólya.
- **Dyson** on styles of mathematical and theoretical science.

Each needs its status established **before** ingestion, not after. That rule has now been
followed twice and it changed the outcome both times.
