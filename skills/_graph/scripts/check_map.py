"""Verify skills/MAP.md and the per-group INDEX.md files.

The map exists to be trusted without being verified: an agent loads it first and
decides, from it alone, which group to open.  A stale map is therefore worse than a
missing one, because the failure is silent.  It sends the reader to a group that no
longer holds what the map says it holds, and nothing in the group announces that.

So the first check rebuilds every generated file and fails if what is committed
differs.  The rest are invariants of the map as a navigation aid rather than of the
graph, which `check_graph.py` already covers: every door the map opens must exist,
every index it links to must be there, and every file in an indexed group must appear
in its index.

Run: python check_map.py
Requires: nothing beyond the standard library
"""

import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import build_graph                                          # noqa: E402
import build_map                                            # noqa: E402

GRAPH = build_graph.Graph()
GENERATED = build_map.targets(GRAPH)


def check_the_committed_map_is_current():
    """Regenerate and compare.  A stale map misdirects silently."""
    assert build_map.MAP.is_file(), "skills/MAP.md does not exist"
    stale = [path.relative_to(build_map.ROOT).as_posix()
             for path, text in GENERATED.items()
             if (path.read_text() if path.is_file() else "") != text]
    assert not stale, (f"stale: {stale}; "
                       "run python skills/_graph/build_map.py")


def check_every_door_exists():
    """The identifiers the map offers as entry points must be real files.

    `load_bearing` derives them from the graph, so this can only fail if the map is
    stale, but it fails here with the identifier named rather than as a diff.
    """
    text = build_map.MAP.read_text()
    section = text.split("## Knowledge layers", 1)[-1].split("## Software", 1)[0]
    # Only the last column holds identifiers; the first holds group names, which are
    # not nodes, and reading the whole row reports every one of them as missing.
    doors = set()
    for row in re.findall(r"(?m)^\|.*\|\s*\d+\s*\|\s*(.*?)\s*\|\s*$", section):
        doors.update(re.findall(r"`([a-z0-9-]+)`", row))
    missing = sorted(d for d in doors if d not in GRAPH.nodes)
    assert not missing, missing


def check_every_linked_index_exists():
    """A link in the map to an index that was never generated is a dead end."""
    text = build_map.MAP.read_text()
    links = re.findall(r"\]\(((?:knowledge|ideas|pitfalls|scientific_practice)/[^)]+)\)",
                       text)
    missing = sorted(link for link in links
                     if not (build_map.SKILLS / link).exists())
    assert not missing, missing


def check_each_index_covers_its_group():
    """Every file in an indexed group appears in that index, and nothing else does."""
    for group, nodes in build_map.groups(GRAPH).items():
        path = build_map.index_path(GRAPH, group)
        if not path.is_file():
            continue
        # The claims table is the four-column one.  Matching any leading backticked
        # cell also catches the two-column tables below it, whose first column holds
        # group names and paths, and reports a neighbouring group as an extra node.
        listed = set(re.findall(
            r"(?m)^\| `([a-z0-9-]+)` \| [^|]* \| [^|]* \| [^|]* \|\s*$",
            path.read_text()))
        assert listed == set(nodes), (
            f"{path.name} for {group[1]}: "
            f"missing {sorted(set(nodes) - listed)}, extra {sorted(listed - set(nodes))}")


def main():
    checks = [value for name, value in sorted(globals().items())
              if name.startswith("check_") and callable(value)]
    failures = 0
    for check in checks:
        try:
            check()
        except AssertionError as error:
            failures += 1
            print(f"FAIL {check.__name__}: {error}")
    if failures:
        raise SystemExit(1)
    print(f"all {len(checks)} checks passed")


if __name__ == "__main__":
    main()
