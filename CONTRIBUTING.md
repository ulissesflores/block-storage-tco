# Contributing

This repository is the evidence and computation behind a dated price comparison. The most useful contribution is a
check: a number that does not match its source, a unit that was read wrongly, an assumption the data do not support, a
price that the provider's public endpoint served differently on the captured day.

Prices are a snapshot of **2026-08-13**. A price that has changed since is not an error here; a price that was
different **on that day** is.

## Challenge a number or a price

Open an issue (the "Challenge a number or a price" form) with:

- the number or sentence, and where it is (file and line, or table and row);
- the file that produced it ([`output/tabelas/`](output/tabelas/), or the raw body under
  [`data/precos/`](data/precos/));
- the computation you did instead, and what you expected.

A confirmed problem is fixed in a new version, with the earlier text kept and the correction dated; sealed files are
never edited silently ([`SECURITY.md`](SECURITY.md) and [`PROVENANCE.md`](PROVENANCE.md) explain what is sealed).

Security and privacy problems are not issues: see [`SECURITY.md`](SECURITY.md).

## Check your copy before reporting

```bash
python3 make_provenance.py --verify   # your files are the published files
python3 run_all.py                    # rebuild every table, run the tests, verify the integrity
python3 -m unittest discover -s tests -q   # the test suite alone (standard library `unittest`)
ruff check .                          # the linter the CI runs
```

What can and cannot be re-run is in [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md): the frozen price bodies are evidence
and are never re-captured over.

## Pull requests

Welcome for documentation, translations of the README by native speakers, and the infrastructure code (`run_all.py`,
`make_provenance.py`, `assets/brand/`). Before opening one:

- `python3 run_all.py` passes (the tests read the regenerated tables);
- new or changed behaviour of the code (the cost model, the capture, the integrity layer) comes with a test in
  [`tests/`](tests/) in the same pull request;
- a changed number is changed in the test that locks it, and the README follows the table, never the other way round;
- nothing in `data/precos/` or `PREREGISTRATION.md` changes: they are frozen evidence and a frozen plan.

Every change reaches `main` through a pull request that passes the checks, with signed commits.

Contributions are licensed under the terms in [`NOTICE`](NOTICE): Apache-2.0 for code, CC BY 4.0 for data and text.
Please follow the [Code of Conduct](CODE_OF_CONDUCT.md).
