# negative_results

A registry of negative results that live in other files.

The field guide recommends this in its Section 9: negative results should be *searchable
across the repository rather than treated as a miscellaneous folder*, with a registry
pointing at the canonical files. **24 of the 30 entries in the guide were already
written**, scattered across eight knowledge layers and three idea domains, so a directory
restating them would create a second copy of each.

The directory holds no physics. [`REGISTRY.md`](REGISTRY.md) records for each negative
result what kind of negative it is, how strong, where it lives, and what it does not
imply, and `scripts/check_negative_results.py` validates every entry.

## What the registry adds

**1. `does_not_imply`.** No other file records it. The usual over-reading of a negative
result is treating a bounded absence as a proven absence. Every entry names the
inferences it does not license.

**2. `strength`.** "The tidal Love numbers of a black hole vanish" and
"no continuous-wave signal was detected" are both negatives of different kinds:

| | exact | observational |
|---|---|---|
| What it is | a theorem, under stated conditions | a bound, under a search and a data set |
| More data | changes nothing | improves it as `T^(-1/2)` |
| Can be overturned by | a condition failing | one detection |
| Quoting it needs | the conditions | the run, the pipeline, the priors |

`scripts/check_negative_results.py` asserts that an exact null is invariant under a change
of observing time and that an upper limit is not.

**3. A cross-cutting view.** Negative results end up scattered because they belong to
whichever physics produced them. The registry lists them as a class.

## The interpretation rule

> **"No evidence for X" is not "X does not exist."**

Observational nulls are conditional on the data set, the search model, the priors, the
detector sensitivity and the analysis assumptions. Exact theoretical nulls are conditional
on their stated hypotheses and on nothing else. The registry labels which is which, and
every entry states what it fails to rule out.

## Entries with no home

The registry records five entries with no home yet, as absences with provenance. It
opened with seven. The one identified as most consequential, inverse-problem
non-uniqueness, and the one identified as largest, continuous waves, were then written
into layer 07. Continuous waves added a source class the knowledge tree did not have.
