# Security policy

This repository is audited public-cloud price captures and a deterministic total-cost-of-ownership model, with a SHA-256 seal. It runs no service, holds no secrets and accepts no user data.

## What counts as a security issue here

- A way to make the integrity check (`python make_provenance.py --verify`) pass on altered content, or fail on unaltered content.
- Code in `src/`, `tests/`, `run_all.py` and `make_provenance.py` that executes untrusted input, writes outside the paths it documents, or overwrites a frozen file.
- A vulnerable dependency (see the requirements files) that matters for running the code.
- Personal or secret data that was published by mistake.

Scientific or editorial disagreements (a wrong assumption, a mis-stated result) are not security issues; open a public
issue for those.

## Reporting

Report a vulnerability privately at
https://github.com/ulissesflores/block-storage-tco/security/advisories/new (the "Security" tab, "Report a vulnerability").
Do not open a public issue for a security problem. Please include what you ran, what you expected and what happened.

## Disclosure

You can expect an acknowledgement within 14 days and a decision on whether the report is in scope within 30 days. A
confirmed vulnerability is disclosed in a public security advisory once a fix is published, or after 90 days if no fix is
possible, crediting the reporter unless they ask otherwise. Frozen content (the captured price bodies in `data/`, `PREREGISTRATION.md` and `output/`) is corrected by a dated
erratum or a new version, never by silently editing a sealed file.

## Supported versions

Only the latest tagged release and the main branch is maintained, and only for the issues above.
