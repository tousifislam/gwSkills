# Contributing to gwSkills

## The copyright rule, read this first

The standard GW texts are commercial and copyrighted. Do not paste extracted
text, close paraphrase, or cropped equation images into a skill.

What is fine, and is how every existing skill was written:

- **The equations themselves.** Mathematical facts are not copyrightable.
- **Original prose you wrote**, explaining what the equation means and how it goes
  wrong.
- **Precise citations**: a numbered equation in a named section, not "see chapter 3".

Prefer open-licensed sources where
they exist; Blanchet's *Living Reviews* article on post-Newtonian theory is open
access and is the canonical reference for PN phasing.

Public sources only. Nothing from collaboration-internal wikis or unreleased data.

A skill may cite a commercial textbook to document that textbook's convention, where the
disagreement between sources is the subject. It may not take a textbook as the reference
from which its physics is assembled. Knowledge layers are built from open sources only,
one primary anchor per layer.

Check the version you are citing. Published versions and arXiv versions
diverge, and the DOI usually resolves to the published one. Flanagan & Hughes
(2005) is the working example: the journal version and arXiv v1 and v2 print the
quadrupole formula, Eq. (4.23), with the trace removal missing. If a source has an
erratum, say so in `references/sources.md`, and write a check that asserts the
difference.

## The benchmark firewall

gwSkills and gwBenchmarks are both public and target overlapping physics. If skills
teach benchmark tasks, benchmark scores inflate.

Skills carry task-general knowledge. They never carry benchmark-specific
recipes.

| Allowed | Not allowed |
|---|---|
| How the FD mismatch is defined and what `f_low` does to it | A procedure tuned to score well on Waveform Bench |
| Which spin convention LAL uses | Fitted coefficients for a benchmark's reference model |
| Why `<F+^2>` is `1/5` only after averaging over `psi` | Anything keyed to a benchmark's dataset or split |

If a proposed skill would raise a gwBenchmarks score without making its reader more
competent in general, it does not belong here. When in doubt, ask in the PR.

## What a skill must contain

1. **`SKILL.md`** with YAML frontmatter carrying `name`, `description`, `version`,
   `maturity`, `sources`, and `related`. The `description` should say *when to load
   this*, not just what it covers.
2. **A citation for every factual claim**, with the equation number. Not "as is well
   known", not "standard results give".
3. **A runnable check for every behavioural claim.** Anything you assert about how
   LALSuite, PyCBC, or a waveform model behaves must be reproduced by
   `scripts/check_*.py`. Claims you cannot check get marked, not asserted.
4. **`references/sources.md`** with full bibliographic citations, and a "Still
   needed" section naming what the skill does not yet settle.
5. **A failure-modes section.** If you cannot name three errors the skill prevents,
   reconsider whether the content is procedural knowledge or a summary.
6. **A boundary section**, for knowledge files. Name what the source does *not*
   settle and which layer picks it up. Without it, an agent will extrapolate past
   the source's validity range using the source's authority.

## What an idea must contain

`skills/ideas/` has its own contract. The full schema is
[`skills/ideas/SCHEMA.md`](skills/ideas/SCHEMA.md). What matters most:

1. **The size of the gap, derived here and checked.** The white paper establishes *that*
   the community considers something open; your file establishes *how far*. If you cannot
   produce a number, you are writing a summary.
2. **A community document as the source.** A white paper or working-group review, not an
   ordinary paper arguing that its own subject is important. This distinction is the
   basis of `statement_strength`: a paper proposing a method is not evidence that the
   field regards the problem as open.
3. **A `statement_strength`**, from the fixed vocabulary, validated by a check.
   If nobody has proposed the idea and it follows from what you wrote, it is
   `agent-generated-hypothesis`. Nine existing files carry at least one claim marked
   that way.
4. **An `Epistemic status` section** separating what the source says from what you
   derived, sentence by sentence where the two are mixed. Like the boundary section of a
   knowledge file, it stops a reader from attributing your reasoning to the paper's
   authority.
5. **`requires:` and `software:` that resolve.** Every entry must name a knowledge `id:`
   or a real directory in `skills/software/`.
6. **A `How you would know you succeeded` section.** The measurement that would settle it.

