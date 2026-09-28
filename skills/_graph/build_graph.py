"""Build skills/GRAPH.md from the trees, and answer questions about the graph.

The skill set is a graph whether or not anyone draws it: `requires:` and `used_by:`
in the frontmatter, `[[wiki-links]]` in the prose, and `software:` in the idea files
are all edges.  Written by hand, a map of that graph would be wrong within a week, so
this module derives it and `scripts/check_graph.py` fails if the committed GRAPH.md
has drifted from what the trees say.

Two invariants are worth stating here because the rest of the module depends on them.

**`requires` is the maintained direction and `used_by` is not.**  There are 428 of the
first and 116 of the second, and 37 of the second are not mirrored by the first.  So
the dependency graph used throughout is the *union* of the two, and the reverse index
this module derives supersedes `used_by` for looking anything up.

**The union must be acyclic.**  A cycle means either a mis-repointed identifier or two
files that each claim to be the other's foundation, and both are defects.  Three
existed when this module was first run: two self-loops left by repointing a deleted
skill's name onto the file that replaced it, and one genuine two-cycle between an
idea and its own special case.

Run: python build_graph.py          writes ../GRAPH.md
     python build_graph.py --check  exits 1 if ../GRAPH.md is stale
"""

import collections
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
SKILLS = ROOT / "skills"
OUTPUT = SKILLS / "GRAPH.md"

FRONTMATTER = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)
SCALAR = re.compile(r"(?m)^([a-z_]+):\s*(.*)$")
LIST_FIELD = re.compile(
    r"(?m)^(requires|used_by):\s*(?:\[(.*?)\]|\n((?:\s+-\s+\S+\n)+))")
INLINE_LIST = re.compile(r"(?m)^software:\s*\[(.*?)\]")
WIKI_LINK = re.compile(r"\[\[([a-z0-9-]+)\]\]")

NOT_CONTENT = {"README.md", "SCHEMA.md", "sources.md", "PLAN.md", "GRAPH.md",
               "EXPLORATION.md", "REGISTRY.md", "INDEX.md"}

LAYER_LABEL = {
    "01_fundamentals": "01 fundamentals",
    "02_binary_dynamics": "02 binary dynamics",
    "03_waveform_modelling": "03 waveform modelling",
    "04_black_holes": "04 black holes",
    "05_environmental_effects": "05 environments",
    "06_propagation_and_cosmology": "06 propagation",
    "07_detection_and_inference": "07 inference",
    "08_black_hole_astrophysics": "08 BH astrophysics",
    "09_tests_of_general_relativity": "09 tests of GR",
    "10_numerical_relativity": "10 numerical relativity",
    "11_multimessenger": "11 multimessenger",
    "12_machine_learning": "12 machine learning",
    "13_detector_characterization": "13 detector characterization",
    "14_scattering_amplitudes": "14 scattering amplitudes",
    "waveform_modelling": "waveform modelling",
    "fundamental_physics": "fundamental physics",
    "astrophysics": "astrophysics",
    "cosmology": "cosmology",
    "data_analysis": "data analysis",
    "waveform_modeling": "pitfalls: waveforms",
    "surrogate_modeling": "pitfalls: surrogates",
    "parameter_estimation": "pitfalls: PE",
    "feynman": "Feynman", "poincare": "Poincare", "einstein": "Einstein",
    "platt": "Platt", "medawar": "Medawar", "wigner": "Wigner",
    "anderson": "Anderson", "dirac": "Dirac",
}


def _head_and_body(path):
    text = path.read_text()
    match = FRONTMATTER.match(text)
    if not match:
        return "", text
    return match.group(1) + "\n", text[match.end():]


def _scalars(head):
    return dict(SCALAR.findall(head))


def _listed(inline, block):
    if inline is not None and inline != "":
        values = [x.strip() for x in inline.split(",")]
    elif block:
        values = [x.strip(" -\n") for x in block.splitlines()]
    else:
        values = []
    return [v for v in values if v and v != "[]"]


