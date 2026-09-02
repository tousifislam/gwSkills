"""Verify skills/scientific_practice/.

This tree records philosophy, which cannot carry a derived number, so without a rule it
would be the first tree in this repository whose checks are cosmetic.  The rule is that
every entry must name a place in this repository where the practice was followed or
violated.  These checks enforce it, and they also enforce the source policy the rest of
the repository already follows.

Run: python check_practice.py
Requires: nothing beyond the standard library
"""

import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
TREE = HERE.parent
SKILLS = TREE.parent
ROOT = SKILLS.parent

SECTIONS = ("## The practice",
            "## Where this repository followed it, or did not",
            "## What ignoring it costs",
            "## Boundary",
            "## Source")

TYPES = {"epistemic_hygiene", "theory_construction", "conventions",
         "inference_strategy", "practice_of_discovery"}
STATUSES = {"public-domain", "open-access", "copyrighted-readable",
            "commercial-excluded"}
REQUIRED = ("id", "title", "practitioner", "source_author", "source", "source_year",
            "source_status", "type", "version", "checks")


def frontmatter(path):
    match = re.match(r"^---\n(.*?)\n---\n", path.read_text(), re.DOTALL)
    if not match:
        return None, ""
    head = match.group(1)
    fields = dict(re.findall(r"(?m)^([a-z_]+):\s*(.*)$", head))
    return fields, head


def entries():
    """Every entry file in the tree.

    Editor and notebook checkpoint directories are skipped, as they are in every other
    walker in this repository.  A first draft did not skip them, and a stray
    .ipynb_checkpoints copy made the tree appear to hold seven entries rather than
    five.  The files are gitignored, so the failure appeared only in a working tree
    and not in a clean checkout, which is the worst way for it to appear.
    """
    found = []
    for path in sorted(TREE.rglob("*.md")):
        if path.name in ("README.md", "SCHEMA.md", "sources.md"):
            continue
        if any(part.startswith(".") for part in path.parts):
            continue
        fields, head = frontmatter(path)
        if fields is not None:
            found.append((path, fields, head))
    return found


ENTRIES = entries()


def observed_paths(head):
    match = re.search(r"(?m)^observed_in:\s*\n((?:\s+-\s+\S+\n)+)", head + "\n")
    if not match:
        return []
    return [line.strip(" -\n") for line in match.group(1).splitlines() if line.strip()]


def check_the_tree_parses():
    """Thirteen entries across twelve practitioners, each with the required fields.

    The field presence is verified before anything indexes a field.  A first draft did
    the reverse and a missing key ended the run in a traceback with the remaining
    checks unreported, which is the same defect that was fixed in the software-map
    checker and is worth not repeating.
    """
    assert len(ENTRIES) == 13, len(ENTRIES)
    for path, fields, _ in ENTRIES:
        for field in REQUIRED:
            assert field in fields, f"{path.name}: missing '{field}'"
    for path, fields, _ in ENTRIES:
        assert fields["practitioner"] == path.parent.name, path.name
    assert len({f["practitioner"] for _, f, _ in ENTRIES}) == 12


def check_every_entry_names_a_place_in_this_repository():
    """The rule this tree exists under.  An entry that cannot point at a concrete
    episode in this work is a book note, and the whole tree would be one."""
    for path, _, head in ENTRIES:
        cited = observed_paths(head)
        assert len(cited) >= 2, f"{path.name}: only {len(cited)} observed_in entries"
        for target in cited:
            assert (ROOT / target).is_file(), f"{path.name}: no such file '{target}'"


def check_the_citations_reach_outside_this_tree():
    """A tree that only cited itself would satisfy the letter of the rule and none of
    its point, so every entry must name work in another tree."""
    for path, _, head in ENTRIES:
        outside = [t for t in observed_paths(head)
                   if not t.startswith("skills/scientific_practice/")]
        assert len(outside) >= 2, f"{path.name}: cites too little outside this tree"


def check_no_commercial_source_anchors_an_entry():
    """The rule that removed a standard textbook from this repository, enforced here.

    A commercial book cannot anchor a file.  Two obvious candidates for this tree are
    excluded by it, and the README says so rather than leaving the absence unexplained.
    """
    for path, fields, _ in ENTRIES:
        assert "source_status" in fields, f"{path.name}: no source_status"
        status = fields["source_status"]
        assert status in STATUSES, f"{path.name}: source_status '{status}'"
        assert status != "commercial-excluded", (
            f"{path.name}: a commercial source cannot anchor an entry")


def check_the_vocabularies_and_the_year():
    for path, fields, _ in ENTRIES:
        assert "type" in fields and "source_year" in fields, f"{path.name}: incomplete"
        assert fields["type"] in TYPES, f"{path.name}: type '{fields['type']}'"
        year = int(fields["source_year"])
        assert 1800 < year < 2100, f"{path.name}: source_year {year}"


def check_nothing_declares_a_persona():
    """The distinction this tree is built on.  A historical scientist cannot consent to
    being impersonated, so no entry may declare one."""
    for path, fields, head in ENTRIES:
        assert "persona" not in fields, f"{path.name}: declares a persona"
        assert "persona:" not in head, f"{path.name}: declares a persona"
    readme = (TREE / "README.md").read_text()
    assert "cannot consent" in readme
    assert "personas/" in readme


def check_every_required_section_is_present():
    for path, _, _ in ENTRIES:
        text = path.read_text()
        for section in SECTIONS:
            assert section in text, f"{path.name}: no '{section}' section"


def check_the_boundary_sections_are_substantive():
    """Each entry must say where its source's claim stops.  A boundary that is a
    sentence is a gesture; the knowledge tree's equivalent section is enforced the
    same way."""
    for path, _, _ in ENTRIES:
        text = path.read_text()
        body = text.split("## Boundary", 1)[1].split("## Source", 1)[0]
        assert len(body.strip()) > 300, f"{path.name}: boundary is too thin"


def check_the_practitioners_are_not_quoted_at_length():
    """Cite, never transcribe.  No quoted run of more than 25 words, checked by
    looking for long quoted spans."""
    for path, _, _ in ENTRIES:
        for quote in re.findall(r"[“\"]([^”\"]{2,})[”\"]",
                                path.read_text()):
            assert len(quote.split()) <= 25, f"{path.name}: long quotation"


CHECKS = [
    ("structural  thirteen entries, twelve practitioners, fields complete",
     check_the_tree_parses),
    ("THE RULE    every entry names a place in this repository, and it exists",
     check_every_entry_names_a_place_in_this_repository),
    ("THE RULE    and at least two of those places are outside this tree",
     check_the_citations_reach_outside_this_tree),
    ("policy      no commercial source anchors an entry",
     check_no_commercial_source_anchors_an_entry),
    ("structural  type and source_year are well formed",
     check_the_vocabularies_and_the_year),
    ("consent     no entry declares a persona, and the README says why",
     check_nothing_declares_a_persona),
    ("structural  every required section is present",
     check_every_required_section_is_present),
    ("structural  every boundary section is substantive",
     check_the_boundary_sections_are_substantive),
    ("policy      cited, not transcribed: no long quotations",
     check_the_practitioners_are_not_quoted_at_length),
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
