"""Build skills/MAP.md and the per-group INDEX.md files, the cheap view of the set.

GRAPH.md answers "what shape is this graph": depth distributions, cycles, inversions,
a reverse index over every node.  It is the right document for someone auditing the
set, and the wrong one to hand an agent that has just been asked a question, because
reading it costs more than most tasks are worth and still does not say what any
individual file claims.

This module builds the other view.  Three levels, each one cheap enough to load
before knowing whether it is needed:

  MAP.md              what exists: the trees, the layers, the domain families, and
                      the load-bearing identifier in each group.  Loaded first,
                      always, by anything that means to use the set at all.
  <group>/INDEX.md    what each file in one group claims, as its `title`, with the
                      identifiers it is built on.  Loaded when a group looks relevant.
  the file itself     opened by path, one at a time, when its claim is the answer.

The titles carry this.  A `title` in this repository is a sentence stating the file's
result rather than naming its subject, so an index of titles is already an argument
and not a table of contents, and an agent can usually decide from the index alone
whether opening the file is worth it.

`used_by` is not consulted directly here; `build_graph.Graph` already resolves it into
the union with `requires`, and the reverse index derived from that union is what the
"depended on by" counts below mean.

Run: python build_map.py                 writes ../MAP.md and refreshes existing indexes
     python build_map.py --group 03_waveform_modelling   also creates that group's index
     python build_map.py --all           creates the index for every group
     python build_map.py --check         exits 1 if any generated file is stale
"""

import collections
import pathlib
import re
import sys

import build_graph

ROOT = build_graph.ROOT
SKILLS = build_graph.SKILLS
MAP = SKILLS / "MAP.md"
INDEX_NAME = "INDEX.md"

DOMAIN_LIST = re.compile(r"(?m)^domain:\s*(?:\[(.*?)\]|(.*))$")

TREE_PURPOSE = {
    "knowledge": "source-anchored results, one file one result",
    "ideas": "open problems, each with the size of its gap derived",
    "pitfalls": "traps, each sprung by its own check",
    "scientific_practice": "how to think about science, anchored in this record",
}

# Families are the coarse filter over software maps; the tags are the fine one.
FAMILY_ORDER = ("waveforms", "detection", "inference", "bands", "astrophysics", "meta")


def _escape(text):
    """Titles are prose and may contain the character that ends a table cell."""
    return text.replace("|", "\\|")


def _domain_families():
    """`DOMAIN_FAMILIES` from the software checks, without importing that script.

    The checks module lives in a directory that is not a package and whose name
    collides with nothing here, so it is read rather than imported; the alternative
    is a sys.path entry that only this one constant justifies.
    """
    source = (SKILLS / "software" / "_checks" / "scripts"
              / "check_software_maps.py").read_text()
    block = re.search(r"DOMAIN_FAMILIES = \{(.*?)\}", source, re.DOTALL)
    if not block:
        return {}
    return dict(re.findall(r'"([a-z_]+)":\s*"([a-z_]+)"', block.group(1)))


def _software_domains():
    """package -> its declared domain tags, read from the map's frontmatter."""
    tags = {}
    directory = SKILLS / "software"
    if not directory.is_dir():
        return tags
    for path in sorted(directory.iterdir()):
        if not path.is_dir() or path.name.startswith("_") or path.name.startswith("."):
            continue
        skill = path / "SKILL.md"
        if not skill.is_file():
            continue
        match = DOMAIN_LIST.search(skill.read_text())
        if not match:
            continue
        listed = match.group(1) or match.group(2) or ""
        tags[path.name] = [t.strip().strip('"\'') for t in listed.split(",") if t.strip()]
    return tags


def groups(graph):
    """(tree, group) -> the identifiers in it, in declaration order by name."""
    found = collections.defaultdict(list)
    for node, fields in sorted(graph.nodes.items()):
        found[(fields["tree"], fields["group"])].append(node)
    return found


def load_bearing(graph, nodes, limit=3):
    """The identifiers in `nodes` that the most other files are built on.

    This is what makes the map explorable rather than merely enumerative: it names
    the door into each group, so an agent with a question about waveform modelling
    has somewhere to start that is not the alphabetically first file.

    In a group where nothing is depended on, which is every one-file group in
    `scientific_practice` and most of `pitfalls`, the ranking has nothing to say and
    the files themselves are the door.  Naming them beats printing a dash: the column
    exists to give somewhere to go, and a small group needs that no less than a large
    one.
    """
    reverse = graph.dependents()
    ranked = sorted(nodes, key=lambda n: (-len(reverse.get(n, ())), n))
    doors = [n for n in ranked[:limit] if reverse.get(n)]
    return doors or sorted(nodes)[:limit]


