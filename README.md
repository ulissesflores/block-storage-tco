<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-en-dark.svg">
  <img alt="block-storage-tco: In phase 1, block storage alone differs by more than the whole gap between the providers. Sensitivity test: with slower disks, the ranking reverses." src="assets/brand/banner-en-light.svg" width="100%">
</picture>

**Two public clouds, one migration, 36 months: in phase 1, block storage alone is USD 110,506.60 apart, more than the entire gap between the two providers.**

**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.21955051-0f766e)](https://doi.org/10.5281/zenodo.21955051)
![code: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-0f766e)
![docs and derived outputs: CC BY 4.0](https://img.shields.io/badge/docs%20%26%20outputs-CC--BY--4.0-0f766e)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-0f766e)
![tests: 99](https://img.shields.io/badge/tests-99-0f766e)
![prices captured 2026-08-13](https://img.shields.io/badge/prices%20captured-2026--08--13-c2410c)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18549/badge)](https://www.bestpractices.dev/projects/18549)

</div>

> [!IMPORTANT]
> **Finding.** For a twelve-server migration priced in São Paulo on **13 August 2026**, AWS is cheaper than IBM Cloud in
> both phases. In phase 1 the gap is **USD 97,832.16 over 36 months**, with a higher disk target (10 IOPS per GB) on
> four of the twelve servers. The sealed plan contradicts itself on two of the four: its server mapping gives them the
> higher target, but its parity matrix does not. An amendment made after the prices were captured recorded the conflict
> and kept the higher target, the same on both clouds. With general-purpose disks on those two, the gap falls to **USD
> 10,164.35**. In a sensitivity test with a target of 3 IOPS per GB on all twelve, IBM Cloud is **USD 25,669.61**
> cheaper (see Known model limits).

> [!WARNING]
> **Prices are a photograph, not a price list.** Every price here was served on **2026-08-13** and is not today's price.
> The workload of the twelve servers is synthetic (a declared assumption, not telemetry). Read the result as
> "under these prices and these assumptions", and re-capture before reusing any number.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-en-dark.svg">
  <img alt="110,507 USD, block-storage difference over 36 months (phase 1); 97,832 USD, total gap between the providers (phase 1); 10,164 USD, phase 1 gap with general-purpose disks on two database servers; −25,670 USD, sensitivity test: phase 1 with general-purpose disks on all servers; IBM is cheaper" src="assets/brand/cards-en-light.svg" width="100%">
</picture>

This repository is the **evidence and computation** behind a case study on migrating an on-premises estate to public
cloud: the price records captured from the providers' public endpoints, the public version of the code that captured them, the deterministic
cost and queueing models built on top, tests of the headline results and of the computed limits, and a cryptographic bridge to the
sealed provenance chain of the study. The **text of the article is deliberately not here**; scope and rationale are in
[`docs/adr/ADR-001-scope-and-divergences.md`](docs/adr/ADR-001-scope-and-divergences.md).

## What this contributes

1. **Prices that can be audited, not quoted.** 46 JSON price records (43 from the providers' public APIs, 3 tables
   extracted from public pages) and 4 saved HTML pages, all captured on 2026-08-13 with the request path recorded. The
   AWS records hold the products that were queried, with the SHA-256 of the complete provider file recorded beside
   them. 96 of the 110 lines of [`output/tabelas/dimensionamento.csv`](output/tabelas/dimensionamento.csv) list a source file; the other 14 (object storage, egress, network, the cluster control plane) say `ver trilha`; their unit prices, except the IBM control plane, which the model takes as free, are in [`output/tabelas/precos-unitarios.csv`](output/tabelas/precos-unitarios.csv).
2. **A cost plan recorded before the price capture, and its changes on the record.** The sizing grid, the demand vector,
   the commercial-parity matrix and the break condition were sealed before the first price file
   ([`PREREGISTRATION.md`](PREREGISTRATION.md), which already cites two prices seen while it was written; the ledger records the order, self-attested, with no external timestamp). Eight dated amendments followed, each one a file in `configs/`; the largest one moved the phase 2 gap from 96.5% to 23.0%.
3. **A pipeline that rebuilds the numbers.** `python3 run_all.py` regenerates all 16 CSV tables from the frozen price
   records, runs 99 tests and verifies the integrity seal.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/gap-en-dark.svg">
  <img alt="Per-item decomposition of the 36-month gap between IBM Cloud and AWS in both phases: block storage is 110,507 USD in phase 1 against a total gap of 97,832 USD, and 216,751 USD in phase 2 against 128,447 USD" src="assets/brand/gap-en-light.svg" width="100%">
</picture>

## See it work

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="Terminal recording: python3 make_provenance.py --verify recomputes the tree seal and the two stages of the sealed chain; python3 run_all.py regenerates the tables and the tests pass" src="assets/demo/verify-light.gif" width="760">
</picture>
</p>

## At a glance

| | |
|---|---|
| Capture date | 2026-08-13 (single day, both providers) |
| Regions | IBM Cloud `br-sao` · AWS `sa-east-1` |
| Currency and billing country | USD and `USA` on both sides (locked before capture) |
| Horizon | 36 months, 730 hours per month |
| Evidence | 46 JSON price records + 4 HTML pages, hashes sealed |
| Model | standard library only; `matplotlib` only to redraw the figures |
| Tests | 99 (three of them need `matplotlib` and are skipped without it) |

## Quick start

```bash
git clone https://github.com/ulissesflores/block-storage-tco.git
cd block-storage-tco
python3 run_all.py                 # standard library only
```

Expected tail of the output:

```text
=== tests ===
Ran 99 tests in 2.9s

OK (skipped=3)

=== integrity (fresh checksums + bridge to the sealed chain) ===
[OK] 179 files verified
[OK] tree_hash <recomputed over this tree; the value is recorded in provenance.json>
[OK] sealed stage 'environment' recomputes to e116b39d689216d7ee6b936adc6133dd8532071fa07ce16c39fa2c379b1e543d
[OK] sealed stage 'data' recomputes to d1221100a76ce4e0bdd90dedd20e029d063a3b46d7a31f9bb706b63173d5ca95

[OK] every result regenerated, every test green, integrity verified
```

The two `sealed stage` lines are stage hashes of the study's **sealed provenance chain**, recomputed here from the
published files. See [`PROVENANCE.md`](PROVENANCE.md).

## Results

**The estate.** Twelve servers: six database servers (`banco-1` to `banco-6`) and six application servers (`app-1` to `app-6`), from 2 to 8 vCPU, 4 to 32 GB of RAM and 100 to 2,048 GB of disk; three of them (`banco-1`, `app-2`, `app-6`) carry a service requirement that the sizing multiplier applies to, and only `app-2` has a latency target. **Phase 1** moves them as they are to virtual servers (lift-and-shift); **phase 2** modernises the design: managed databases, Kubernetes and serverless where the design says so.

36-month total cost of ownership, sized to the specification of the twelve servers
([`output/tabelas/tco-resumo.csv`](output/tabelas/tco-resumo.csv)):

| Phase | IBM Cloud (USD) | AWS (USD) | Gap (USD) | IBM costs more | Lower |
|---|---:|---:|---:|---:|---|
| 1: lift-and-shift | 384,802.19 | 286,970.04 | 97,832.16 | 34.1% | AWS |
| 2: modernisation | 686,676.61 | 558,229.74 | 128,446.87 | 23.0% | AWS |

Where the gap comes from, phase 1 ([`output/tabelas/tco-por-item.csv`](output/tabelas/tco-por-item.csv)):

| Cost item | IBM Cloud (USD) | AWS (USD) | Difference (USD) |
|---|---:|---:|---:|
| **Block storage** | 181,525.31 | 71,018.72 | **+110,506.60** |
| Compute | 115,526.88 | 118,874.95 | −3,348.07 |
| Object storage | 38,432.38 | 52,483.60 | −14,051.22 |
| Data transfer out | 39,912.54 | 33,177.60 | +6,734.94 |
| Backup | 5,761.07 | 7,867.37 | −2,106.30 |
| Load balancers | 3,644.01 | 3,547.80 | +96.21 |

Phase 2, where both clouds pay for the same number of compute replicas; shares add up to 100% before rounding and exceed it for block
storage because the managed-service surcharge runs the other way
([`output/tabelas/decomposicao-do-gap.csv`](output/tabelas/decomposicao-do-gap.csv)):

| Cost item | IBM Cloud (USD) | AWS (USD) | Difference (USD) | Share of gap |
|---|---:|---:|---:|---:|
| **Block storage** | 340,314.80 | 123,563.31 | **+216,751.50** | 168.7% |
| Managed-service surcharge | 70,926.82 | 160,712.71 | −89,785.89 | −69.9% |
| Compute | 192,486.68 | 186,065.91 | +6,420.77 | 5.0% |
| Object storage | 38,432.38 | 52,483.60 | −14,051.22 | −10.9% |
| Data transfer out | 39,912.54 | 33,177.60 | +6,734.94 | 5.2% |
| Backup | 2,186.56 | 0.00 | +2,186.56 | 1.7% |
| Load balancers | 1,500.98 | 1,182.60 | +318.38 | 0.2% |
| AI layer | 915.84 | 1,044.00 | −128.16 | −0.1% |

![36-month TCO decomposed by cost item](output/figuras/figura-4-tco-empilhado.png)

Two sizing methods were compared: **iso-specification** (match the vCPU and RAM of each existing server) and
**iso-SLA** (add headroom until the estimated 95th percentile of response time fits the 200 ms requirement). The
queueing model derives the operating point instead of assuming it: at the baseline coefficient of variation of service time (1.2), ×1.50 is the smallest multiplier in the
pre-registered grid whose estimated p95 (166.26 ms) fits the target
([`output/tabelas/filas-ponto-iso-sla.csv`](output/tabelas/filas-ponto-iso-sla.csv)). The percentile comes from a
heavy-traffic approximation applied at a utilisation of 0.5, outside the regime it was derived for: read it as an
illustration of where the operating point sits, not as a measured latency.

## What is and is not claimed

| Claimed | Not claimed |
|---|---|
| The frozen records report a capture on 2026-08-13 from public endpoints and carry the request addresses; the tests check the checksums of the published files | That any of them is the price today, or that the hashes prove what the providers served |
| The arithmetic on top of them is deterministic and re-runnable: 16 of 16 tables are regenerated byte for byte | That the workload is real: arrival rate, service time and variation are declared assumptions about a fictional company |
| AWS is cheaper in both phases at every point of the pre-registered sweep | That the percentage gap is stable: it moves with the sizing method, from 26.2% to 34.1% (phase 1) |
| With the disk performance assumed, block storage is larger than the whole gap in both phases, so removing that line reverses the ranking | That it holds for any disk: a sensitivity test with general-purpose disks on every server reverses phase 1 (see Known model limits) |
| The self-attested ledger records the plan before the first price file; the later changes published here are dated amendments | That the verdict "cannot be tuned": eight amendments were made after capture started, each one a dated file in `configs/` |
| The pre-registered break condition was evaluated on 24 comparisons (phase × multiplier × provider), fewer than the registered grid; 8 exceed a 10% difference between sizing methods, all at ×2.5 and ×3.0 | That sizing never matters: between ×1.25 and ×2.00, including the operating point, the difference stays between 4.8% and 9.4% |
| Both clouds priced in US dollars at list price, billing country USA | Brazilian taxes and fees (ISS, PIS/COFINS, IOF), IBM's reais price list, negotiated discounts, or what an invoice in São Paulo would show |

**Frozen.** The IBM Cloud `/pricing` responses are not versioned by date, so a capture made today would return other
numbers and could not be compared byte for byte. The 2026-08-13 records are frozen evidence: their hashes are sealed
and `run_all.py` never overwrites them. The capture code is published so the path can be audited and re-run against
today's catalogue, into a different directory.

## Known model limits

The model is looser than the first tables suggest in the places below. The published
numbers above are unchanged, because the release `v1.7.1` and its DOI must keep meaning what they meant; the table says
how far each point could move the **gap**, one at a time, against the published baseline (97,832.16 in phase 1,
128,446.87 in phase 2). `tests/test_known_limits.py` recomputes every effect that has a number. Rounding: differences come from unrounded values; subtracting the rounded totals prints 97,832.15 in phase 1, as the test and the article do.

| Limit | Effect on the gap if corrected | AWS still cheaper |
|---|---|---|
| **IOPS parity.** `banco-1` and `banco-5` are sized on the provisioned-IOPS tier, a pairing decided in amendment 03, after the prices were captured; the sealed matrix names only `banco-4` and `app-4` for it. With both on general-purpose disks, the block line shrinks sharply. The sensitivity table covers `banco-1` only | phase 1: −87,667.81 (to 10,164.35); phase 2: −65,344.01 (to 63,102.86) | yes, both phases |
| **Sensitivity test: general-purpose disks everywhere.** The study assumes 10 IOPS per GB for `banco-1`, `banco-4`, `banco-5` and `app-4` (for `banco-4` and `app-4`, by amendment 03, because the design specified no IOPS target); this row sets the phase 1 disk target of all twelve to 3 IOPS per GB for the 36 months, at the prices of 2026-08-13. `banco-4` and `app-4` are specified for high write or I/O throughput; for `banco-4` the design states that without provisioned IOPS the requirement is not met | phase 1: IBM Cloud cheaper by 25,669.61; phase 2: gap of 56,721.61 | no in phase 1, yes in phase 2 |
| **DocumentDB storage billed three times.** The model multiplies consumed storage by the number of replicas; the AWS tariff is per consumed GB of a shared cluster volume | phase 2: +18,396.03 | yes |
| **Stand-in RDS instance.** The reason recorded for pricing the cluster on a stand-in instance family is not supported by the captured file, which lists the multi-AZ readable-standby product for four sizes | phase 2: −13,718.16 | yes |
| **Billed replicas.** Compute parity holds; disk does not (MongoDB 2 against 3, Redis 2 against 0). The README states parity for compute only | phase 2: +9,198.01 (MongoDB at 2) or −5,940.70 (Redis disk removed) | yes |
| **gp3 allowance and monthly growth.** One free allowance is applied to all replicas together instead of one per volume (alone: +1,347.37), and the cost of month 0, allowance included, is scaled with the disk growth (alone: −1,330.47). The two errors nearly cancel | phase 1: −304.47; phase 2: −15.10 (growth only) | yes |
| **Backup and S3 tier.** Backup stays at its initial size while the disk grows; S3 crosses the 51,200 GB tier in month 32 | phase 1: −659.74 (backup), +23.75 (S3) | yes |
| **SKU tie-break.** The code picks the cheapest SKU, then the smallest; the pre-registration says smallest first. Only ElastiCache changes | phase 2: −1,208.88 | yes |
| **Managed-host unit.** The IBM monthly host price is inferred from per-hour and per-GB-month metrics; only MongoDB reconciles to 730 hours. For the other engines the correction depends on the hour convention, and so does its sign | phase 2: not computed | not shown |
| **Omitted AWS services.** The design lists a NAT Gateway (phase 1) and an API Gateway (phase 2) on AWS; the model prices neither and no tariff for them was captured. Only the NAT Gateway omission is declared (amendment 03) | not computed; both omissions favour AWS | not shown |
| **DocumentDB I/O not billed.** The captured AWS file lists USD 0.28 per million I/O requests; the model bills instances and storage only, and the inputs declare no I/O volume | phase 2: lower if billed (every 100 sustained IOPS is about 2,649.02 over 36 months; about 4,800 would close the gap) | depends on the volume |
| **Managed databases on whole hosts.** IBM managed Redis and PostgreSQL are priced on the next host size up (`banco-6` on 4-16 for a 2-8 need; `banco-3` on 8-32 for 6-24), while the same files list per-vCPU and per-GB rates | phase 2: −16,842.72 if per-resource allocation is allowed | yes |
| **Units and traffic basis.** One terabyte is taken as 1,024 GB although IBM's tiers are decimal (no tier is crossed); the phase 2 IBM load balancer bills data processed on all application egress, including 0.71 TB that runs on serverless | both phases: +161.41 (1,000 GB per TB); phase 2: −304.92 (load balancer base) | yes |
| **Commitment scenario not run.** The pre-registration names a one-year commitment on both sides; no commitment tariff of IBM was captured and the AWS reserved terms in the offer files are not read | not computed | not shown |
| **Latency point.** The p95 at ×1.50 is a heavy-traffic approximation at utilisation 0.5; the per-instance demand is not declared in the inputs | not a cost | n/a |
| **Break condition.** The pre-registered grid is 7 utilisations × 4 variation values × 7 multipliers; the evaluator iterates 24 phase, multiplier and provider comparisons | not a cost | n/a |

What this means for a reader: AWS stays cheaper under each correction computed alone, and the sensitivity test with a target of 3 IOPS per GB reverses phase 1. The phase 1 corrections applied together (IOPS parity, gp3 allowance and growth, backup and S3) leave a gap of 8,519.26, before the NAT Gateway that the design calls for and the model does not price. The **size** of the gap, and in phase 1 its direction, depend on the disk performance assumed. Items were
also found in the capture tooling: the manifest's minimum-evidence gate can print a pass with evidence missing, and the
capture scripts do not isolate a new snapshot from the frozen one. They do not touch the published tables.

## Integrity

Two independent seals, described in full in [`PROVENANCE.md`](PROVENANCE.md):

```bash
python3 make_provenance.py --verify      # this tree matches its own checksums
shasum -a 256 -c checksums.sha256        # or the plain-text digest list
```

- **Tree seal** (`tree_hash`): an RFC 6962 Merkle root over `179` files: every tracked file except `assets/demo/`, `checksums.sha256` and `provenance.json`. The terminal
  recordings in `assets/demo/` print this seal, so they are kept outside it.
- **Bridge to the sealed chain**: two stages of the study's hash chain, the frozen environment and the 46 JSON price
  records, are recomputed here from the published files and compared with the sealed values (last run
  `20260816-premio-isolado-v31`, ROOT `30970fff…`). The four HTML pages and the other sealed files are covered by the tree
  seal only; the stages that hold unpublished files cannot be recomputed here.
- **Seal history.** The tree seal of the release `v1.7.1` that the DOI points to is recorded in
  [`docs/seal-history.json`](docs/seal-history.json), with the reason the current seal differs.

## Layout

```text
run_all.py             single entry point: rebuild -> test -> verify
make_provenance.py     fresh checksums + bridge to the sealed chain
src/                   capture (IBM, AWS), catalogue, cost model, queueing model, figures
configs/               case, load assumptions, technical design, amendments, chain stages
data/precos/api/       43 JSON price records (public API path)
data/precos/manual/    3 price tables extracted from public pages
data/evidencia/        4 saved HTML pages, hashed, kept as evidence of what was served
output/tabelas/        16 CSV files, all regenerated by the published code
output/figuras/        5 figures, redrawn by src/figuras.py (the bytes depend on the fonts; a redraw can fail the seal)
assets/                README banner, finding cards, chart and demo recording (generated by code)
docs/                  decisions (adr/) and the chain ledger
tests/                 99 tests: headline results, known limits, laws, determinism, integrity, README numbers
```

## Contributing, security, license

[CONTRIBUTING.md](CONTRIBUTING.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) · [SECURITY.md](SECURITY.md) (report
vulnerabilities privately) · code under [Apache-2.0](LICENSES/Apache-2.0.txt), documentation and derived outputs under
[CC BY 4.0](LICENSES/CC-BY-4.0.txt); see [`NOTICE`](NOTICE) for the provider terms that apply to the captured price
records.

## Author

**Carlos Ulisses Flores**, Codex Hash Research Laboratory
[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com) ·
[Page of this repository](https://ulissesflores.com/en/repositorios/block-storage-tco)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

## Citation

```bibtex
@software{flores_block_storage_tco,
  author    = {Flores, Carlos Ulisses},
  title     = {Block storage decides the bill: audited public-cloud price capture
               and a deterministic 36-month TCO model},
  year      = {2026},
  version   = {1.7.1},
  doi       = {10.5281/zenodo.21955051},
  publisher = {Zenodo},
  url       = {https://doi.org/10.5281/zenodo.21955051}
}
```

The DOI above is the **concept DOI**: it always resolves to the latest version. To pin the exact contents you read,
cite the version DOI of that release instead; it is listed on the Zenodo record. Machine-readable metadata:
[`CITATION.cff`](CITATION.cff) and [`codemeta.json`](codemeta.json).

> **Why the tag and `main` differ.** Zenodo mints a version DOI *from* the GitHub release, so the tagged tree cannot
> contain its own version DOI. Each release is followed by a backfill commit that records the freshly minted
> identifier in `CITATION.cff`; that changes the metadata digest and nothing else in the results or the evidence.

## References

- IBM Cloud Global Catalog API: <https://globalcatalog.cloud.ibm.com/api/v1>
- AWS Price List Bulk API: <https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/index.json>
- Kingman, J. F. C. (1961). The single server queue in heavy traffic. *Mathematical Proceedings of the Cambridge
  Philosophical Society*, 57(4), 902–904. <https://doi.org/10.1017/S0305004100036094>
- Kingman, J. F. C. (1962). On queues in heavy traffic. *Journal of the Royal Statistical Society: Series B*, 24(2),
  383–392. <https://doi.org/10.1111/j.2517-6161.1962.tb00465.x>
- Laurie, B., Langley, A., & Kasper, E. (2013). *Certificate Transparency* (RFC 6962).
  <https://doi.org/10.17487/RFC6962>
- Haber, S., & Stornetta, W. S. (1991). How to time-stamp a digital document. *Journal of Cryptology*, 3(2), 99–111.
  <https://doi.org/10.1007/BF00196791>
