"""Run every validation script in the repository and summarise.

Seven sets of checks, all under skills/:

  skills/knowledge/<layer>/scripts/check_*.py   atomic, source-anchored knowledge
  skills/ideas/<domain>/scripts/check_*.py      open problems, and the size of each gap
  skills/software/_checks/scripts/check_*.py    structural checks on the code maps
  skills/_graph/scripts/check_graph.py          the graph the other three form
  skills/negative_results/scripts/check_*.py    the registry of nulls, and its pointers
  skills/pitfalls/<domain>/scripts/check_*.py   traps, each one sprung rather than stated
  skills/scientific_practice/scripts/check_*.py  how science is done, anchored in this work

A file whose checks fail should not be trusted until the discrepancy is resolved:
either the text is wrong, or the software it describes has changed.

Frontmatter is validated too, in both prose trees.  A `checks:` field naming a
script that does not exist is a broken contract, not a cosmetic problem.

Ideas carry two extra obligations.  Their controlled vocabularies are checked against
fixed sets, because `statement_strength` is the field that separates "a working group
calls this a challenge" from "this file proposes it", and a typo there silently
promotes a hypothesis to a citation.  And their `requires:` and `software:` must
resolve, because a research route naming a package that does not exist is a dead route
and should fail rather than read well.

Run: python run_checks.py
"""

import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).parent
SKILLS = ROOT / "skills"
REQUIRED_KNOWLEDGE_FIELDS = ("id", "title", "layer", "version", "maturity",
                             "primary_source", "checks")
REQUIRED_PITFALL_FIELDS = ("id", "title", "domain", "version", "severity",
                           "tempting_inference", "sources", "checks")
PITFALL_SEVERITY = {"high", "medium", "low"}
PITFALL_SECTIONS = ("## Tempting inference", "## Why it is wrong",
                    "## The demonstration", "## Symptoms", "## Correct practice")

REQUIRED_IDEA_FIELDS = ("id", "title", "domain", "version", "status", "maturity",
                        "origin_type", "statement_strength", "question", "sources",
                        "checks")
IDEA_VOCABULARY = {
    "status": {"open", "partially-addressed", "contested", "resolved"},
    "maturity": {"established-open-problem", "active-research", "emerging",
                 "speculative"},
    "origin_type": {"white-paper", "review", "agent-derived"},
    "statement_strength": {"community-consensus", "community-identified-opportunity",
                           "single-group-claim", "agent-generated-hypothesis"},
}


def collections():
    """Every directory that may carry a scripts/ subdirectory, in report order.

    Editor and notebook checkpoint directories are skipped here as well as in the
    file walks below; one of them appeared inside a tree and was reported as a
    content directory with a malformed file in it.
    """
    found = []
    knowledge = SKILLS / "knowledge"
    if knowledge.is_dir():
        found.extend(("knowledge", path) for path in sorted(knowledge.iterdir())
                     if path.is_dir() and not path.name.startswith("."))
    graph = SKILLS / "_graph"
    if graph.is_dir():
        found.append(("graph", graph))
    negatives = SKILLS / "negative_results"
    if negatives.is_dir():
        found.append(("negatives", negatives))
    practice = SKILLS / "scientific_practice"
    if practice.is_dir():
        found.append(("practice", practice))
    pitfalls = SKILLS / "pitfalls"
    if pitfalls.is_dir():
        found.extend(("pitfalls", path) for path in sorted(pitfalls.iterdir())
                     if path.is_dir() and not path.name.startswith("."))
    ideas = SKILLS / "ideas"
    if ideas.is_dir():
        found.extend(("ideas", path) for path in sorted(ideas.iterdir())
                     if path.is_dir() and not path.name.startswith(".")
                     and path.name != "references")
    software = SKILLS / "software"
    if software.is_dir():
        found.extend(("software", path) for path in sorted(software.iterdir())
                     if path.is_dir() and not path.name.startswith("."))
    return found


def frontmatter(path):
    """The YAML frontmatter of a Markdown file, as a flat dict of raw strings."""
    text = path.read_text()
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        return None
    fields = {}
    for line in match.group(1).splitlines():
        key = re.match(r"^([a-z_]+):\s*(.*)$", line)
        if key:
            fields[key.group(1)] = key.group(2).strip()
    return fields


PATH_REFERENCE = re.compile(
    r"`(skills/(?:knowledge|ideas|software)/[A-Za-z0-9_./-]+?\.md)`")
ID_REFERENCE = re.compile(r"\[\[([a-z0-9-]+)\]\]")
ID_LIST = re.compile(
    r"(?m)^(?:requires|used_by|opens|connects_to):\s*(?:\[(.*?)\]|\n((?:\s+-\s+\S+\n)+))")
