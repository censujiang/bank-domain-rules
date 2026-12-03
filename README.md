# Bank Domain Rules

Region-aware, domain-only banking rule sets for Hong Kong (HK), Singapore (SG) and an initial United Kingdom (UK) extension, maintained for Mihomo / Clash-compatible clients.

**Status: initial research snapshot (2026-12-03).** The included lists contain 70 HK, 34 SG and 2 UK domain rules. These are not exhaustive directories of licensed banks or mobile banking endpoints. Registration and actual application traffic have not been independently verified for every entry.

## Scope

- Licensed banks and banking-specific domains in Hong Kong, Singapore and the initial UK extension, including digital banks, retail and business banking.
- Prefer narrow, region-specific hostnames over global group domains. Include bank-branded regional namespaces and selected bank-registered regional domains with recorded evidence.
- Exclude brokers, standalone wallets, exchanges, regulators, unrelated insurance, generic CDN/cloud/analytics/identity providers, IP ranges and process/user-agent rules.
- Do not infer a region from server IP geolocation or a brand's headquarters alone.
- The rules classify destinations; they neither establish the user's location nor confer eligibility for banking services. Follow the bank's terms and use trusted networks.

## Files

| File | Format |
| --- | --- |
| `rules/hk/main.yaml` | Mihomo classical YAML provider |
| `rules/sg/main.yaml` | Mihomo classical YAML provider |
| `rules/hk/main.list` | Plain text classical rules |
| `rules/sg/main.list` | Plain text classical rules |
| `rules/hk/README.md` | Hong Kong scope and coverage notes |
| `rules/sg/README.md` | Singapore scope and coverage notes |
| `rules/uk/main.yaml` | UK Mihomo classical YAML provider |
| `rules/uk/main.list` | UK plain text classical rules |
| `rules/uk/README.md` | Initial UK coverage notes |
| `data/domains.csv` | Auditable source records, including unresolved candidates and shared domains |
| `scripts/build.py` | Deterministic generator and overlap checks |
| `.github/workflows/validate.yml` | CI for generated rules and source consistency |

## Mihomo example

Define `Hong Kong Banking`, `Singapore Banking` and `UK Banking` policy groups in your configuration first.

```yaml
rule-providers:
  HongKongBank:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/censujiang/bank-domain-rules/master/rules/hk/main.yaml
    path: ./ruleset/HongKongBank.yaml
    interval: 86400
  SingaporeBank:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/censujiang/bank-domain-rules/master/rules/sg/main.yaml
    path: ./ruleset/SingaporeBank.yaml
    interval: 86400
  UKBank:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/censujiang/bank-domain-rules/master/rules/uk/main.yaml
    path: ./ruleset/UKBank.yaml
    interval: 86400
rules:
  - RULE-SET,UKBank,UK Banking
  - RULE-SET,HongKongBank,Hong Kong Banking
  - RULE-SET,SingaporeBank,Singapore Banking
  # Add your other service and catch-all rules below.
```

Use rule mode. Place the banking rules ahead of broader country and global rules, while retaining necessary private-network exceptions. Keep routing policy outside this dataset. Prefer a stable, trusted connection in the appropriate region; avoid changing egress mid-session. An optional fallback policy is a local configuration decision, not part of the published domain lists. Never replay banking transactions automatically.

## Evidence and verification

The CSV is the source of truth. Each record has a region, bank, rule type, hostname, status, evidence type, source, review date and notes.

- `included`: a regional banking namespace with official-site, regulator, official-link or public registrant-index evidence. This is an initial inclusion decision, not a guarantee of verified ownership or current app usage.
- `candidate`: community discovery, historical alias, or registration evidence with unresolved ownership, current use or regional scope. Not exported.
- `ambiguous`: a shared/global hostname or other unresolved regional conflict. Not exported.

