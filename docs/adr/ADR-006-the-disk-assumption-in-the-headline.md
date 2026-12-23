# ADR-006. The disk assumption goes to the headline, and the known limits are computed by a test

- Status: accepted
- Date: 2026-12-23

## Context

A sentence added to the README on 2026-12-22 said that no known limit changes which provider is cheaper. Release `v1.7.1`,
the latest with a DOI, does not have it. Running the published model with general-purpose disks on every server gives the
opposite in phase 1: IBM Cloud is USD 25,669.61 cheaper.

The study assumes 10 IOPS per GB for four servers. Two of them (`banco-4` and `app-4`, whose IOPS target comes from amendment 03) have a high-throughput requirement, and
for `banco-4` the design states that without provisioned IOPS the requirement is not met. So this is a sensitivity test, not
a second result, but a reader needs it to read the first one. A test recomputes the block costs from the price records and
combines them with the other costs of the model; it gives the same gap.

The other two, `banco-1` and `banco-5`, move the phase 1 gap most. The server mapping of the sealed plan gives them the
10 IOPS tier; its parity matrix names only `banco-4` and `app-4`. Amendment 03, written after the prices were captured,
records the conflict and keeps the tier, with the same target on AWS, which raises the AWS cost. With general-purpose disks
on those two, the gap falls from 97,832.16 to 10,164.35, and block storage still differs by more than the gap (22,838.79).

Two effects in the limits table were wrong: the growth of the gp3 disk alone is −1,330.47, not −1,651.84, and 1,000 GB per
terabyte moves the gap by +161.41, not −161.41.

## Decision

1. The first paragraph and two finding cards state the gap with general-purpose disks on the two databases, and the reversal
   on every server, named as a sensitivity test.
2. `tests/test_known_limits.py` recomputes every effect that has a number in the table, from the published model.
3. The phase 1 corrections are run together. They leave a gap of 8,519.26, which replaces a sum of rounded effects.
4. The managed-host correction has no number: its size and sign depend on the hour convention.
5. The README stops saying that every published number has a test. The tests cover the headline results and the limits.
6. The quick start no longer redraws the figures: their bytes depend on the installed fonts, and the seal can then fail.
7. The seal before this change goes to [`docs/seal-history.json`](../seal-history.json).

## Alternatives considered

- Keep the reversal in the sensitivity table only: rejected, the headline would omit what it depends on.
- Change the model and its tables: rejected, the release `v1.7.1` and its DOI must keep their meaning.

## Consequences

- No file of `src/`, table, figure of the study or price record changes.
- The suite checks the effects in the table to the cent, with 0.71 TB and USD 0.28 per million requests as inputs.
- The badge states the number of tests, not that all pass: three need `matplotlib` and are skipped without it.
