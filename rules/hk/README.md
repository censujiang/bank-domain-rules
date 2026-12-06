# Hong Kong Banking Domains

Domain-only banking rules for Hong Kong.

## Downloads

- [main.yaml](main.yaml) — Mihomo / Clash classical YAML provider
- [main.list](main.list) — plain-text classical rules
- [other.yaml](other.yaml) — supplemental financial and payment rules
- [other.list](other.list) — supplemental text rules
- [All-in-One](../all/README.md) — all regional rules

Raw YAML URL:

```text
https://raw.githubusercontent.com/censujiang/bank-domain-rules/master/rules/hk/main.yaml
```

## Current coverage

Research snapshot: 2026-12-06.

| Status | Records |
| --- | ---: |
| Main banking rules | 108 |
| Supplemental other rules | 13 |
| Pending candidates | 62 |
| Region-ambiguous records | 56 |

Shared cross-region records are separately tracked in the [source database](../../data/domains.csv) and excluded from active exports. Counts represent domain rules, not institutions.

## Hong Kong coverage notes

All eight digital-bank brands have a primary regional namespace in the export. The 2026-12-03 expansion uses the HKMA complaint-contact directory updated 2026-12-01, the public register, official bank sites and additional community rule sets. Regional email-only evidence and global websites remain outside the export unless independently supported. Historical ownership is not present ownership: OCBC's old domain ocbcwhhk.com is excluded pending confirmation of transfer completion and legitimate use following WIPO case D2026-1448.

A supplemental public registrant-index review adds three banking namespaces and records additional defensive or region-ambiguous names. The UK BEA hostname is now classified separately. The broad hkbea-cyberbanking.com suffix has been withdrawn; specific regional endpoints replace it. Selected exact ZA asset hosts are included based on official bank references, not a claim of exclusive bank ownership. See [research audit](audit.md) for sources, changes and limitations. This is not an exhaustive registry WHOIS reverse search or complete bank-app endpoint inventory.

## Sources and maintenance

- [Official regulatory directory](https://vpr.hkma.gov.hk/eng/regulatory-resources/registers/register-of-ais-and-lros/)
- [Source records and evidence](../../data/domains.csv)
- [Project scope, verification policy and usage](../../README.md)

Modify the CSV and run `python3 scripts/build.py` from the repository root; do not edit generated rule files directly. This project does not guarantee complete domain coverage, ownership, or availability. Use trusted connections and independently verify banking destinations.

## Supplementary financial services

`other` contains 13 included rules. Main and other may be subscribed separately or assigned the same regional policy. Shared global service domains are not forced into a region. See [payment coverage audit](../../data/finance-coverage.md). Public documentation confirms service websites, not all mobile API hosts.

## Retail banking application coverage

HSBC HK and Reward+ use the HSBC HK namespace; BoC Pay+ uses the already included BOCHK domain, while PayMe has an exact supplemental rule. CNCBI inMotion now has exact HK-preferred website and i-banking host entries. The 2026-12-06 update adds four exact first-party hosts observed during a Hong Kong inMotion session. The wider CNCBI suffix remains unresolved because branches share the site. The same review adds exact endpoints for BOCHK, HSBC, ZA Bank and Ant Bank, plus seven exact PAObank endpoints and a tenant wildcard limited to marked subdomains of `itigertech.com`. The Ant Bank coverage includes three exact Hong Kong mPaaS endpoints; the platform can serve multiple tenants. The PAObank wildcard requires a compatible Mihomo client. The inMotion update used destination metadata and did not validate login or transactions.

## Retail bank focused review

See [retail bank audit](retail-audit.md) for the eight-bank review, source links, added rules and remaining gaps. Exact HSBC and ZA app hosts have provisional evidence-based inclusion; no authenticated app testing has been performed.
