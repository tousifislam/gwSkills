"""Run every validation script in the repository and summarise.

Two trees carry checks, both under skills/:

  skills/knowledge/<layer>/scripts/check_*.py   atomic, source-anchored knowledge
  skills/software/_checks/scripts/check_*.py    structural checks on the code maps

A file whose checks fail should not be trusted until the discrepancy is resolved:
either the text is wrong, or the software it describes has changed.

Frontmatter in knowledge files is validated too.  A `checks:` field naming a
script that does not exist is a broken contract, not a cosmetic problem.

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


def collections():
    """Every directory that may carry a scripts/ subdirectory, in report order."""
    found = []
    knowledge = SKILLS / "knowledge"
    if knowledge.is_dir():
        found.extend(("knowledge", path) for path in sorted(knowledge.iterdir())
                     if path.is_dir())
    software = SKILLS / "software"
    if software.is_dir():
        found.extend(("software", path) for path in sorted(software.iterdir())
                     if path.is_dir())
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


PATH_REFERENCE = re.compile(r"`(skills/(?:knowledge|software)/[A-Za-z0-9_./-]+?\.md)`")
ID_REFERENCE = re.compile(r"\[\[([a-z0-9-]+)\]\]")
ID_LIST = re.compile(r"(?m)^(?:requires|used_by):\s*(?:\[(.*?)\]|\n((?:\s+-\s+\S+\n)+))")


def known_ids():
    """Every `id:` declared by a knowledge file.

    Skill identifiers are referenced three ways: as [[wiki-links]], in `requires:`
    and `used_by:`, and as repository paths.  Only the third was checked until a
    rename left two deleted skills referenced by name in thirty places, so all
    three are checked now.
    """
    found = set()
    knowledge = SKILLS / "knowledge"
    if not knowledge.is_dir():
        return found
    for path in knowledge.rglob("*.md"):
        if any(part.startswith(".") for part in path.parts):
            continue
        fields = frontmatter(path)
        if fields and "id" in fields:
            found.add(fields["id"])
    return found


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
        if path.name in ("README.md", "PLAN.md"):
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

    for tree, directory in collections():
        scripts_dir = directory / "scripts"
        has_scripts = scripts_dir.is_dir() and any(scripts_dir.glob("check_*.py"))
        problems = (validate_knowledge(directory)
                    + validate_cross_references(directory, identifiers)
                    if tree == "knowledge" else [])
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
