# Falling back to exploration

Every code map is a dated snapshot of software under active development. It saves the
first twenty minutes of reading a repository; the installed code is the authority.

## When to stop trusting the map and go look

Any one of these is enough:

- an import path, class, function, or keyword argument named in the map does not exist
- a signature accepts different arguments than the map shows
- the installed version differs from the `mapped_against` field in the skill frontmatter
- the map is silent on what you need, and you are about to guess
- you are about to tell someone that this package cannot do something

"It is not in the code map" and "the package cannot do it" are different claims, and
only the second one needs the repository open.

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

`inspect.signature` settles keyword-argument questions in one line.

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

Tests are the most reliable documentation in a research code, because they are run.
`tests/` or `test/` first, `tutorials/` or `examples/` second. Both are named in each
`CODEMAP.md`.

**5. Only then, the web.** The repository, PyPI page, and documentation site for each
package are in the `Links` table of its `SKILL.md`. Docs for research software usually
lag the code, so prefer the checkout when the two disagree.

## After you explore

State in one line of the answer which version you have and where it departed from the
map.

Then fix the map: correct the `CODEMAP.md` and bump the `version` and `mapped_against`
fields in the sibling `SKILL.md`. A stale map reads as authoritative.