def index_path(graph, group):
    """Where one group's index lives: beside the files it indexes."""
    tree, name = group
    return SKILLS / tree / name / INDEX_NAME


def render_map(graph, indexed=()):
    """The document an agent loads before it knows what it needs.

    `indexed` is the set of groups whose INDEX.md this run produces.  It is passed in
    rather than read off the disk so that rendering does not depend on the order in
    which this run happens to write its files: a map rendered before its indexes were
    written would omit exactly the links the next run adds, and the staleness check
    would fail on a repository nobody had touched.
    """
    indexed = set(indexed)
    by_group = groups(graph)
    by_tree = collections.Counter(f["tree"] for f in graph.nodes.values())
    families = _domain_families()
    tagged = _software_domains()

    parts = ["""# The map

**Generated. Do not edit.** Rebuild with

```
python skills/_graph/build_map.py
```

This is the cheap view of the set: what exists, and where to look next. It is meant to
be read in full before any question is answered, so it says what each group is and
nothing about what any file in it claims.

Three levels, each loaded only when the one above says it is worth it:

| level | file | what it gives |
|---|---|---|
| 1 | this file | the trees, the groups, and the door into each one |
| 2 | `<group>/INDEX.md` | every file in one group, as the claim it makes |
| 3 | the file itself | the result, its assumptions, its validity range, its checks |

Edges are followed the same way at every level: `requires:` names what a file is built
on, and the reverse of that relation names what would break if it were wrong. Software
maps hang off files as `software:` attachments and are grouped by the domain tags at
the end of this document.

[`GRAPH.md`](GRAPH.md) is the other view, for auditing the structure rather than using
it: depth distributions, cycles, layer inversions and a full reverse index.
[`REFERENCES.md`](REFERENCES.md) is where every source landed."""]

    tree_rows = []
    for tree in ("knowledge", "ideas", "pitfalls", "scientific_practice"):
        if not by_tree[tree]:
            continue
        count = sum(1 for g in by_group if g[0] == tree)
        tree_rows.append([f"[`{tree}/`]({tree})", by_tree[tree], count,
                          TREE_PURPOSE.get(tree, "")])
    negatives = SKILLS / "negative_results" / "REGISTRY.md"
    if negatives.is_file():
        tree_rows.append(["[`negative_results/`](negative_results/REGISTRY.md)", "registry",
                          "-", "what is ruled out, and what that does not imply"])
    software = SKILLS / "software"
    if software.is_dir():
        tree_rows.append([f"[`software/`]({software.name})", len(tagged), len(families),
                          "code maps, one per package, tagged by domain"])
    parts.append("## The trees\n\n" + build_graph._table(
        tree_rows, ["tree", "files", "groups", "what it holds"]))

    parts.append("""## Knowledge layers

Each layer is anchored on one open primary source and stops where that source stops.
**Start here** names the files in the layer that the most others are built on, which
is where an unfamiliar question is usually best entered.""")
    knowledge_rows = []
    for (tree, name), nodes in sorted(by_group.items()):
        if tree != "knowledge":
            continue
        doors = load_bearing(graph, nodes)
        knowledge_rows.append([
            f"[`{name}`]({tree}/{name}/{INDEX_NAME})" if (tree, name) in indexed
            else f"`{name}`",
            len(nodes),
            ", ".join(f"`{d}`" for d in doors) or "-"])
    parts.append(build_graph._table(knowledge_rows, ["layer", "files", "start here"]))

    for tree in ("ideas", "pitfalls", "scientific_practice"):
        rows = []
        for (owner, name), nodes in sorted(by_group.items()):
            if owner != tree:
                continue
            linked = (f"[`{name}`]({tree}/{name}/{INDEX_NAME})"
                      if (owner, name) in indexed else f"`{name}`")
            rows.append([linked, len(nodes),
                         ", ".join(f"`{d}`" for d in load_bearing(graph, nodes, 2)) or "-"])
        if rows:
            label = tree.replace("_", " ")
            parts.append(f"## {label.capitalize()}\n\n" + build_graph._table(
                rows, ["group", "files", "start here"]))

    family_rows = []
    counts = collections.Counter()
    for tags in tagged.values():
        for tag in tags:
            counts[tag] += 1
    for family in FAMILY_ORDER:
        members = sorted(tag for tag, owner in families.items() if owner == family)
        if not members:
            continue
        family_rows.append([
            f"**{family}**",
            ", ".join(f"`{tag}` ({counts[tag]})" for tag in members)])
    if family_rows:
        parts.append("""## Software, by domain

One map per package under `software/<package>/SKILL.md`, each tagged with the domains
it serves. A package may carry several tags. The count after each tag is how many maps
carry it, so a tag with a small count is a thin corner of the set rather than a
well-covered one.

""" + build_graph._table(family_rows, ["family", "tags"]))

    return "\n\n".join(parts).rstrip() + "\n"


