# The idea schema

Every file in `ideas/` answers the same six questions in the same order, so an agent can
compare two research problems without reading either one as prose.

## Frontmatter

```yaml
---
id: lisa-waveform-accuracy-gap        # kebab-case, unique across the whole skill set
title: <a claim, not a topic>
domain: waveform_modelling            # the subdirectory
version: 0.1.0
status: open                          # see vocabulary below
maturity: established-open-problem    # see vocabulary below
origin_type: white-paper              # see vocabulary below
statement_strength: community-identified-opportunity
question: <one line, ends in a question mark>
requires: [<knowledge ids this problem is built on>]
possible_routes: [<free text, one route per entry>]
software: [<directory names under skills/software/>]
sources: [<arXiv ids>]
checks: scripts/check_<name>.py
---
```

`requires` and `software` are validated: every entry must resolve to a knowledge `id:`
or to a real directory in `skills/software/`. A route to a problem that names a package
which does not exist is a dead route, and it should fail rather than read well.

## Controlled vocabularies

`status` is what has happened to the problem.

| value | meaning |
|---|---|
| `open` | No solution exists. |
| `partially-addressed` | A solution exists in a restricted case, and the general case does not. |
| `contested` | Groups disagree about the answer, or about whether it is a problem. |
| `resolved` | Solved since the source identified it. Kept, with what closed it. |

`maturity` is how settled the *problem statement* is, which is not the same thing.

| value | meaning |
|---|---|
| `established-open-problem` | Named as outstanding in a community document. |
| `active-research` | Multiple groups are working on it now. |
| `emerging` | Named by a few authors, not yet a community position. |
| `speculative` | Follows from what is written here, and nobody has framed it this way. |

`origin_type` and `statement_strength` together record **who says this is worth doing**,
and they are the field that keeps this tree from being mistaken for `knowledge/`.

| `statement_strength` | means |
|---|---|
| `community-consensus` | A white paper or working group states it as a requirement. |
| `community-identified-opportunity` | A community document names it as a challenge. |
| `single-group-claim` | One collaboration or paper argues it. |
| `agent-generated-hypothesis` | **Derived here.** No source proposes it. |

An agent must never collapse these. "The LISA Waveform Working Group identifies X as an
outstanding challenge" and "combining A and B might solve X" are different kinds of
sentence, and only the first can be cited.

## Sections

| Section | Contains |
|---|---|
| **Question** | The question, restated with enough precision to be answerable. |
| **Why it matters** | What becomes possible if it is solved, or impossible if it is not. |
| **The size of the gap** | **Derived here, with a check.** The quantitative distance between what is required and what exists. This is the section that makes the file useful. |
| **What is established** | The knowledge files that already hold, with links. |
| **What is missing** | The specific thing nobody has. Not "more work is needed". |
| **Possible routes** | Each with what it would have to overcome. |
| **How you would know you succeeded** | The measurement that would settle it. |
| **Epistemic status** | Which claims here are the source's, and which are derived. |
| **Sources** | Where the problem was identified. |

## The rule this tree adds

`knowledge/` says **derive, don't transcribe**. `ideas/` says the same thing about the
stake: **an open problem without a number attached is a topic, not a problem.** Every
file here derives the size of its own gap and checks it, which is why a research
direction in this tree can be compared against another one instead of merely admired.
