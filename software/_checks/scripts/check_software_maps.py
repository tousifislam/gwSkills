"""Structural checks on the software/ code-map tree.

These are not physics checks.  They assert the contract that makes a code map
usable by an agent that was not there when it was written:

  1. every software directory carries both a SKILL.md and a CODEMAP.md
  2. every SKILL.md declares the frontmatter fields a reader needs in order to
     know what the map was built against, and where to go when it is wrong
  3. every SKILL.md gives a working source URL and settles the PyPI question,
     both in the frontmatter and in the Links table
  4. every SKILL.md tells the reader to fall back to exploration, and points at
     the shared protocol
  5. every CODEMAP.md carries its provenance block
  6. nothing in the tree hard-codes a path or an environment from one machine

Check 6 is the one that would silently rot the tree for everyone else: a map
that names someone's home directory or conda environment is not portable, and
the failure is invisible to the person who wrote it.

Check 3 is a promise to the reader, not bookkeeping.  A map whose reader cannot
find the source is a map they cannot check, and "is this on PyPI" has to be
answered either way: a bare absence reads as an oversight, "not on PyPI" reads
as a fact.

Run: python check_software_maps.py
"""

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[2]

REQUIRED_FIELDS = ("name", "description", "version", "maturity", "kind",
                   "package", "mapped_against", "repository", "repository_access",
                   "pypi", "documentation", "related")

VALID_ACCESS = ("public", "restricted")

# Forges the maps are allowed to name as a source of truth.
FORGES = ("https://github.com/", "https://gitlab.com/", "https://bitbucket.org/",
          "https://git.ligo.org/")

REQUIRED_SECTIONS = ("## Links", "## Falling back to exploration")

# Anything that ties a file to one machine.  A code map is for everyone.
MACHINE_SPECIFIC = (
    re.compile(r"/Users/[A-Za-z0-9._-]+"),
    re.compile(r"/home/[A-Za-z0-9._-]+"),
    re.compile(r"\bminiforge3\b"),
    re.compile(r"\bminiconda3\b"),
    re.compile(r"\bkitp-2026\b"),
    re.compile(r"\bkitp-py310\b"),
    re.compile(r"\bpopulation_gpu\b"),
    re.compile(r"\bsymbolic-sr\b"),
    re.compile(r"\bmcp-servers\b"),
    re.compile(r"conda activate"),
)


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


def software_dirs():
    return sorted(path for path in ROOT.iterdir()
                  if path.is_dir() and not path.name.startswith("_")
                  and not path.name.startswith("."))


def check_shared_files():
    assert (ROOT / "README.md").is_file(), "software/README.md is missing"
    assert (ROOT / "EXPLORATION.md").is_file(), "software/EXPLORATION.md is missing"


def check_pair_exists(directory):
    assert (directory / "SKILL.md").is_file(), f"{directory.name}: no SKILL.md"
    assert (directory / "CODEMAP.md").is_file(), f"{directory.name}: no CODEMAP.md"


def check_frontmatter(directory):
    fields = frontmatter(directory / "SKILL.md")
    assert fields is not None, f"{directory.name}: SKILL.md has no frontmatter"
    missing = [field for field in REQUIRED_FIELDS if field not in fields]
    assert not missing, f"{directory.name}: missing {', '.join(missing)}"
    assert fields["name"] == directory.name, (
        f"{directory.name}: frontmatter name is '{fields['name']}'")
    assert fields["mapped_against"].strip(), f"{directory.name}: empty mapped_against"


def check_repository(directory):
    fields = frontmatter(directory / "SKILL.md")
    repository = fields["repository"]
    assert repository.startswith(FORGES), (
        f"{directory.name}: repository is not a forge URL ('{repository}')")
    access = fields["repository_access"]
    assert access in VALID_ACCESS, (
        f"{directory.name}: repository_access is '{access}'")

    text = (directory / "SKILL.md").read_text()
    row = [line for line in text.splitlines() if line.startswith("| Repository |")]
    assert len(row) == 1, f"{directory.name}: expected one Repository row in Links"
    assert repository in row[0], (
        f"{directory.name}: Links Repository row does not carry the frontmatter URL")


def check_pypi(directory):
    fields = frontmatter(directory / "SKILL.md")
    pypi = fields["pypi"]
    assert pypi == "none" or pypi.startswith("https://pypi.org/project/"), (
        f"{directory.name}: pypi is neither a PyPI URL nor 'none' ('{pypi}')")

    text = (directory / "SKILL.md").read_text()
    row = [line for line in text.splitlines() if line.startswith("| PyPI |")]
    assert len(row) == 1, f"{directory.name}: expected one PyPI row in Links"
    if pypi == "none":
        assert "not on PyPI" in row[0], (
            f"{directory.name}: Links PyPI row should say 'not on PyPI'")
    else:
        assert pypi in row[0], (
            f"{directory.name}: Links PyPI row does not carry the frontmatter URL")


def check_sections(directory):
    text = (directory / "SKILL.md").read_text()
    for section in REQUIRED_SECTIONS:
        assert section in text, f"{directory.name}: SKILL.md has no '{section}'"
    assert "../EXPLORATION.md" in text, (
        f"{directory.name}: SKILL.md does not point at the exploration protocol")


def check_provenance(directory):
    text = (directory / "CODEMAP.md").read_text()
    assert "**Provenance.**" in text, f"{directory.name}: CODEMAP.md has no provenance"
    assert "the code wins" in text, (
        f"{directory.name}: CODEMAP.md does not defer to the installed code")


def check_no_machine_paths(directory):
    for path in sorted(directory.glob("*.md")):
        text = path.read_text()
        for pattern in MACHINE_SPECIFIC:
            found = pattern.search(text)
            assert found is None, (
                f"{directory.name}/{path.name}: machine-specific '{found.group(0)}'"
                if found else "")


PER_DIRECTORY = [
    ("SKILL.md and CODEMAP.md present", check_pair_exists),
    ("frontmatter complete and named for its directory", check_frontmatter),
    ("forge URL declared and echoed in Links", check_repository),
    ("PyPI URL or an explicit 'not on PyPI'", check_pypi),
    ("Links and exploration-fallback sections present", check_sections),
    ("CODEMAP.md provenance block present", check_provenance),
    ("no machine-specific paths", check_no_machine_paths),
]


def main():
    directories = software_dirs()
    print(f"{len(directories)} software maps under {ROOT.name}/\n")

    failures = 0
    total = 0

    total += 1
    try:
        check_shared_files()
        print("  PASS  shared README.md and EXPLORATION.md present")
    except AssertionError as exc:
        failures += 1
        print(f"  FAIL  shared files  ({exc})")

    for label, check in PER_DIRECTORY:
        bad = []
        for directory in directories:
            total += 1
            try:
                check(directory)
            except AssertionError as exc:
                failures += 1
                bad.append(str(exc))
        if bad:
            print(f"  FAIL  {label}")
            for message in bad:
                print(f"          {message}")
        else:
            print(f"  PASS  {label}  ({len(directories)} maps)")

    print()
    if failures:
        print(f"{failures} of {total} checks failed")
        raise SystemExit(1)
    print(f"all {total} checks passed")


if __name__ == "__main__":
    main()
