# Hong Kong Banking Domains

Domain-only banking rules for Hong Kong.

## Downloads

- [main.yaml](main.yaml) — Mihomo / Clash classical YAML provider
- [main.list](main.list) — plain-text classical rules

Raw YAML URL:

```text
https://raw.githubusercontent.com/censujiang/bank-domain-rules/master/rules/hk/main.yaml
```

## Current coverage

Research snapshot: 2026-12-03.

| Status | Records |
| --- | ---: |
| Included rules | 41 |
| Pending candidates | 33 |
| Region-ambiguous records | 5 |

Shared cross-region records are separately tracked in the [source database](../../data/domains.csv) and excluded from both exports. Counts represent domain rules, not institutions.

## Hong Kong coverage notes

All eight digital-bank brands have a primary regional namespace in the current export. This is not equivalent to full mobile banking coverage. The latest review adds ABC Hong Kong, BOCHK credit-card infrastructure, Tai Yau Bank, UOB Hong Kong and the Airstar/PAOBank legacy namespaces. Some legacy domains may no longer be in active use.

The HKMA register includes many international and wholesale institutions. A Hong Kong branch does not prove that the bank has a distinct Hong Kong hostname. Shared sites such as Standard Chartered's global site and CNCBI's shared i-banking host require separate review; URL paths cannot be matched with domain rules. Bank of India and State Bank of India regional hostnames are pending verification. Other missing regional endpoints remain research targets. No exhaustive per-bank WHOIS/RDAP or mobile-app traffic audit has been completed.

Additional reference: [HKIRC banking domain article](https://www.hkirc.hk/sc/news-insights/hkblog/hk_bank/).

## Sources and maintenance

- [Official regulatory directory](https://vpr.hkma.gov.hk/eng/regulatory-resources/registers/register-of-ais-and-lros/)
- [Source records and evidence](../../data/domains.csv)
- [Project scope, verification policy and usage](../../README.md)

Modify the CSV and run `python3 scripts/build.py` from the repository root; do not edit generated rule files directly. This project does not guarantee complete domain coverage, ownership, or availability. Use trusted connections and independently verify banking destinations.
