# The pitfall schema

A pitfall is **a procedure, interpretation, assumption, convention or numerical choice
that looks reasonable and can produce a scientifically wrong conclusion.**

The distinction that keeps this tree from duplicating the others:

| | says |
|---|---|
| `knowledge/` | "X is true under conditions Y." |
| `negative_results/` | "X has been shown not to occur, or not to be detected." |
| **`pitfalls/`** | **"If you do X this way, you can fool yourself."** |

## Frontmatter

```yaml
---
id: mismatch-depends-on-mass-and-psd
title: <the false step, stated as a claim>
domain: waveform_modeling
version: 0.1.0
severity: high                 # high | medium | low
tempting_inference: <the syllogism, in one line, ending in a conclusion that does not follow>
requires: [<knowledge or idea ids this rests on>]
software: [<packages under skills/software/>]
sources: [<arXiv ids, or "derived">]
checks: scripts/check_<domain>_pitfalls.py
---
```

`requires` and `software` are validated against the trees. `severity` is fixed
vocabulary. **`tempting_inference` is required and is the point of the file.**

## Required sections

| Section | Contains |
|---|---|
| **Tempting inference** | The false step written out as premise then conclusion, so the break is visible. |
| **Why it is wrong** | The mechanism. Not "be careful", but what specifically fails. |
| **The demonstration** | **A number, produced by the check.** The trap constructed and shown to spring. |
| **Symptoms** | What you would see if you had fallen in, so it can be recognised after the fact. |
| **Correct practice** | What to do instead, concretely enough to follow. |
| **Related** | Where the underlying physics lives. |

## The rule this tree adds

`knowledge/` says derive rather than transcribe. `ideas/` applies that to the size of a
gap. Here:

> **A pitfall must be demonstrated, not asserted.**

Every file's check **constructs the case where the tempting inference gives the wrong
answer** and measures how wrong. A warning nobody has made spring is a warning nobody
needs to believe, and this repository has enough machinery to spring most of them.

## What does not belong here

**A fact.** If the statement is "this quantity equals that", it is knowledge.

**A bound.** If it is "no such signal was seen", it is a negative result.

**A caution with no mechanism.** "Be careful with eccentricity" is not a pitfall; "three
eccentricity definitions differ and papers rarely say which they used" is.

**A restatement of a `Failure modes` bullet.** The knowledge tree already carries 1138 of
those. A pitfall earns its place by adding the syllogism, the demonstration, or the
cross-domain view that a bullet inside one file cannot give.
