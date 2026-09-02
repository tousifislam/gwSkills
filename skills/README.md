# skills

The skill set itself: three trees, and the reference list that covers them.

| | |
|---|---|
| [`knowledge/`](knowledge) | **What a quantity means.** Twelve layers of atomic, source-anchored physics, one file per result, with its assumptions, validity range and failure modes attached. |
| [`ideas/`](ideas) | **What is still open, and how far.** Thirty research problems from the community white papers, each with the size of its own gap derived and checked. |
| [`software/`](software) | **Where the code is.** One directory per package: what it is for, which module does which job, and which of its conventions will bite you. |
| [`REFERENCES.md`](REFERENCES.md) | Every source consulted, where each one landed, and the ones assessed and not used. |

All three trees are validated by `../run_checks.py`, which runs every check script and
verifies the frontmatter and cross-references of every knowledge and idea file.

```
python ../run_checks.py
```

## Why they are separate

Physics tells you what a number means. It does not tell you which function returns it, and
neither of those tells you whether the question is settled.

`skills/knowledge/07_detection_and_inference/mismatch_in_practice.md` establishes that
`pycbc.filter.match` has a discrete-grid floor near `1.7e-3`. The `pycbc` map in
`skills/software/` tells you that `pycbc.filter` is where `match` lives and what else is
in that module. Neither substitutes for the other, and an agent that has only one will
either compute the wrong thing or fail to find the right function.

## Why they are together

They cite each other, and the checks enforce it. A knowledge file that names a software
path is checked against the tree; a claim about how a package behaves was established by
running the package, not by reading its documentation. An idea's `requires:` must resolve
to knowledge that exists and its `software:` to a package that is mapped, so a research
route naming a package nobody has is a dead route and fails rather than reading well.
Splitting them would break the links that make any of them useful.

`ideas/` is where the two others meet. `skills/knowledge/03_waveform_modelling/waveform_accuracy_requirements.md`
gives LISA's `1e-7` mismatch target;
`skills/knowledge/10_numerical_relativity/catalogue_error_budgets.md` gives the `1e-4`
that simulations deliver. Neither file's job is to notice that the gap between them is a
factor of `1000`, and that it factorises exactly into signal-to-noise ratio squared times
the number of sources stacked, with nothing left over for physics.
`skills/ideas/waveform_modelling/lisa_waveform_accuracy_gap.md` is where that goes.

## The rules that hold across all three

**Derive, don't transcribe.** Every check builds its result from definitions, so a
transcription error fails a test instead of propagating. That discipline has caught
errors in published papers, and one in this repository.

**Say what a source does not cover.** Every knowledge file carries a
`Boundary of this source` section naming what its reference leaves open, and every
software map ends by telling the reader to stop trusting it and go look. A map lists what
was found; it never proves what is absent.

**Say who is speaking.** Every idea file records `statement_strength`, validated against a
fixed vocabulary, separating "a working group states this is required" from "this file
proposes it". An open problem without a number attached is a topic rather than a problem,
so every idea derives the size of its own gap; and a proposal presented as a citation is
worse than either, so the label is checked.
