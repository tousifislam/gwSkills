# skills

The skill set itself: two trees, and the reference list that covers both.

| | |
|---|---|
| [`knowledge/`](knowledge) | **What a quantity means.** Twelve layers of atomic, source-anchored physics, one file per result, with its assumptions, validity range and failure modes attached. |
| [`software/`](software) | **Where the code is.** One directory per package: what it is for, which module does which job, and which of its conventions will bite you. |
| [`REFERENCES.md`](REFERENCES.md) | Every source consulted, where each one landed, and the ones assessed and not used. |

Both trees are validated by `../run_checks.py`, which runs every check script and
verifies the frontmatter and cross-references of every knowledge file.

```
python ../run_checks.py
```

## Why they are separate

Physics tells you what a number means. It does not tell you which function returns it.

`skills/knowledge/07_detection_and_inference/mismatch_in_practice.md` establishes that
`pycbc.filter.match` has a discrete-grid floor near `1.7e-3`. The `pycbc` map in
`skills/software/` tells you that `pycbc.filter` is where `match` lives and what else is
in that module. Neither substitutes for the other, and an agent that has only one will
either compute the wrong thing or fail to find the right function.

## Why they are together

They cite each other, and the checks enforce it. A knowledge file that names a software
path is checked against the tree; a claim about how a package behaves was established by
running the package, not by reading its documentation. Splitting them would break the
link that makes either useful.

## The two rules that hold across both

**Derive, don't transcribe.** Every check builds its result from definitions, so a
transcription error fails a test instead of propagating. That discipline has caught
errors in published papers, and one in this repository.

**Say what a source does not cover.** Every knowledge file carries a
`Boundary of this source` section naming what its reference leaves open, and every
software map ends by telling the reader to stop trusting it and go look. A map lists what
was found; it never proves what is absent.