def render_index(graph, group):
    """One group, as the claims its files make.

    Dependencies are split into those inside the group and those outside it, because
    the second kind is the reason to leave: it is the graph telling an agent which
    other group it has to visit before this one will make sense.
    """
    tree, name = group
    nodes = groups(graph)[group]
    edges = graph.dependencies()
    reverse = graph.dependents()
    members = set(nodes)

    heading = name.replace("_", " ")
    parts = [f"""# {heading}

**Generated. Do not edit.** Rebuild with

```
python skills/_graph/build_map.py --group {name}
```

{len(nodes)} files. Each title is the claim the file makes, not its subject, so this
index is usually enough to decide whether to open one. Paths are relative to the
repository root; [`../../MAP.md`](../../MAP.md) is the level above this one."""]

    rows = []
    for node in nodes:
        fields = graph.nodes[node]
        inside = sorted(t for t in edges.get(node, ()) if t in members)
        used = len(reverse.get(node, ()))
        rows.append([f"`{node}`", _escape(fields["title"]),
                     ", ".join(f"`{t}`" for t in inside) or "-", used or "-"])
    parts.append(build_graph._table(
        rows, ["id", "what it claims", "built on, in this group", "depended on by"]))

    outside = collections.defaultdict(set)
    for node in nodes:
        for target in edges.get(node, ()):
            if target in members or target not in graph.nodes:
                continue
            outside[graph.nodes[target]["group"]].add(target)
    if outside:
        rows = [[f"`{group_name}`", ", ".join(f"`{t}`" for t in sorted(targets))]
                for group_name, targets in sorted(outside.items())]
        parts.append("""## What this group is built on, elsewhere

Before a file here will make sense, these are the files it assumes. Load the group they
are in, or the files themselves, rather than reading around them.

""" + build_graph._table(rows, ["group", "files"]))

    attached = sorted({p for node in nodes for p in graph.software.get(node, ())})
    if attached:
        parts.append("## Software attached to this group\n\n" + ", ".join(
            f"[`{p}`](../../software/{p}/SKILL.md)" for p in attached)
            + "\n\nEach is a map of one package: what it does, how it is used, and what"
              " it gets wrong.")
    else:
        # Every one of the 142 `software:` attachments sits on an ideas or pitfalls
        # file; no knowledge file carries one.  Saying so is better than rendering
        # nothing, which reads as "no code is relevant here", and better than
        # inferring the tag from the group's name, which would be right for six of
        # the fourteen knowledge layers and silently wrong about the other eight.
        parts.append("""## Software for this group

No file here names a package. `software:` attachments are carried by the ideas and
pitfalls trees, and knowledge files do not use them, so the absence is a property of
this tree rather than a statement that no code is relevant. Find the code maps by
domain tag instead, in the table at the end of [`../../MAP.md`](../../MAP.md).""")

    paths = [[f"`{node}`", f"`{graph.nodes[node]['path']}`"] for node in nodes]
    parts.append("## Where the files are\n\n" + build_graph._table(
        paths, ["id", "path"]))

    return "\n\n".join(parts).rstrip() + "\n"


def targets(graph, requested=None, everything=False):
    """The generated files to write: the map, plus every index that already exists.

    An index is created when asked for by name, or for every group under `--all`.
    Existing ones are always refreshed, so an index cannot be left behind by a run
    that did not ask for it.
    """
    indexed = {group for group in groups(graph)
               if everything
               or index_path(graph, group).is_file()
               or (requested and group[1] == requested)}
    out = {index_path(graph, group): render_index(graph, group) for group in indexed}
    out[MAP] = render_map(graph, indexed)
    return out


def main():
    graph = build_graph.Graph()
    requested = None
    if "--group" in sys.argv:
        requested = sys.argv[sys.argv.index("--group") + 1]
        known = {g[1] for g in groups(graph)}
        if requested not in known:
            print(f"no such group: {requested}")
            raise SystemExit(1)

    written = targets(graph, requested, everything="--all" in sys.argv)

    if "--check" in sys.argv:
        stale = [path for path, text in written.items()
                 if (path.read_text() if path.is_file() else "") != text]
        if stale:
            print("stale, run python skills/_graph/build_map.py: "
                  + ", ".join(str(p.relative_to(ROOT)) for p in stale))
            raise SystemExit(1)
        print(f"MAP.md and {len(written) - 1} index files are current")
        return

    for path, text in sorted(written.items()):
        path.write_text(text)
        print(f"wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