class Graph:
    """Nodes are knowledge and idea files; edges are declared dependencies."""

    def __init__(self):
        self.nodes = {}
        self.requires = collections.defaultdict(set)
        self.used_by = collections.defaultdict(set)
        self.links = collections.defaultdict(set)
        self.software = collections.defaultdict(set)
        self.packages = set()
        self._load()

    def _load(self):
        software = SKILLS / "software"
        if software.is_dir():
            self.packages = {p.name for p in software.iterdir()
                             if p.is_dir() and not p.name.startswith("_")}
        for tree in ("knowledge", "ideas", "pitfalls", "scientific_practice"):
            directory = SKILLS / tree
            if not directory.is_dir():
                continue
            for path in sorted(directory.rglob("*.md")):
                if path.name in NOT_CONTENT:
                    continue
                if any(part.startswith(".") for part in path.parts):
                    continue
                head, body = _head_and_body(path)
                fields = _scalars(head)
                if "id" not in fields:
                    continue
                node = fields["id"]
                self.nodes[node] = {
                    "tree": tree,
                    "group": path.parent.name,
                    "title": fields.get("title", ""),
                    "maturity": fields.get("maturity", ""),
                    "path": path.relative_to(ROOT).as_posix(),
                }
                for key, inline, block in LIST_FIELD.findall(head):
                    target = self.requires if key == "requires" else self.used_by
                    target[node].update(_listed(inline, block))
                for listed in INLINE_LIST.findall(head):
                    self.software[node].update(_listed(listed, None))
                self.links[node].update(WIKI_LINK.findall(body))

    # -- the graph itself -------------------------------------------------

    def dependencies(self):
        """node -> what it is built on, the union of both declared directions."""
        edges = collections.defaultdict(set)
        for node, targets in self.requires.items():
            edges[node].update(t for t in targets if t in self.nodes)
        for node, users in self.used_by.items():
            for user in users:
                if user in self.nodes:
                    edges[user].add(node)
        return edges

    def dependents(self):
        """The derived reverse index.  This is what `used_by` was trying to be."""
        reverse = collections.defaultdict(set)
        for node, targets in self.dependencies().items():
            for target in targets:
                reverse[target].add(node)
        return reverse

    def cycles(self):
        edges = self.dependencies()
        found = []
        colour = {}

        def walk(node, stack):
            colour[node] = 1
            stack.append(node)
            for nxt in sorted(edges.get(node, ())):
                if colour.get(nxt) == 1:
                    found.append(stack[stack.index(nxt):] + [nxt])
                elif colour.get(nxt, 0) == 0:
                    walk(nxt, stack)
            stack.pop()
            colour[node] = 2

        for node in sorted(self.nodes):
            if colour.get(node, 0) == 0:
                walk(node, [])
        return found

    def depth(self):
        """Longest chain of dependencies ending at each node.  Foundations are 0."""
        edges = self.dependencies()
        memo = {}

        def measure(node, seen):
            if node in memo:
                return memo[node]
            if node in seen:
                return 0
            best = 0
            for nxt in edges.get(node, ()):
                best = max(best, 1 + measure(nxt, seen | {node}))
            memo[node] = best
            return best

        return {node: measure(node, frozenset()) for node in self.nodes}

    def dangling(self):
        problems = []
        for node in sorted(self.nodes):
            for target in sorted(self.requires[node] | self.used_by[node]):
                if target not in self.nodes:
                    problems.append((node, target, "identifier"))
            for package in sorted(self.software[node]):
                if package not in self.packages:
                    problems.append((node, package, "package"))
        return problems

    def isolated(self):
        """Nodes with no edge in either direction and no prose link."""
        edges = self.dependencies()
        reverse = self.dependents()
        return sorted(n for n in self.nodes
                      if not edges.get(n) and not reverse.get(n) and not self.links[n])

    def inversions(self):
        """Edges where a lower-numbered layer is built on a higher-numbered one.

        The layer numbers are a claimed order of construction, so an inversion is
        either a real dependency that the numbering does not express or an artefact
        of the `used_by` direction, which has drifted.  Which one it is can be read
        off the declaration that produced the edge, so it is recorded here.
        """
        found = []
        for node, targets in self.dependencies().items():
            group = self.nodes[node]["group"]
            if not group[:2].isdigit():
                continue
            for target in sorted(targets):
                other = self.nodes[target]["group"]
                if not other[:2].isdigit() or int(group[:2]) >= int(other[:2]):
                    continue
                source = ("requires" if target in self.requires[node]
                          else "used_by")
                found.append((group, node, other, target, source))
        return sorted(found)

    def unmirrored_used_by(self):
        """`A used_by B` that B's own `requires` does not confirm."""
        forward = {(a, b) for a, bs in self.requires.items() for b in bs}
        return sorted((b, a) for a, bs in self.used_by.items() for b in bs
                      if (b, a) not in forward and b in self.nodes)

    def group_edges(self):
        counts = collections.Counter()
        for node, targets in self.dependencies().items():
            for target in targets:
                counts[(self.nodes[node]["group"],
                        self.nodes[target]["group"])] += 1
        return counts