SOFTWARE_LIST = re.compile(r"(?m)^software:\s*\[(.*?)\]")


def known_ids():
    """Every `id:` declared by a knowledge file.

    Skill identifiers are referenced three ways: as [[wiki-links]], in `requires:`
    and `used_by:`, and as repository paths.  Only the third was checked until a
    rename left two deleted skills referenced by name in thirty places, so all
    three are checked now.
    """
    found = set()
    for tree in ("knowledge", "ideas", "pitfalls", "scientific_practice"):
        directory = SKILLS / tree
        if not directory.is_dir():
            continue
        for path in directory.rglob("*.md"):
            if any(part.startswith(".") for part in path.parts):
                continue
            fields = frontmatter(path)
            if fields and "id" in fields:
                found.add(fields["id"])
    return found


def known_packages():
    """Every package directory under skills/software/."""
    software = SKILLS / "software"
    if not software.is_dir():
        return set()
    return {path.name for path in software.iterdir()
            if path.is_dir() and not path.name.startswith("_")}


def validate_ideas(directory, packages):
    """Return a list of frontmatter problems in one ideas domain.

    The vocabulary check is the point.  `statement_strength` records whether a
    community document called something a challenge or whether this repository
    inferred it, and those carry completely different weight in an argument.  A
    misspelling that slipped through would read as a citation.
    """
    problems = []
    for path in sorted(directory.glob("*.md")):
        if path.name in ("README.md", "SCHEMA.md", "INDEX.md"):
            continue
        fields = frontmatter(path)
        if fields is None:
            problems.append(f"{path.name}: no frontmatter")
            continue
        for field in REQUIRED_IDEA_FIELDS:
            if field not in fields:
                problems.append(f"{path.name}: missing '{field}'")
        for field, allowed in IDEA_VOCABULARY.items():
            value = fields.get(field)
            if value is not None and value not in allowed:
                problems.append(f"{path.name}: '{field}' is '{value}', "
                                f"not one of {sorted(allowed)}")
        if fields.get("domain") not in (None, directory.name):
            problems.append(f"{path.name}: domain '{fields['domain']}' "
                            f"is not '{directory.name}'")
        if not fields.get("question", "").rstrip().endswith("?"):
            problems.append(f"{path.name}: 'question' is not a question")
        for listed in SOFTWARE_LIST.findall(path.read_text()):
            for name in (x.strip() for x in listed.split(",")):
                if name and name not in packages:
                    problems.append(f"{path.name}: no software map for '{name}'")
        target = fields.get("checks", "null")
        if target not in ("null", "") and not (directory / target).is_file():
            problems.append(f"{path.name}: checks '{target}' does not exist")
    return problems


def validate_pitfalls(directory, identifiers, packages):
    """Return a list of problems in one pitfalls domain.

    The load-bearing check is that `tempting_inference` exists and reads as an
    inference.  A pitfall without it is a warning, and the tree has a whole knowledge
    layer of warnings already; the syllogism is what this tree adds.  The demonstration
    section is required for the same reason: a trap nobody has sprung is a trap nobody
    needs to believe.
    """
    problems = []
    for path in sorted(directory.glob("*.md")):
        if path.name in ("README.md", "SCHEMA.md", "INDEX.md"):
            continue
        text = path.read_text()
        fields = frontmatter(path)
        if fields is None:
            problems.append(f"{path.name}: no frontmatter")
            continue
        for field in REQUIRED_PITFALL_FIELDS:
            if field not in fields:
                problems.append(f"{path.name}: missing '{field}'")
        severity = fields.get("severity")
        if severity is not None and severity not in PITFALL_SEVERITY:
            problems.append(f"{path.name}: severity is '{severity}'")
        if fields.get("domain") not in (None, directory.name):
            problems.append(f"{path.name}: domain '{fields.get('domain')}' "
                            f"is not '{directory.name}'")
        inference = fields.get("tempting_inference", "")
        if len(inference) < 40:
            problems.append(f"{path.name}: 'tempting_inference' is too thin")
        elif "therefore" not in inference.lower() and ", so " not in inference.lower():
            problems.append(f"{path.name}: 'tempting_inference' does not read as an "
                            f"inference; it needs a conclusion that does not follow")
        for section in PITFALL_SECTIONS:
            if section not in text:
                problems.append(f"{path.name}: no '{section}' section")
        for listed in SOFTWARE_LIST.findall(text):
            for name in (x.strip() for x in listed.split(",")):
                if name and name not in packages:
                    problems.append(f"{path.name}: no software map for '{name}'")
        target = fields.get("checks", "null")
        if target not in ("null", "") and not (directory / target).is_file():
            problems.append(f"{path.name}: checks '{target}' does not exist")
    return problems


