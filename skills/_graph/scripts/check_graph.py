"""Verify skills/GRAPH.md, and the structural invariants it reports.

A hand-written map of a graph is wrong within a week, so GRAPH.md is generated.  A
generated file that nothing checks is worse than a hand-written one, because it looks
authoritative while being stale.  The first check below closes that: it rebuilds the
document and fails if what is committed differs.

The rest are invariants the set should satisfy and that nothing else enforces.  The
acyclicity check is not hypothetical: three cycles existed when the graph was first
built, two of them self-loops left behind when a deleted skill's identifier was
repointed onto the file that replaced it, and neither was visible from any single file.

Run: python check_graph.py
Requires: nothing beyond the standard library
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import build_graph                                          # noqa: E402

GRAPH = build_graph.Graph()


def check_the_committed_graph_is_current():
    """Regenerate and compare.  A stale graph is a failing build, not a stale file."""
    rendered = build_graph.render(GRAPH)
    committed = build_graph.OUTPUT.read_text() if build_graph.OUTPUT.exists() else ""
    assert committed, "skills/GRAPH.md does not exist"
    assert committed == rendered, ("skills/GRAPH.md is stale; "
                                   "run python skills/_graph/build_graph.py")


def check_the_dependency_graph_is_acyclic():
    """A cycle is either a mis-repointed identifier or two files each claiming to be
    the other's foundation.  Both are defects, and neither is visible from one file."""
    cycles = GRAPH.cycles()
    assert not cycles, f"{len(cycles)} cycles, first: {' -> '.join(cycles[0])}"


def check_nothing_depends_on_itself():
    """The specific failure that repointing a deleted skill's name produces."""
    loops = [node for node, targets in GRAPH.dependencies().items()
             if node in targets]
    assert not loops, loops


def check_every_declared_identifier_resolves():
    """`requires`, `used_by` and `software` must all name something that exists."""
    problems = GRAPH.dangling()
    assert not problems, problems[:5]


def check_nothing_is_isolated():
    """A file with no edge and no prose link is in the directory but not in the set."""
    isolated = GRAPH.isolated()
    assert not isolated, isolated


def check_the_reverse_index_is_complete():
    """Every dependency edge must appear in the derived reverse index, since that
    index is what the document offers in place of the unmaintained `used_by`."""
    forward = {(a, b) for a, bs in GRAPH.dependencies().items() for b in bs}
    reverse = {(a, b) for b, xs in GRAPH.dependents().items() for a in xs}
    assert forward == reverse, sorted(forward ^ reverse)[:5]


def check_depth_is_finite_and_bottoms_out():
    """Every chain must terminate at a file that declares no dependencies, which is
    the graph-level statement that the set is anchored on sources rather than on
    itself."""
    depth = GRAPH.depth()
    edges = GRAPH.dependencies()
    foundations = [n for n in GRAPH.nodes if not edges.get(n)]
    assert foundations, "no foundations: everything depends on something"
    assert all(depth[n] == 0 for n in foundations)
    assert max(depth.values()) < len(GRAPH.nodes)
    assert all(isinstance(v, int) for v in depth.values())


def check_every_idea_is_built_on_knowledge():
    """An open problem that names no established result is not connected to the set.

    This is the property that makes `ideas/` part of the graph rather than a document
    beside it, so it is worth asserting for every file rather than in aggregate.
    """
    edges = GRAPH.dependencies()
    for node, meta in sorted(GRAPH.nodes.items()):
        if meta["tree"] != "ideas":
            continue
        knowledge = [t for t in edges.get(node, ())
                     if GRAPH.nodes[t]["tree"] == "knowledge"]
        assert knowledge, f"{node} is built on no knowledge file"


def check_the_used_by_asymmetry_is_reported_not_hidden():
    """`used_by` has drifted, and the document must state the current number rather
    than describe the situation qualitatively.  Checked by finding the number in it."""
    unmirrored = GRAPH.unmirrored_used_by()
    text = build_graph.OUTPUT.read_text()
    assert f"**{len(unmirrored)}** of the latter" in text, len(unmirrored)
    declared = sum(len(v) for v in GRAPH.used_by.values())
    assert f"**{declared}** declared `used_by`" in text, declared
    # and the drift is real, so the check would be vacuous if it were not
    assert unmirrored


CHECKS = [
    ("generated   the committed GRAPH.md matches the trees",
     check_the_committed_graph_is_current),
    ("structural  the dependency graph is acyclic",
     check_the_dependency_graph_is_acyclic),
    ("structural  no file depends on itself",
     check_nothing_depends_on_itself),
    ("structural  every requires, used_by and software entry resolves",
     check_every_declared_identifier_resolves),
    ("structural  no file is isolated from the set",
     check_nothing_is_isolated),
    ("derived     the reverse index covers every edge",
     check_the_reverse_index_is_complete),
    ("structural  every chain bottoms out at a source-anchored file",
     check_depth_is_finite_and_bottoms_out),
    ("structural  every open problem is built on knowledge",
     check_every_idea_is_built_on_knowledge),
    ("reported    the used_by drift is stated as a number, and is real",
     check_the_used_by_asymmetry_is_reported_not_hidden),
]


def main():
    failures = 0
    for label, check in CHECKS:
        try:
            check()
            print(f"  PASS  {label}")
        except AssertionError as exc:
            failures += 1
            print(f"  FAIL  {label}  ({exc})")
    print()
    if failures:
        print(f"{failures} of {len(CHECKS)} checks failed")
        raise SystemExit(1)
    print(f"all {len(CHECKS)} checks passed")


if __name__ == "__main__":
    main()