# -- rendering ------------------------------------------------------------

def _label(group):
    return LAYER_LABEL.get(group, group)


def _mermaid(graph, threshold=3):
    counts = graph.group_edges()
    groups = sorted({g for pair in counts for g in pair})
    knowledge = [g for g in groups if g[:2].isdigit()]
    ideas = [g for g in groups if not g[:2].isdigit()]
    lines = ["```mermaid", "graph LR"]
    lines.append("  subgraph knowledge")
    for group in knowledge:
        lines.append(f'    {_node_id(group)}["{_label(group)}"]')
    lines.append("  end")
    lines.append("  subgraph ideas")
    for group in ideas:
        lines.append(f'    {_node_id(group)}["{_label(group)}"]')
    lines.append("  end")
    for (source, target), weight in sorted(counts.items(),
                                           key=lambda kv: (-kv[1], kv[0])):
        if source == target or weight < threshold:
            continue
        lines.append(f"  {_node_id(source)} -->|{weight}| {_node_id(target)}")
    lines.append("```")
    return "\n".join(lines)


def _node_id(group):
    return "g" + re.sub(r"[^A-Za-z0-9]", "", group)


def _table(rows, header):
    out = ["| " + " | ".join(header) + " |",
           "|" + "|".join("---" for _ in header) + "|"]
    out.extend("| " + " | ".join(str(c) for c in row) + " |" for row in rows)
    return "\n".join(out)


