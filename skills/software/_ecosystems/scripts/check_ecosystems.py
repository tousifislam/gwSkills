"""Structural checks on the ecosystem crosswalks.

A crosswalk answers "which code should I even be looking at", where a map answers
"where is the code".  The rule this directory adds is that a crosswalk may only point:
every package it names must have a map, and every knowledge file it cites must exist.
Nothing here checks physics, because a crosswalk is not allowed to assert any.

Run: python check_ecosystems.py
"""

import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
ECOSYSTEMS = HERE.parent
SOFTWARE = ECOSYSTEMS.parent
SKILLS = SOFTWARE.parent

CROSSWALKS = sorted(p for p in ECOSYSTEMS.glob("*.md") if p.name != "README.md")

MAP_LINK = re.compile(r"\[`\.\./([A-Za-z0-9_.-]+)/SKILL\.md`\]\(\.\./([A-Za-z0-9_.-]+)/SKILL\.md\)")
SIBLING_LINK = re.compile(r"\]\((?!\.\./|https?://)([A-Za-z0-9_.-]+\.md)\)")
KNOWLEDGE_PATH = re.compile(r"skills/(knowledge|ideas)/[A-Za-z0-9_/.-]+\.md")

REQUIRED_SECTIONS = ("## Where this connects to the rest of the tree",
                     "## What is not mapped here")


def check_there_are_crosswalks_and_a_readme():
    assert (ECOSYSTEMS / "README.md").is_file(), "no README.md"
    assert len(CROSSWALKS) >= 3, [p.name for p in CROSSWALKS]


def check_every_named_package_has_a_map():
    """The pointing rule: a crosswalk cannot invent a package."""
    for path in CROSSWALKS:
        text = path.read_text()
        names = MAP_LINK.findall(text)
        assert names, f"{path.name}: names no packages"
        for shown, target in names:
            assert shown == target, f"{path.name}: link text {shown} != target {target}"
            skill = SOFTWARE / target / "SKILL.md"
            assert skill.is_file(), f"{path.name}: no map for '{target}'"


def check_every_knowledge_path_resolves():
    for path in CROSSWALKS + [ECOSYSTEMS / "README.md"]:
        for match in KNOWLEDGE_PATH.finditer(path.read_text()):
            target = SKILLS.parent / match.group(0)
            assert target.exists(), f"{path.name}: no such file '{match.group(0)}'"


def check_sibling_links_resolve():
    for path in CROSSWALKS + [ECOSYSTEMS / "README.md"]:
        for name in SIBLING_LINK.findall(path.read_text()):
            assert (ECOSYSTEMS / name).is_file(), f"{path.name}: no sibling '{name}'"


def check_each_crosswalk_declares_its_edges_and_its_gaps():
    """Both required sections exist, so a crosswalk always says where it stops."""
    for path in CROSSWALKS:
        text = path.read_text()
        for section in REQUIRED_SECTIONS:
            assert section in text, f"{path.name}: missing '{section}'"


def check_no_crosswalk_duplicates_a_map():
    """A crosswalk points and does not assert, so it stays short.  A file that has
    grown to the size of a map has almost certainly started asserting."""
    for path in CROSSWALKS:
        lines = path.read_text().splitlines()
        assert len(lines) < 120, f"{path.name}: {len(lines)} lines, too long to be pointing"


def check_the_domains_claimed_in_the_readme_exist():
    readme = (ECOSYSTEMS / "README.md").read_text()
    for path in CROSSWALKS:
        assert f"[`{path.name}`]({path.name})" in readme, (
            f"README does not list {path.name}")


def check_no_machine_specific_paths():
    patterns = (re.compile(r"/Users/[A-Za-z0-9._-]+"), re.compile(r"/home/[A-Za-z0-9._-]+"),
                re.compile(r"\bminiforge3\b"), re.compile(r"\bkitp-2026\b"))
    for path in CROSSWALKS + [ECOSYSTEMS / "README.md"]:
        text = path.read_text()
        for pattern in patterns:
            found = pattern.search(text)
            assert found is None, f"{path.name}: machine-specific path"


CHECKS = [
    ("structural  a README and at least three crosswalks",
     check_there_are_crosswalks_and_a_readme),
    ("the rule    every package named has a map",
     check_every_named_package_has_a_map),
    ("structural  every knowledge path cited resolves",
     check_every_knowledge_path_resolves),
    ("structural  every sibling crosswalk link resolves",
     check_sibling_links_resolve),
    ("structural  each crosswalk declares its edges and its gaps",
     check_each_crosswalk_declares_its_edges_and_its_gaps),
    ("the rule    a crosswalk points and does not assert, so it stays short",
     check_no_crosswalk_duplicates_a_map),
    ("structural  the README lists every crosswalk",
     check_the_domains_claimed_in_the_readme_exist),
    ("hygiene     no machine-specific paths",
     check_no_machine_specific_paths),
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
