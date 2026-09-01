# Falling back to exploration

Every code map in this tree is a **snapshot with a date on it**. The software it
describes is under active development and will move; the snapshot will not move with
it. A map is a way to skip the first twenty minutes of reading a repository, not a
substitute for the repository.

**The installed code is the authority. This tree is a starting point.**

## When to stop trusting the map and go look

Any one of these is enough:

- an import path, class, function, or keyword argument named in the map does not exist
- a signature accepts different arguments than the map shows
- the installed version differs from the `mapped_against` field in the skill frontmatter
- the map is silent on what you need, and you are about to guess
- you are about to tell someone that this package cannot do something

The last one matters most. A map is a list of what was found, never a proof of what
is absent. "It is not in the code map" and "the package cannot do it" are different
claims, and only the second one needs the repository open.

## How to look, cheapest first

**1. Ask the installed package what it is.**

```python
import <package>
print(getattr(<package>, "__version__", "no __version__"))
print(<package>.__file__)
```

Compare that version with `mapped_against`. If they differ, treat every specific
claim in the map as a hypothesis.

**2. Ask the object.**

```python
help(<package>.<thing>)
import inspect
print(inspect.signature(<package>.<thing>))
print(inspect.getsource(<package>.<thing>))
```

`inspect.signature` settles keyword-argument questions in one line and is almost
always faster than reading the file.

**3. Enumerate the real public surface.**

```bash
ROOT=$(python -c "import <package>, pathlib; print(pathlib.Path(<package>.__file__).parent)")
grep -rnE '^(class |def )' "$ROOT" --include='*.py'
```

For a repository you have checked out rather than installed, run the same `grep` at
the repository root. For compiled extensions (`pyseobnr`, `teobresums`, parts of
`gwsurrogate`) the Python-level `grep` stops at the `.so` boundary; use `dir()` on
the imported module and read the C sources named in the map.

**4. Read the tests, then the tutorials.**

Tests are the most reliable documentation in a research code, because they are the
part that is run. `tests/` or `test/` first, `tutorials/` or `examples/` second.
Both are named in each `CODEMAP.md`.

**5. Only then, the web.** The repository, PyPI page, and documentation site for each
package are in the `Links` table of its `SKILL.md`. Docs for research software lag
the code more often than not, so prefer the checkout when the two disagree.

## After you explore

Say what you found, in the answer, in one line: which version you actually have and
where it departed from the map.

Then **fix the map**. A code map that silently rots is worse than none, because it
reads as authoritative. If a `CODEMAP.md` here is wrong, correct it and bump the
`version` and `mapped_against` fields in the sibling `SKILL.md`. Do not repair it
only in your head for the length of one conversation.
