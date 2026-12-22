# ADR-002. Security baseline and a protected main branch

- Status: accepted
- Date: 2026-12-21

## Context

The repository is public and cited. Third parties score its supply-chain practices with OpenSSF Scorecard. Several checks
are cheap to satisfy and say nothing about the research itself: pinned actions, minimal workflow permissions, a
security policy, static analysis, automated update proposals and a protected default branch. Sealed or released content
must stay exactly as published.

## Decision

1. Every GitHub Action is pinned to a full commit SHA with its tag in a comment; every workflow declares
   `permissions: contents: read` at the top, and the checkout step does not persist credentials.
2. `scorecard.yml` publishes the Scorecard result; `codeql.yml` runs CodeQL (language list in the workflow) as a workflow,
   not as the repository's "default setup", so the analysis shows up in merged pull requests.
3. `dependabot.yml` proposes monthly updates for Actions and Python requirements. A proposal that would change a sealed or
   released environment is not merged into this version.
4. `SECURITY.md` names a private reporting channel and response times.
5. The default branch is protected by a ruleset with no bypass: pull requests only (squash), signed commits, linear
   history, no force push or deletion, required status checks, and secret scanning with push protection.
6. Only workflow, policy and documentation files are added; no price record, table or figure changes, and no tag or release
   is created. The tree seal covers every published file, so it has to be rebuilt; ADR-003 records how.

## Alternatives considered

- GitHub's CodeQL "default setup": rejected, because Scorecard does not score it without a merged pull request.
- Requiring a second reviewer: rejected, there is one maintainer; faking approval would misstate the review process.
- Hash-pinning every `pip install` in the existing CI: deferred; the current installs are version-constrained and the
  sealed environment is recorded in the requirements files, so changing the install path is a separate change.

## Consequences

- Scorecard checks that remain structurally low are stated, not hidden: Code-Review and Contributors (one maintainer),
  Fuzzing (not detected for Python property tests), Maintained (age of the repository), and Branch-Protection above the
  single-maintainer tier. CII-Best-Practices stays at zero until the project is registered.
- Pinned-Dependencies stays below the maximum until pip installs in CI are pinned by hash.
- Every later change reaches the default branch through a pull request that passes CI.
