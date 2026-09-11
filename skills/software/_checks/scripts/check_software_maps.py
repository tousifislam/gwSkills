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
  7. every knowledge file a map claims to pair with actually exists
  8. every SKILL.md declares its domains from a fixed vocabulary, and that
     vocabulary is the one software/README.md documents

Check 6 is the one that would silently rot the tree for everyone else: a map
that names someone's home directory or conda environment is not portable, and
the failure is invisible to the person who wrote it.

Check 7 was added after five maps were written declaring twenty knowledge pairings
between them, none of which anything verified.  They all resolved, and that was luck:
the same class of reference rotted in the knowledge tree once already, where four
deleted skills stayed referenced by name in fifty places.

Check 3 is a promise to the reader, not bookkeeping.  A map whose reader cannot
find the source is a map they cannot check, and "is this on PyPI" has to be
answered either way: a bare absence reads as an oversight, "not on PyPI" reads
as a fact.

Check 8 is what lets an agent load one domain of the tree rather than all of it.
A misspelt tag does not fail loudly on its own: the map just drops out of every
filter, and nobody notices the package they were never shown.

Run: python check_software_maps.py
"""

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[2]

REQUIRED_FIELDS = ("name", "description", "version", "maturity", "kind", "domain",
                   "package", "mapped_against", "repository", "repository_access",
                   "pypi", "documentation", "related")

# The controlled vocabulary for `domain:`, tag to family.  A map lists one or more
# tags and the first is its primary domain; a family is what a reader filters by.
# software/README.md carries the same table with what each tag matches elsewhere
# in skills/, and check_domain_vocabulary keeps the two equal.
DOMAIN_FAMILIES = {
    "waveform_modelling": "waveforms",
    "numerical_relativity": "waveforms",
    "perturbation_theory": "waveforms",
    "ringdown_and_remnants": "waveforms",
    "searches": "detection",
    "detector_characterization": "detection",
    "data_access": "detection",
    "parameter_estimation": "inference",
    "forecasting": "inference",
    "machine_learning": "inference",
    "lisa": "bands",
    "pulsar_timing": "bands",
    "continuous_waves": "bands",
    "stochastic_background": "bands",
    "populations": "astrophysics",
    "environmental_effects": "astrophysics",
    "lensing": "astrophysics",
    "cosmology": "astrophysics",
    "multimessenger": "astrophysics",
    "tests_of_gr": "astrophysics",
    "llm_agents": "meta",
}

VALID_ACCESS = ("public", "restricted")

# Forges the maps are allowed to name as a source of truth.
FORGES = ("https://github.com/", "https://gitlab.com/", "https://bitbucket.org/",
          "https://git.ligo.org/", "https://gitlab.in2p3.fr/")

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
    """The YAML frontmatter of a Markdown file, as a flat dict of raw strings.

    Returns None for a file that does not exist.  Each check below loops over every
    directory independently, so a missing SKILL.md would otherwise raise out of the
    second check rather than being reported by the first, and the run would end in a
    traceback with the remaining checks unreported.
    """
    if not path.is_file():
        return None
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


def domain_tags(directory):
    """The `domain:` tags of one map, in order, or None if it has no inline list."""
    fields = frontmatter(directory / "SKILL.md")
    if fields is None:
        return None
    match = re.fullmatch(r"\[(.*)\]", fields.get("domain", ""))
    if not match:
        return None
    return [tag.strip() for tag in match.group(1).split(",") if tag.strip()]


def check_shared_files():
    assert (ROOT / "README.md").is_file(), "software/README.md is missing"
    assert (ROOT / "EXPLORATION.md").is_file(), "software/EXPLORATION.md is missing"


def check_domain_vocabulary():
    """The README's domain table is DOMAIN_FAMILIES, and every tag is in use.

    A tag no map carries is a filter that silently returns nothing, which reads as
    "no code exists for this" when the truth is "the tag was never applied".
    """
    text = (ROOT / "README.md").read_text()
    parts = text.split("\n## Domain tags\n", 1)
    assert len(parts) == 2, "software/README.md has no '## Domain tags' section"
    section = parts[1].split("\n## ", 1)[0]
    rows = re.findall(r"(?m)^\| ([a-z_]+) \| `([a-z_]+)` \|", section)
    documented = {tag: family for family, tag in rows}
    assert len(rows) == len(documented), "software/README.md lists a domain tag twice"
    assert documented == DOMAIN_FAMILIES, (
        "software/README.md domain table differs from DOMAIN_FAMILIES: "
        f"{sorted(set(documented.items()) ^ set(DOMAIN_FAMILIES.items()))}")
    used = {tag for directory in software_dirs()
            for tag in (domain_tags(directory) or [])}
    unused = sorted(set(DOMAIN_FAMILIES) - used)
    assert not unused, f"domain tags no map carries: {', '.join(unused)}"


def check_pair_exists(directory):
    assert (directory / "SKILL.md").is_file(), f"{directory.name}: no SKILL.md"
    assert (directory / "CODEMAP.md").is_file(), f"{directory.name}: no CODEMAP.md"


def check_frontmatter(directory):
    fields = frontmatter(directory / "SKILL.md")
    assert fields is not None, f"{directory.name}: SKILL.md has no frontmatter"
    missing = [field for field in REQUIRED_FIELDS if field not in fields]  # noqa

    assert not missing, f"{directory.name}: missing {', '.join(missing)}"
    assert fields["name"] == directory.name, (
        f"{directory.name}: frontmatter name is '{fields['name']}'")
    assert fields["mapped_against"].strip(), f"{directory.name}: empty mapped_against"


def check_repository(directory):
    fields = frontmatter(directory / "SKILL.md")
    assert fields is not None, f"{directory.name}: no SKILL.md to read"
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
    assert fields is not None, f"{directory.name}: no SKILL.md to read"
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
    assert (directory / "SKILL.md").is_file(), f"{directory.name}: no SKILL.md"
    text = (directory / "SKILL.md").read_text()
    for section in REQUIRED_SECTIONS:
        assert section in text, f"{directory.name}: SKILL.md has no '{section}'"
    assert "../EXPLORATION.md" in text, (
        f"{directory.name}: SKILL.md does not point at the exploration protocol")


def check_provenance(directory):
    assert (directory / "CODEMAP.md").is_file(), f"{directory.name}: no CODEMAP.md"
    text = (directory / "CODEMAP.md").read_text()
    assert "**Provenance.**" in text, f"{directory.name}: CODEMAP.md has no provenance"
    assert "the code wins" in text, (
        f"{directory.name}: CODEMAP.md does not defer to the installed code")


def check_knowledge_pairings(directory):
    """Every path in the SKILL.md `knowledge:` list must exist.

    These are relative to skills/, and they are the link that makes a map part of the
    skill set rather than a standalone document.  Nothing else checks them.
    """
    path = directory / "SKILL.md"
    if not path.is_file():
        return
    text = path.read_text()
    match = re.search(r"(?m)^knowledge:\s*\n((?:\s+-\s+\S+\n)+)", text)
    if not match:
        return
    skills_root = ROOT.parent
    for line in match.group(1).splitlines():
        target = line.strip(" -\n")
        if not target:
            continue
        assert (skills_root / target).is_file(), (
            f"{directory.name}: knowledge pairing '{target}' does not exist")


def check_domain(directory):
    tags = domain_tags(directory)
    assert tags is not None, f"{directory.name}: domain is not an inline [list]"
    assert tags, f"{directory.name}: domain is empty"
    assert len(tags) == len(set(tags)), f"{directory.name}: domain repeats a tag"
    unknown = [tag for tag in tags if tag not in DOMAIN_FAMILIES]
    assert not unknown, (
        f"{directory.name}: domain tag not in the vocabulary: {', '.join(unknown)}")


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
    ("every knowledge pairing resolves", check_knowledge_pairings),
    ("domain tags drawn from the vocabulary", check_domain),
    ("no machine-specific paths", check_no_machine_paths),
]

SHARED = [
    ("shared README.md and EXPLORATION.md present", check_shared_files),
    ("domain vocabulary matches the README table, every tag in use",
     check_domain_vocabulary),
]


def main():
    directories = software_dirs()
    print(f"{len(directories)} software maps under {ROOT.name}/\n")

    failures = 0
    total = 0

    for label, check in SHARED:
        total += 1
        try:
            check()
            print(f"  PASS  {label}")
        except AssertionError as exc:
            failures += 1
            print(f"  FAIL  {label}  ({exc})")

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