Evidence types distinguish official sources, official links, third-party WHOIS indexes, community discoveries and shared services. A WHOIS index is not a direct registry lookup. Domain registration alone is not proof of current service usage. A valid TLS certificate or DNS resolution alone is not proof of bank ownership. Some official sites use the same hostname for multiple regions (e.g. `sc.com/hk` and `sc.com/sg`); Mihomo domain rules cannot distinguish URL paths. Shared hosts such as `ideal.dbs.com` and `velocity.ocbc.com` remain unresolved rather than being assigned arbitrarily.

### Primary sources

- [HKMA bank complaint-contact directory (2026-12-01)](https://www.hkma.gov.hk/media/eng/doc/other-information/Banks_contact_persons.pdf)
- [HK research audit](rules/hk/audit.md)

- [HKMA register of authorized institutions](https://vpr.hkma.gov.hk/eng/regulatory-resources/registers/register-of-ais-and-lros/)
- [HKMA Payment Connect bank-provided website links](https://www.hkma.gov.hk/eng/smart-consumers/payment-connect/)
- [HKMA account-opening contact API documentation](https://apidocs.hkma.gov.hk/documentation/bank-svf-info/acctopen-banks-contact/)
- [MAS Financial Institutions Directory](https://eservices.mas.gov.sg/fid/institution/print?sector=Banking)
- [Association of Banks in Singapore](https://www.abs.org.sg/about-us/memberbanks)
- [HKIRC WHOIS](https://www.hkirc.hk/en/whois/), [SGNIC](https://www.sgnic.sg/), [ICANN Registration Data Lookup](https://lookup.icann.org/)

### Community discovery references

The following projects helped identify candidate domain names. This project independently curates factual hostname records rather than copying entire upstream rulesets or adopting their routing policies. Their respective licenses apply to their original material.

- [EpochTX/EpochTX: HKBank](https://github.com/EpochTX/EpochTX/blob/77bcc515f15d2da0ddbcb833c0ed9bb78e585382/rules/HKBank/HKBank.yaml)
- [uselessbug/OpenClash_Rule_Provider: BankHK](https://github.com/uselessbug/OpenClash_Rule_Provider/blob/9bdf4005e98271445c6aedc16629a6fa2999eea0/BankHK.yaml)
- [foru17/homelab: HongKong](https://github.com/foru17/homelab/blob/963d5536d03c0766e95127dae30a58bda0f7136a/clash/HongKong.list)
- [MaroonYS/surge-rules](https://github.com/MaroonYS/surge-rules/blob/52f683b98080595a237c40d450352200901977f9/surge-expanded.conf)

## Contributing

1. Confirm the institution and its local licensing status against HKMA or MAS.
2. Find official bank links and regional endpoints. Check public WHOIS/RDAP, registry status and registrant organization when available. Cross-check registration against official references; do not treat shared administrative or technical contact as ownership.
3. Use publicly documented service names or sanitized destination-only observations from your own authorized traffic. Do not collect or submit credentials, cookies, account information, private/internal endpoints, or transaction payloads.
4. Choose `DOMAIN` for an exact host or `DOMAIN-SUFFIX` only for a regional namespace with sufficient evidence. Avoid generic third-party services and cross-region collisions.
5. Update `data/domains.csv` with sources, review date, evidence type and notes. Do not promote an unresolved candidate merely because it resolves.
6. Generate and validate:

```sh
python3 scripts/build.py
python3 scripts/build.py --check
```

The CI checks syntax, duplicate and overlapping active domains, and generated file consistency. It does not establish ownership, test actual bank apps, or validate a full Mihomo deployment. Review additions before merging. The current snapshot does not claim full coverage of the regulatory registers; adding verified branch-specific and mobile banking domains remains ongoing work.

## Disclaimer

Unofficial community-maintained routing data. Not affiliated with any bank or regulator. This is not a phishing allowlist or a guarantee of authenticity, service availability, or account safety. Always verify banking websites through official channels. Use at your own risk.
