# ADR-004. A lint gate that fails, a written test policy, and hash-pinned tools

- Status: accepted
- Date: 2026-12-22

## Context

The lint job of the CI ran `ruff check .` with `continue-on-error: true` because the code was carried over from a sealed
working tree before the lint configuration existed (ADR-003; the digests of the carried-over files are in
`PROVENANCE.md` section 4). A job that cannot fail protects nothing, and 85 findings sat behind it. `CONTRIBUTING.md` asked
for tests with changed numbers but did not say that new behaviour needs a test, and the commands that run the tests were
not written down apart from `run_all.py`. The two `pip install` steps of the CI were not pinned by hash.

## Decision

1. The lint job fails the build. No file of `src/` and no sealed test is edited: their digests are part of the record, and
   a style fix is not worth a new divergence from the sealed copies. The one public-only file with findings
   (`tests/test_provenance.py`) is fixed.
2. Two style-only rules are off for the whole repository, in `pyproject.toml`, with the reason next to them: `E501` (line
   length, 27 lines) and `E741` (the one-letter loop name `l` for a row, 29 uses). They are style, not defects.
3. The 27 remaining findings (8 kinds: import order, `datetime.UTC`, a deprecated import, an unused import, an f-string
   without a placeholder, `raise` without `from`, `zip` without `strict=`, an unused loop name) are in 10 carried-over files
   and are accepted file by file, with the exact rules, in `[tool.ruff.lint.per-file-ignores]`. That is 0.63 findings per
   100 lines of `src/` and `tests/` (4,295 lines). A new file, or a new kind of finding in those files, fails the job.
4. `CONTRIBUTING.md` and the pull request template state the policy: new or changed behaviour comes with a test in
   `tests/` in the same pull request, and give the commands (`python3 -m unittest discover -s tests -q`, `ruff check .`).
5. `ruff` is installed in the CI with `--require-hashes` from `.github/requirements/ruff.txt` (compiled with
   `uv pip compile --generate-hashes`), and Dependabot watches that folder. The figure job keeps `pip install -r
   requirements.txt` unpinned on purpose: today `matplotlib` resolves `pillow 13.0.0`, which has a published advisory
   (GHSA-rr9w-vmjp-9cg9, medium, no patched version yet), and a hash-pinned copy of it would only turn a transient
   state of an informational job into a permanent file. It is pinned the day a patched `pillow` exists. The sealed Track 1
   environment is not touched, it needs no package.
6. The tree is resealed as the last step, in the same pull request, and the seal of `main` before this change is added to
   [`docs/seal-history.json`](../seal-history.json). Tables, figures, the 46 price records and the environment file are
   byte-identical; `run_all.py` rebuilds the tables and the diff is empty.

## Alternatives considered

- Keep the lint job tolerant: rejected, new findings would grow unseen.
- Fix the 27 findings and rename every `l`: rejected, it edits 10 carried-over files and makes 3 more of them diverge from
  the sealed copies (section 4 of `PROVENANCE.md` counts 83 byte-identical files), for style.

## Consequences

- A lint finding in new code now fails the pull request, so it is fixed or the rule is argued here.
- The seal of `v1.7.1` (the release the DOI points to) is untouched.
