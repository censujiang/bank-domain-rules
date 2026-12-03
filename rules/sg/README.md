# Singapore Banking Domains

Domain-only banking rules for Singapore.

## Downloads

- [main.yaml](main.yaml) — Mihomo / Clash classical YAML provider
- [main.list](main.list) — plain-text classical rules
- [other.yaml](other.yaml) — supplemental financial and payment rules
- [other.list](other.list) — supplemental text rules
- [All-in-One](../all/README.md) — all regional rules

Raw YAML URL:

```text
https://raw.githubusercontent.com/censujiang/bank-domain-rules/master/rules/sg/main.yaml
```

## Current coverage

Research snapshot: 2026-12-03.

| Status | Records |
| --- | ---: |
| Main banking rules | 34 |
| Supplemental other rules | 8 |
| Pending candidates | 19 |
| Region-ambiguous records | 14 |

Shared cross-region records are separately tracked in the [source database](../../data/domains.csv) and excluded from active exports. Counts represent domain rules, not institutions.

## Singapore coverage notes

The export now includes the BEA Singapore website and the Indosuez Singapore website and online banking endpoint. It includes regional domains for retail and digital banks and selected bank-registered Singapore domains identified by third-party WHOIS indexes. These indexes are not direct registry WHOIS checks. The complete MAS register and mobile app/API coverage remain to be audited.

## Sources and maintenance

- [Official regulatory directory](https://eservices.mas.gov.sg/fid/institution/print?sector=Banking)
- [Source records and evidence](../../data/domains.csv)
- [Project scope, verification policy and usage](../../README.md)

Modify the CSV and run `python3 scripts/build.py` from the repository root; do not edit generated rule files directly. This project does not guarantee complete domain coverage, ownership, or availability. Use trusted connections and independently verify banking destinations.

## Supplementary financial services

`other` contains 8 included rules. Main and other may be subscribed separately or assigned the same regional policy. Shared global service domains are not forced into a region. See [payment coverage audit](../../data/finance-coverage.md). Public documentation confirms service websites, not all mobile API hosts.

OCBC Singapore's primary and personal internet-banking namespaces remain included. Shared OCBC group and business banking hosts are not automatically classified as Singapore-only.
