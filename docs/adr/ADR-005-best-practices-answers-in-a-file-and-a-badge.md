# ADR-005. The Best Practices answers live in a file in the repository, and the READMEs show the badge

- Status: accepted
- Date: 2026-12-22

## Context

The OpenSSF Best Practices service (https://www.bestpractices.dev) reads a `.bestpractices.json` file at the root of a
repository and proposes its answers from it. Keeping the answers in the repository puts every justification under review
like any other change, and lets a reader check one against the code it cites. The project page is 18549.

## Decision

1. `.bestpractices.json` is added at the root. It records only criteria that are true on `main` (Met or N/A); criteria
   that are unmet or not measured are left out, so the file does not go stale when something changes.
2. The five READMEs show the project badge, which reads the real state of the project and says nothing more.
3. The tree seal covers every published file (ADR-003), so the two changes reseal the tree as the last step. The seal
   before this change goes to [`docs/seal-history.json`](../seal-history.json). No file of `src/`, no sealed test, no
   table, figure or price record changes; `run_all.py` rebuilds the tables with an empty diff.

## Alternatives considered

- Keep the file outside the seal: rejected, the seal is defined as every published file and a hidden exception is
  harder to explain than a new seal.
- Fill the form by hand on the site only: rejected, nothing would let a reader compare an answer with the code.

## Consequences

- A change to an answer is a pull request, with the CI and the seal check.
- The seal of `v1.7.1` (the release the DOI points to) is untouched.