def validate_cross_references(directory, identifiers):
    """Every path and every skill identifier named in a layer's prose must exist.

    Cross-layer pointers rot silently: a "still needed" entry naming a file that
    has since been written, a forward pointer to a file that was renamed, or a
    reference to a skill that was deleted.  This catches all three.
    """
    problems = []
    for path in sorted(directory.rglob("*.md")):
        if any(part.startswith(".") for part in path.parts):
            continue        # editor and notebook checkpoint copies are not content
        if path.name == "SCHEMA.md":
            continue        # a schema shows illustrative frontmatter, not real ids
        text = path.read_text()
        for reference in set(PATH_REFERENCE.findall(text)):
            if not (ROOT / reference).is_file():
                problems.append(f"{path.name}: dangling path '{reference}'")
        for reference in set(ID_REFERENCE.findall(text)):
            if reference not in identifiers:
                problems.append(f"{path.name}: dangling link '[[{reference}]]'")
        for inline, block in ID_LIST.findall(text):
            listed = ([x.strip() for x in inline.split(",")] if inline
                      else [x.strip(" -\n") for x in block.splitlines()])
            for reference in listed:
                if reference and reference != "[]" and reference not in identifiers:
                    problems.append(f"{path.name}: dangling id '{reference}'")
    return problems


def validate_knowledge(directory):
    """Return a list of frontmatter problems in one knowledge layer."""
    problems = []
    for path in sorted(directory.glob("*.md")):
        if path.name in ("README.md", "PLAN.md", "INDEX.md"):
            continue
        fields = frontmatter(path)
        if fields is None:
            problems.append(f"{path.name}: no frontmatter")
            continue
        for field in REQUIRED_KNOWLEDGE_FIELDS:
            if field not in fields:
                problems.append(f"{path.name}: missing '{field}'")
        target = fields.get("checks", "null")
        if target not in ("null", ""):
            if not (directory / target).is_file():
                problems.append(f"{path.name}: checks '{target}' does not exist")
    return problems


def run_scripts(directory):
    """Run every check script in a directory.  Returns (passed, failed_names)."""
    scripts_dir = directory / "scripts"
    scripts = sorted(scripts_dir.glob("check_*.py")) if scripts_dir.is_dir() else []
    passed = 0
    failed = []
    for script in scripts:
        result = subprocess.run([sys.executable, str(script)],
                                capture_output=True, text=True, cwd=script.parent)
        summary = [line for line in result.stdout.splitlines()
                   if "checks passed" in line or "checks failed" in line]
        label = f"  {script.name}"
        if result.returncode == 0 and summary:
            passed += int(summary[-1].split()[1])
            print(f"{label:44s} {summary[-1].strip()}")
        else:
            failed.append(str(script.relative_to(ROOT)))
            print(f"{label:44s} FAILED")
            for line in result.stdout.splitlines():
                if line.strip().startswith("FAIL"):
                    print(f"      {line.strip()}")
    return passed, failed


def main():
    total_passed = 0
    failed_scripts = []
    frontmatter_problems = []
    directories = 0
    identifiers = known_ids()
    packages = known_packages()

    for tree, directory in collections():
        scripts_dir = directory / "scripts"
        has_scripts = scripts_dir.is_dir() and any(scripts_dir.glob("check_*.py"))
        if tree == "knowledge":
            problems = (validate_knowledge(directory)
                        + validate_cross_references(directory, identifiers))
        elif tree == "ideas":
            problems = (validate_ideas(directory, packages)
                        + validate_cross_references(directory, identifiers))
        elif tree == "pitfalls":
            problems = (validate_pitfalls(directory, identifiers, packages)
                        + validate_cross_references(directory, identifiers))
        elif tree == "practice":
            problems = validate_cross_references(directory, identifiers)
        else:
            problems = []       # software maps and the graph carry their own
        if not has_scripts and not problems:
            continue
        directories += 1
        print(f"\n=== {tree}/{directory.name} ===")
        for problem in problems:
            print(f"  FRONTMATTER  {problem}")
        frontmatter_problems.extend(problems)
        passed, failed = run_scripts(directory)
        total_passed += passed
        failed_scripts.extend(failed)

    print(f"\n{'=' * 60}")
    print(f"{total_passed} checks passed across {directories} directories")
    if frontmatter_problems:
        print(f"{len(frontmatter_problems)} frontmatter problem(s)")
    if failed_scripts:
        print(f"{len(failed_scripts)} script(s) failed: {', '.join(failed_scripts)}")
    if failed_scripts or frontmatter_problems:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
