# negative_results

**A registry, not a folder of results.**

The field guide this tree is built from makes the recommendation itself, in its Section 9:
negative results should be *searchable across the repository rather than treated as a
miscellaneous folder*, with a registry pointing at the canonical files. Checking that
recommendation against the repository confirms it: **24 of the 30 entries in the guide
were already written**, scattered across eight knowledge layers and three idea domains.
A directory that restated them would create a second place for each one to be wrong.

So this directory holds no physics. It holds [`REGISTRY.md`](REGISTRY.md), which records
for each negative result **what kind of negative it is, how strong, where it lives, and
what it does not imply**, and a check that keeps every one of those honest.

## The three things a registry adds that the files do not

**1. `does_not_imply`.** Nothing anywhere else in this repository records it. A negative
result is the easiest kind of statement to over-read, and the over-reading is always the
same move: treating a bounded absence as a proven absence. Every entry names the
inferences it does **not** license.

**2. `strength`, which separates two things that look alike.** "The tidal Love numbers of
a black hole vanish" and "no continuous-wave signal was detected" are both negatives and
they are not the same kind of object:

| | exact | observational |
|---|---|---|
| What it is | a theorem, under stated conditions | a bound, under a search and a data set |
| More data | **changes nothing** | improves it as `T^(-1/2)` |
| Can be overturned by | a condition failing | one detection |
| Quoting it needs | the conditions | the run, the pipeline, the priors |

**That contrast is checked, not just stated.** `scripts/check_negative_results.py`
asserts that an exact null is invariant under a change of observing time and that an
upper limit is not, so the taxonomy has teeth rather than being a label.

**3. A cross-cutting view.** Negative results are the natural output of this repository's
method and they end up scattered because they belong to whichever physics produced them.
The registry is the only place they can be read as a class.

## The interpretation rule

> **"No evidence for X" is not "X does not exist."**

Observational nulls are conditional on the data set, the search model, the priors, the
detector sensitivity and the analysis assumptions. Exact theoretical nulls are conditional
on their stated hypotheses and on nothing else. **The registry labels which is which, and
refuses to hold an entry that does not say what it fails to rule out.**

## What the registry also does

It records **five entries with no home yet**, honestly, as absences rather than as
omissions. That is a to-do list with provenance attached, and it is the reason a registry
is worth more than a folder: a folder can only list what was written, while a registry can
name what was not.

**It has already paid that way twice.** The registry opened with seven such entries. The
one it identified as most consequential, inverse-problem non-uniqueness, and the one it
identified as largest, continuous waves, were both written immediately afterwards, into
layer 07. The second added a **source class** the repository did not have at all, not
merely an index entry. Neither gap was visible from inside the knowledge tree, because a
tree can only show what is in it.