Do not rank the problems or recommend what anyone should work on. The tree records what is
open, how far, and which routes exist.

## What a software map must contain

`skills/software/` has its own contract. A map carries no physics claims and needs no
citations, because its subject is a codebase rather than a result. What it needs instead:

1. **`CODEMAP.md`**, written from the repository rather than from its documentation.
   Structure, then a module guide, then dependencies, then a working entry point.
2. **`SKILL.md`** with frontmatter carrying `name` (matching the directory),
   `description` (saying *when to load this*), `version`, `maturity`, `kind`, `domain`,
   `package`, `mapped_against`, `repository`, `repository_access`, `pypi`,
   `documentation` and `related`. `domain` is an inline list from the vocabulary in
   [`skills/software/README.md`](skills/software/README.md#domain-tags), primary tag
   first; a new tag means adding it to that table and to the check together.
3. **A forge URL and a PyPI answer**, in the frontmatter and echoed in the Links table.
   `repository` points at GitHub, GitLab, Bitbucket or LIGO GitLab; `pypi` is either the
   project URL or `none`, and the Links row then says *not on PyPI*. Verify the URLs
   resolve rather than assuming the obvious one exists.
4. **A `mapped_against` field naming the version and date you actually read**, not the
   latest release or what the README claims.
5. **Repository-relative paths only.** No home directory, no environment name, no
   `sys.path` from your laptop. A check enforces this, because the failure is invisible
   to whoever introduced it.
6. **A `Falling back to exploration` section** pointing at
   `skills/software/EXPLORATION.md`, with the version-check command for that package.
7. **A conventions-and-traps section.** If you cannot name a way the package is quietly
   misused, you have not finished reading it.

The benchmark firewall applies here too. A map may say that `pycbc.filter.match` exists
and what its arguments mean. It may not carry a recipe tuned to a benchmark task.

## Style

- No em dashes. Commas, or restructure.
- One statement per line in Python. PEP 8.
- State the fact first, then the citation. The citation is secondary information.
- Where the field disagrees, present the disagreement. Do not standardize on your
  group's choice.

## Checks are the contract

```
python run_checks.py
```

Everything must pass before a PR is merged. A check that fails means either the
skill text is wrong or the software changed, and either needs resolving.

Write checks that would catch the error the skill warns about. The strongest checks
in this repository assert a *difference* rather than an agreement:

- `antenna_patterns_and_network_geometry.md` asserts a sky average differs from the
  naive `1/5`.
- `check_quadrupole_erratum.py` asserts that the published and corrected forms of
  Flanagan & Hughes Eq. (4.23) differ off axis and agree on axis, which is why the
  error survived refereeing.
- `check_tt_projector.py` asserts that a plausible misreconstruction of the
  projector fails for every propagation direction.
- `check_accuracy_gap.py` asserts that LISA's accuracy shortfall factorises exactly
  into `(1000/25)^2 x 10`, to machine precision rather than approximately.
- `check_marginalization.py` takes the loud limit at `rho = 1e12` rather than tabulating
  it, because the saturation the file describes is asymptotic and a table of three
  signal-to-noise ratios cannot distinguish an asymptote from a coincidence.

Several existing files had text errors caught by their own checks on first run. Three from
the ideas tree: the maximum non-spinning recoil escapes a globular cluster for every mass
ratio below `0.84`, not merely for "unequal" ones; the confusion-foreground crossing is
`1.09` mHz, not `1.2`; and the overtone resolvability penalty is `26`, not `27`. In each
case the check was written first and the prose was corrected to it.

For knowledge layers, derive rather than transcribe. `check_gauge_invariants.py`
builds the decomposition from its definition and derives the invariance, so a
transcription error in the knowledge file surfaces as a failing check rather than
as a check that faithfully reproduces the mistake.

## Review and credit

Each skill records its authors and its reviewers. Contributions are citable, and
the intent is that a project paper carries the contributor list. A skill needs at
least one domain reviewer before its maturity tag can move above
`contributed-unreviewed`.

## Versioning

Semantic, per skill. Bump the minor version for new content, the patch version for
corrections. Do not silently change a claim: if a skill was wrong, the correction
is a version bump and a note, because someone may have cited the old version in a
methods section.