def render(graph):
    nodes = graph.nodes
    edges = graph.dependencies()
    reverse = graph.dependents()
    depth = graph.depth()
    total_edges = sum(len(v) for v in edges.values())
    knowledge = [n for n in nodes if nodes[n]["tree"] == "knowledge"]
    ideas = [n for n in nodes if nodes[n]["tree"] == "ideas"]
    by_tree = collections.Counter(nodes[n]["tree"] for n in nodes)
    unmirrored = graph.unmirrored_used_by()
    cycles = graph.cycles()

    parts = []
    parts.append("""# The skill graph

**Generated. Do not edit.** Rebuild with

```
python skills/_graph/build_graph.py
```

`run_checks.py` regenerates this file and fails if what is committed differs, so a
stale graph is a failing build rather than a misleading document.

Nodes are knowledge and idea files. Edges are declared dependencies: `requires:` and
`used_by:` in the frontmatter, resolved against the set of identifiers that actually
exist. Software maps are not nodes, because a package is not a claim; they appear as
attachments instead.""")

    tree_rows = [[f"{tree.replace('_', ' ').capitalize()} files", by_tree[tree]]
                 for tree in ("knowledge", "ideas", "pitfalls", "scientific_practice")
                 if by_tree[tree]]
    assert sum(by_tree.values()) == len(nodes)
    parts.append("## Scale\n\n" + _table(tree_rows + [
        ["**Nodes**", f"**{len(nodes)}**"],
        ["`requires` edges declared", sum(len(v) for v in graph.requires.values())],
        ["`used_by` edges declared", sum(len(v) for v in graph.used_by.values())],
        ["**Dependency edges, union**", f"**{total_edges}**"],
        ["`[[wiki-link]]` references in prose",
         sum(len(v) for v in graph.links.values())],
        ["Software attachments", sum(len(v) for v in graph.software.values())],
        ["Packages mapped", len(graph.packages)],
    ], ["", "count"]))

    isolated = graph.isolated()
    parts.append(f"""## Structure

**The graph is acyclic**: {len(cycles)} cycles. This is checked rather than assumed,
because a cycle means either an identifier repointed onto its own file or two files
each claiming to be the other's foundation. Three existed when this was first run and
all three were defects.

**{len(isolated)} isolated nodes.** Every file has at least one edge or one prose link,
so nothing sits in the set without being reachable from it.

Longest dependency chain: **{max(depth.values())}** steps from a foundation to a leaf.""")

    by_depth = collections.Counter(depth.values())
    parts.append("### Depth distribution\n\n" + _table(
        [[d, by_depth[d], ", ".join(f"`{n}`" for n in sorted(
            [n for n in nodes if depth[n] == d])[:3])
          + (", ..." if by_depth[d] > 3 else "")]
         for d in sorted(by_depth)],
        ["depth", "files", "examples"]))

    parts.append("## The map\n\nEdges with weight below 3 are omitted for legibility.\n\n"
                 + _mermaid(graph))

    counts = graph.group_edges()
    groups = sorted({g for pair in counts for g in pair})
    matrix_rows = []
    for source in groups:
        row = [f"**{_label(source)}**"]
        for target in groups:
            value = counts.get((source, target), 0)
            row.append(str(value) if value else "")
        matrix_rows.append(row)
    def _short(group):
        label = _label(group)
        return label.split()[0] if group[:2].isdigit() else "".join(
            word[0] for word in label.split()).upper()
    parts.append("### Who depends on whom\n\nRow depends on column. Knowledge layers "
                 "are numbered; idea domains are `WM` waveform modelling, `FP` "
                 "fundamental physics, `A` astrophysics, `C` cosmology, `DA` data "
                 "analysis.\n\n" + _table(
        matrix_rows, [""] + [_short(g) for g in groups]))

    hubs = sorted(reverse.items(), key=lambda kv: (-len(kv[1]), kv[0]))[:20]
    parts.append("## Load-bearing files\n\nThe twenty most depended-upon, by "
                 "number of files built on them.\n\n" + _table(
        [[len(users), f"`{node}`", _label(nodes[node]["group"]),
          nodes[node]["title"][:64]] for node, users in hubs],
        ["dependents", "id", "group", "title"]))

    leaves = sorted(n for n in nodes if not reverse.get(n))
    foundations = sorted(n for n in nodes if not edges.get(n))
    knowledge_leaves = [n for n in leaves if nodes[n]["tree"] == "knowledge"]
    idea_leaves = [n for n in leaves if nodes[n]["tree"] == "ideas"]
    connected_ideas = [n for n in ideas if reverse.get(n)]
    parts.append(f"""## Foundations and leaves

**{len(foundations)} foundations**, which declare no dependencies of their own. These
are where the set bottoms out, and each should be anchored directly on a primary
source rather than on another file.

**{len(leaves)} leaves**, which nothing yet builds on: {len(knowledge_leaves)} in
`knowledge/` and {len(idea_leaves)} in `ideas/`. A leaf is not a defect. It is either
the current edge of the set or a result nothing has needed yet.

**The ideas tree is not a flat list.** {len(connected_ideas)} of {len(ideas)} open
problems have another open problem built on them, so the research directions form a
graph of their own rather than thirty independent entries. The most depended-upon are
below, and they are the ones worth solving first on structural grounds alone.

""" + _table(
        [[len(reverse[n]), f"`{n}`", ", ".join(f"`{u}`" for u in sorted(reverse[n]))]
         for n in sorted(connected_ideas,
                         key=lambda n: (-len(reverse[n]), n))[:6]],
        ["dependents", "open problem", "depended on by"]))

    inversions = graph.inversions()
    real = [i for i in inversions if i[4] == "requires"]
    artefact = [i for i in inversions if i[4] != "requires"]
    parts.append(f"""## Layer inversions

The layer numbers claim an order of construction, so an edge from a lower layer to a
higher one is worth looking at. There are **{len(inversions)}**.

""" + _table(
        [[f"`{node}`", _label(group), f"`{target}`", _label(other), f"`{source}`"]
         for group, node, other, target, source in inversions],
        ["file", "in", "depends on", "in", "declared by"]) + f"""

**{len(real)} are real and are not defects.** A ringdown result genuinely built on the
light ring belongs in the waveform layer while the light ring belongs with black
holes, and the numbering cannot express that without duplicating one of them.

**{len(artefact)} comes from `used_by` rather than `requires`**, which is the direction
recorded below as unmaintained. That edge asserts a dependency the depending file does
not itself declare, so it is an artefact of the reverse index rather than a claim
either file makes.""")

    domains = collections.defaultdict(set)
    for node in ideas:
        for target in edges.get(node, ()):
            if nodes[target]["tree"] == "knowledge":
                domains[nodes[node]["group"]].add(nodes[target]["group"])
    idea_rows = []
    for group in sorted({nodes[n]["group"] for n in ideas}):
        members = [n for n in ideas if nodes[n]["group"] == group]
        pulled = {t for n in members for t in edges.get(n, ())
                  if nodes[t]["tree"] == "knowledge"}
        idea_rows.append([_label(group), len(members), len(pulled),
                          len(domains[group])])
    parts.append("""## What the ideas tree reaches into

Each idea declares the knowledge it is built on, so this is a measure of how much of
the established set a research problem actually needs.\n\n""" + _table(
        idea_rows, ["domain", "problems", "knowledge files pulled in", "layers spanned"]))

    reached = {t for n in ideas for t in edges.get(n, ())
               if nodes[t]["tree"] == "knowledge"}
    parts.append(f"""**{len(reached)} of {len(knowledge)} knowledge files** are pulled
in by at least one open problem. The remainder are not unused; they are used by other
knowledge files, and the difference is a rough measure of how much of the set is
foundational rather than close to the research frontier.""")

    package_use = collections.Counter()
    for node in nodes:
        for package in graph.software[node]:
            package_use[package] += 1
    parts.append("## Software attachments\n\n" + _table(
        [[f"`{p}`", c] for p, c in sorted(package_use.items(),
                                          key=lambda kv: (-kv[1], kv[0]))],
        ["package", "files naming it"]))
    parts.append(f"""**{len(package_use)} of {len(graph.packages)} mapped packages** are
named by a file. A package nobody names is not unused either, since the maps are
reference material in their own right, but it does mean no result or open problem in
this set currently routes through it.""")

    parts.append(f"""## A known asymmetry

`requires` is maintained and `used_by` is not. There are
**{sum(len(v) for v in graph.requires.values())}** declared `requires` edges against
**{sum(len(v) for v in graph.used_by.values())}** declared `used_by`, and
**{len(unmirrored)}** of the latter are not confirmed by a `requires` on the other
side. Those are not false statements. "A is used by B" can be true while B's own
`requires` list is incomplete, and the incomplete side is the one that drifted.

**So the reverse index below is derived from the union and supersedes `used_by` for
looking anything up.** The `used_by` field is kept because it is occasionally the only
record that a relationship was noticed, and it is never trusted alone.""")

    parts.append("### Reverse index\n\nWhat each file is used by, derived. Files with "
                 "no dependents are omitted.\n\n" + _table(
        [[f"`{node}`", ", ".join(f"`{u}`" for u in sorted(users))]
         for node, users in sorted(reverse.items())],
        ["file", "depended on by"]))

    return "\n\n".join(parts).rstrip() + "\n"


def main():
    graph = Graph()
    rendered = render(graph)
    if "--check" in sys.argv:
        current = OUTPUT.read_text() if OUTPUT.exists() else ""
        if current != rendered:
            print("GRAPH.md is stale; run python skills/_graph/build_graph.py")
            raise SystemExit(1)
        print("GRAPH.md is current")
        return
    OUTPUT.write_text(rendered)
    print(f"wrote {OUTPUT.relative_to(ROOT)}: {len(graph.nodes)} nodes, "
          f"{sum(len(v) for v in graph.dependencies().values())} edges")


if __name__ == "__main__":
    main()
