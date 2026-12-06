#!/usr/bin/env python3
"""Generate deterministic Mihomo classical rules from reviewed public records."""
import argparse
import csv
import re
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
HOST = re.compile(r'(?=.{1,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z][a-z0-9-]{1,62}$')

SCOPED_WILDCARD = re.compile(r'\*([a-z0-9]+)\*\.(.+)')

def load():
    with (ROOT / 'data/domains.csv').open(encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))
    keys = set()
    for r in rows:
        key = (r['region'], r['domain'])
        assert key not in keys, f'Duplicate: {key}'
        keys.add(key)
        assert r['match'] in ('DOMAIN', 'DOMAIN-SUFFIX', 'DOMAIN-WILDCARD')
        if r['match'] == 'DOMAIN-WILDCARD':
            pattern = SCOPED_WILDCARD.fullmatch(r['domain'])
            assert pattern and HOST.fullmatch(pattern[2]), f'Invalid scoped wildcard: {key}'
        else:
            assert HOST.fullmatch(r['domain']), f'Invalid host: {key}'
        assert r['region'] in ('HK', 'SG', 'UK', 'CH', 'SHARED')
        assert r['category'] in ('main', 'other')
        assert r['category'] != 'other' or r['region'] in ('HK', 'SG')
        assert r['status'] in ('included', 'candidate', 'ambiguous')
        assert r['source'].startswith('https://') and r['reviewed'] and r['bank']
        assert r['region'] != 'SHARED' or r['status'] != 'included'
    active = [r for r in rows if r['status'] == 'included']
    def overlaps(a, b):
        if b['match'] == 'DOMAIN-WILDCARD':
            a, b = b, a
        x,y = a['domain'],b['domain']
        if a['match'] == 'DOMAIN-WILDCARD':
            keyword, parent = SCOPED_WILDCARD.fullmatch(x).groups()
            if b['match'] == 'DOMAIN':
                return y.endswith('.' + parent) and keyword in y.removesuffix('.' + parent)
            if b['match'] == 'DOMAIN-WILDCARD':
                y = SCOPED_WILDCARD.fullmatch(y)[2]
            return parent == y or parent.endswith('.' + y) or y.endswith('.' + parent)
        return x==y or (a['match']=='DOMAIN-SUFFIX' and y.endswith('.'+x)) or (b['match']=='DOMAIN-SUFFIX' and x.endswith('.'+y))
    def allowed(a,b):
        # An observed exact host can coexist with its own institution's
        # tenant wildcard in the same regional provider.
        if a['match'] == 'DOMAIN-WILDCARD' and b['match'] == 'DOMAIN':
            return all(a[key] == b[key] for key in ('region', 'bank', 'category'))
        # A bank's exact wallet host may appear in its own region's other
        # rules while the parent banking suffix is in main.
        return (a['region']==b['region'] and a['domain']!=b['domain']
                and a['category']=='main' and a['match']=='DOMAIN-SUFFIX'
                and b['category']=='other' and b['match']=='DOMAIN'
                and b['domain'].endswith('.'+a['domain']))
    for i,a in enumerate(active):
        for b in active[i+1:]:
            if overlaps(a,b) and not (allowed(a,b) or allowed(b,a)):
                raise ValueError(f'Overlapping active rules: {a["region"]}:{a["domain"]} / {b["region"]}:{b["domain"]}')
    return rows

def outputs(rows):
    active = [r for r in rows if r['status']=='included']
    specs = [(f'rules/{region.lower()}/main', [r for r in active if r['region']==region and r['category']=='main']) for region in ('HK','SG','UK','CH')]
    specs += [(f'rules/{region.lower()}/other', [r for r in active if r['region']==region and r['category']=='other']) for region in ('HK','SG')]
    specs.append(('rules/all/merged', active))
    for stem, selected in specs:
        entries = sorted(set(f'{r["match"]},{r["domain"]}' for r in selected))
        yield ROOT / f'{stem}.yaml', '# Generated from data/domains.csv. Do not edit by hand.\n# Mihomo rule-provider: behavior: classical, format: yaml\npayload:\n'+''.join(f'  - {e}\n' for e in entries)
        yield ROOT / f'{stem}.list', '# Generated from data/domains.csv.\n'+''.join(e+'\n' for e in entries)

    yield ROOT / 'rules/all/main.yaml', bundle()
    # Legacy text endpoint: remains the merged single-policy provider.
    merged = sorted(set(f'{r["match"]},{r["domain"]}' for r in active))
    yield ROOT / 'rules/all/main.list', '# Generated from data/domains.csv.\n'+''.join(e+'\n' for e in merged)

def bundle():
    specs = [
        ('HKOther', 'hk/other', 'Hong Kong Banking'),
        ('HKBank', 'hk/main', 'Hong Kong Banking'),
        ('SGOther', 'sg/other', 'Singapore Banking'),
        ('SGBank', 'sg/main', 'Singapore Banking'),
        ('UKBank', 'uk/main', 'UK Banking'),
        ('CHBank', 'ch/main', 'Swiss Banking'),
    ]
    base = 'https://raw.githubusercontent.com/censujiang/bank-domain-rules/master/'
    lines = [
        '# Generated regional configuration fragment. Do not edit by hand.',
        '# Merge into an existing Mihomo config; define or map the policy groups first.',
        'rule-providers:',
    ]
    for key, stem, _ in specs:
        lines.extend([
            f'  {key}:',
            '    type: http',
            '    behavior: classical',
            '    format: yaml',
            f'    url: {base}rules/{stem}.yaml',
            f'    path: ./ruleset/bank-domain-rules/{key}.yaml',
            '    interval: 86400',
        ])
    lines.append('rules:')
    lines.extend(f'  - RULE-SET,{key},{policy}' for key, _, policy in specs)
    return '\n'.join(lines)+'\n'

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--check',action='store_true');args=parser.parse_args()
    rows=load()
    for path,content in outputs(rows):
        if args.check:
            assert path.is_file() and path.read_text(encoding='utf-8')==content, f'Stale generated file: {path}'
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding='utf-8')
    print(dict(sorted(Counter((r['region'],r['status']) for r in rows).items())))

if __name__=='__main__':main()
