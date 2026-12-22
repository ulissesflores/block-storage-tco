# ADR-003. Resealing the tree without touching the release the DOI points to

- Status: accepted
- Date: 2026-12-22

## Context

The tree seal (`tree_hash` in `provenance.json`) covers every published file, so any new file, even a workflow or a
README translation, makes `python3 make_provenance.py --verify` fail until the seal is rebuilt. The repository gained a
security baseline (ADR-002), community files, a five-language README with generated art, and fixes to the integrity layer
itself. The release `v1.7.1` and its DOI must keep meaning exactly what they meant when they were minted.

## Decision

1. The seal is rebuilt once, as the last change of this version. The seal of `v1.7.1` (and of `main` after its DOI was
   recorded) is kept in [`docs/seal-history.json`](../seal-history.json) and can still be verified by checking out that
   commit; the DOI keeps resolving to that release.
2. Nothing the study measured changes: the two stages bridged to the sealed chain (frozen environment, 46 price
   records), the 16 tables and the five figures are byte-identical to `v1.7.1`.
3. The terminal recordings in `assets/demo/` print the seal, so they are outside it (they would otherwise be circular);
   `make_provenance.py` lists the prefix explicitly and a test pins it.
4. `make_provenance.py --verify` now also checks `checksums.sha256` on its own, not only through `provenance.json`, and
   its record names the last run of the chain (`20260816-premio-isolado-v31`) instead of an earlier one.

## Alternatives considered

- Leave the seal failing on the branch: rejected, a red integrity check is a defect, not a status.
- Exclude the new files from the seal: rejected, a seal that skips what was added later seals less each time.
- Cut a new release and DOI for documentation changes: not decided here; the version in the metadata stays `1.7.1`.

## Consequences

- The tree seal now differs from the one printed for `v1.7.1`; both are on record and the reason is stated.
- Later changes to any published file need the same step, in the same pull request.
