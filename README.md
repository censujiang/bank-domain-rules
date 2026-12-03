# Bank Domain Rules

Region-aware banking and supplementary financial-domain rule sets for Hong Kong (HK), Singapore (SG), the United Kingdom (UK) and Switzerland (CH), maintained for Mihomo / Clash-compatible clients.

**Status: research snapshot (2026-12-03).** 131 unique included rule entries across four regions, including 21 supplemental payment and financial rules. Not an exhaustive directory or app traffic inventory.

## Scope

- Licensed banks in HK, SG, UK and CH belong in regional `main` files. Selected HK and SG payment services, wallets, clearing networks and financial institutions belong in regional `other` files.
- Prefer narrow, region-specific hostnames over global group domains. Include bank-branded regional namespaces and selected bank-registered regional domains with recorded evidence.
- Supplemental rules include verified regional financial service hosts. Exclude unrelated general apps, broad multi-region payment domains, generic third-party infrastructure, IP ranges and process/user-agent rules. UK and CH are initial banking-only extensions.
- Do not infer a region from server IP geolocation or a brand's headquarters alone.
- The rules classify destinations; they neither establish the user's location nor confer eligibility for banking services. Follow the bank's terms and use trusted networks.

## Downloads

| YAML | Text | Included rules |
| --- | --- | ---: |
| [hk/main.yaml](rules/hk/main.yaml) | [hk/main.list](rules/hk/main.list) | 72 |
| [hk/other.yaml](rules/hk/other.yaml) | [hk/other.list](rules/hk/other.list) | 13 |
| [sg/main.yaml](rules/sg/main.yaml) | [sg/main.list](rules/sg/main.list) | 34 |
| [sg/other.yaml](rules/sg/other.yaml) | [sg/other.list](rules/sg/other.list) | 8 |
| [uk/main.yaml](rules/uk/main.yaml) | [uk/main.list](rules/uk/main.list) | 3 |
| [ch/main.yaml](rules/ch/main.yaml) | [ch/main.list](rules/ch/main.list) | 1 |
| [All-in-One](rules/all/main.yaml) | [All-in-One text](rules/all/main.list) | 131 |

The [All-in-One provider](rules/all/README.md) is the automatically generated union of every included regional main and other rule. It matches destinations, not their region-specific policies. Use it when all financial traffic is assigned to one policy group:

```yaml
rule-providers:
  AllFinancial:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/censujiang/bank-domain-rules/master/rules/all/main.yaml
    path: ./ruleset/AllFinancial.yaml
    interval: 86400
rules:
  - RULE-SET,AllFinancial,Financial
```

For geographic routing, use individual providers instead. Define the policy groups first. The following example subscribes to all regional providers while preserving their distinct policies; do not also place the All-in-One rule ahead of these rules.

```yaml
rule-providers:
  HKBank:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/censujiang/bank-domain-rules/master/rules/hk/main.yaml
    path: ./ruleset/HKBank.yaml
    interval: 86400
  HKOther:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/censujiang/bank-domain-rules/master/rules/hk/other.yaml
    path: ./ruleset/HKOther.yaml
    interval: 86400
  SGBank:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/censujiang/bank-domain-rules/master/rules/sg/main.yaml
    path: ./ruleset/SGBank.yaml
    interval: 86400
  SGOther:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/censujiang/bank-domain-rules/master/rules/sg/other.yaml
    path: ./ruleset/SGOther.yaml
    interval: 86400
  UKBank:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/censujiang/bank-domain-rules/master/rules/uk/main.yaml
    path: ./ruleset/UKBank.yaml
    interval: 86400
  CHBank:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/censujiang/bank-domain-rules/master/rules/ch/main.yaml
    path: ./ruleset/CHBank.yaml
    interval: 86400
rules:
  - RULE-SET,HKOther,Hong Kong Banking
  - RULE-SET,HKBank,Hong Kong Banking
  - RULE-SET,SGOther,Singapore Banking
  - RULE-SET,SGBank,Singapore Banking
  - RULE-SET,UKBank,UK Banking
  - RULE-SET,CHBank,Swiss Banking
  # Add other service and catch-all rules below.
```

The source database is [data/domains.csv](data/domains.csv); [scripts/build.py](scripts/build.py) generates all outputs. CI verifies deterministic generation.

Use rule mode. Place the banking rules ahead of broader country and global rules, while retaining necessary private-network exceptions. Keep routing policy outside this dataset. Prefer a stable, trusted connection in the appropriate region; avoid changing egress mid-session. An optional fallback policy is a local configuration decision, not part of the published domain lists. Never replay banking transactions automatically.

## Evidence and verification

The CSV is the source of truth. Each record has a region, institution (historical column name: bank), rule type, hostname, status, evidence type, source, review date, notes and category (main or other). A same-region exact payment host may intentionally overlap its parent bank suffix; cross-region overlap is prohibited. Some verified shared retail hosts have an explicit HK-preference assignment, not a guarantee of exclusive scope.

- `included`: a regional banking namespace with official-site, regulator, official-link or public registrant-index evidence. This is an initial inclusion decision, not a guarantee of verified ownership or current app usage.
- `candidate`: community discovery, historical alias, or registration evidence with unresolved ownership, current use or regional scope. Not exported.
- `ambiguous`: a shared/global hostname or other unresolved regional conflict. Not exported.

Evidence types distinguish official sources, official links, third-party WHOIS indexes, community discoveries and shared services. A WHOIS index is not a direct registry lookup. Domain registration alone is not proof of current service usage. A valid TLS certificate or DNS resolution alone is not proof of bank ownership. Some official sites use the same hostname for multiple regions (e.g. `sc.com/hk` and `sc.com/sg`); Mihomo domain rules cannot distinguish URL paths. Shared hosts such as `ideal.dbs.com` and `velocity.ocbc.com` remain unresolved rather than being assigned arbitrarily.

### Primary sources

- [HKMA SVF licensees](https://www.hkma.gov.hk/eng/regulatory-resources/registers/register-of-svf-licensees/)
- [MAS payment institutions](https://eservices.mas.gov.sg/fid/institution?category=Major+Payment+Institution)
- [MAS personal e-wallet provider list](https://www.mas.gov.sg/regulation/combatting-scams)
- [FCA register](https://register.fca.org.uk/)
- [FINMA](https://www.finma.ch/en/)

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

1. Confirm the institution and its local licensing status against HKMA, MAS, FCA/PRA or FINMA as appropriate.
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
