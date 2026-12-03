#!/usr/bin/env python3
"""Merge the regional bundle into an existing Mihomo configuration without replacing it."""
import argparse
from pathlib import Path
import yaml

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('base', type=Path, help='existing Mihomo YAML')
    p.add_argument('bundle', type=Path, help='rules/all/main.yaml')
    p.add_argument('output', type=Path, help='new config file (must not exist)')
    p.add_argument('--hk', default='Hong Kong Banking')
    p.add_argument('--sg', default='Singapore Banking')
    p.add_argument('--uk', default='UK Banking')
    p.add_argument('--ch', default='Swiss Banking')
    a = p.parse_args()
    base = yaml.safe_load(a.base.read_text(encoding='utf-8'))
    bundle = yaml.safe_load(a.bundle.read_text(encoding='utf-8'))
    if not isinstance(base, dict) or not isinstance(bundle, dict):
        p.error('Both inputs must be YAML mappings')
    names = {x['name'] for x in base.get('proxy-groups', []) + base.get('proxies', []) if isinstance(x, dict) and 'name' in x}
    target = {'Hong Kong Banking': a.hk, 'Singapore Banking': a.sg,
              'UK Banking': a.uk, 'Swiss Banking': a.ch}
    providers = base.get('rule-providers', {})
    original_rules = base.get('rules', [])
    if not isinstance(providers, dict) or not isinstance(original_rules, list):
        p.error('Base rule-providers must be a mapping and rules must be a list')
    additions = []
    for rule in bundle['rules']:
        kind, key, policy = rule.split(',', 2)
        if kind != 'RULE-SET' or key not in bundle['rule-providers'] or policy not in target:
            p.error('Unexpected bundle rule: '+rule)
        mapped = target[policy]
        if mapped not in names or ',' in mapped or '\n' in mapped:
            p.error('Missing or invalid existing policy group/proxy: '+mapped)
        additions.append(f'RULE-SET,{key},{mapped}')
    if any(key in providers and providers[key] != value for key, value in bundle['rule-providers'].items()):
        p.error('Conflicting provider name in base configuration; resolve manually')
    keys = set(bundle['rule-providers'])
    kept = [r for r in original_rules if not (
        isinstance(r, str) and r.startswith('RULE-SET,') and r.split(',')[1] in keys)]
    base['rule-providers'] = {**providers, **bundle['rule-providers']}
    base['rules'] = additions + kept
    # Exclusive create: never overwrite the input or an existing output.
    with a.output.open('x', encoding='utf-8') as f:
        yaml.safe_dump(base, f, sort_keys=False, allow_unicode=True)
    print('Wrote merged config:', a.output)

if __name__ == '__main__':
    main()
