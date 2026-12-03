#!/usr/bin/env python3
"""Generate deterministic Mihomo classical rules from reviewed public records."""
import argparse
import csv
import re
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
HOST = re.compile(r'(?=.{1,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z][a-z0-9-]{1,62}$')

def load():
    with (ROOT / 'data/domains.csv').open(encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))
    keys = set()
    for r in rows:
        key = (r['region'], r['domain'])
        assert key not in keys, f'Duplicate: {key}'
        keys.add(key)
        assert HOST.fullmatch(r['domain']), f'Invalid host: {key}'
        assert r['match'] in ('DOMAIN', 'DOMAIN-SUFFIX')
        assert r['region'] in ('HK', 'SG', 'UK', 'SHARED')
        assert r['status'] in ('included', 'candidate', 'ambiguous')
        assert r['source'].startswith('https://') and r['reviewed'] and r['bank']
        assert r['region'] != 'SHARED' or r['status'] != 'included'
    active = [r for r in rows if r['status'] == 'included']
    def overlaps(a, b):
        x,y = a['domain'],b['domain']
        return x==y or (a['match']=='DOMAIN-SUFFIX' and y.endswith('.'+x)) or (b['match']=='DOMAIN-SUFFIX' and x.endswith('.'+y))
    for a in active:
        for b in active:
            if a is not b and overlaps(a,b):
                raise ValueError(f'Overlapping active rules: {a["region"]}:{a["domain"]} / {b["region"]}:{b["domain"]}')
    return rows

def outputs(rows):
    for region in ('HK', 'SG', 'UK'):
        name = region.lower()
        entries = sorted(f'{r["match"]},{r["domain"]}' for r in rows if r['region']==region and r['status']=='included')
        yield ROOT / f'rules/{name}/main.yaml', '# Generated from data/domains.csv. Do not edit by hand.\n# Mihomo rule-provider: behavior: classical, format: yaml\npayload:\n'+''.join(f'  - {e}\n' for e in entries)
        yield ROOT / f'rules/{name}/main.list', '# Generated from data/domains.csv.\n'+''.join(e+'\n' for e in entries)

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
