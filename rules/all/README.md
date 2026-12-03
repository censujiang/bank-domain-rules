# All-in-One Regional Bundle

[main.yaml](main.yaml) is the primary All-in-One configuration fragment. It declares **six independent rule providers** and their corresponding regional routing rules. It is not a single flattened rule provider and not a standalone proxy subscription.

Raw URL: `https://raw.githubusercontent.com/censujiang/bank-domain-rules/master/rules/all/main.yaml`

| Provider | Region | Category |
| --- | --- | --- |
| HKOther | Hong Kong Banking | other |
| HKBank | Hong Kong Banking | main |
| SGOther | Singapore Banking | other |
| SGBank | Singapore Banking | main |
| UKBank | UK Banking | main |
| CHBank | Swiss Banking | main |

## Import into an existing Mihomo configuration

Merge the `rule-providers` mapping into your current provider mapping and prepend the six `rules` entries before broad rules and MATCH, preserving any necessary private-network exceptions. The four policy names in the bundle are defaults; they must exist in your existing configuration or be mapped to your own groups. Do not replace your full configuration with the fragment. Import/merge support varies by client.

Alternatively, download the bundle and use the provided merge helper (Python 3 with PyYAML):

```sh
python3 -m pip install PyYAML
python3 scripts/merge.py config.yaml rules/all/main.yaml config.with-banks.yaml --hk 'Hong Kong Banking' --sg 'Singapore Banking' --uk 'UK Banking' --ch 'Swiss Banking'
mihomo -t -f config.with-banks.yaml
```

Use the existing group names for your own config. The helper creates a new output file, refuses conflicting provider definitions or missing group names, and preserves other configuration values. It places banking rules first; adjust ordering if your existing private-network exceptions require priority. YAML comments and anchors may be normalized. Back up your config and test before activating it.

## Optional flat provider

- [merged.yaml](merged.yaml): all active domain rules in one classical provider, for a single policy only.
- [merged.list](merged.list): equivalent classical text.
- [main.list](main.list): legacy alias for the flattened text, not the regional bundle.

**Migration:** `main.yaml` formerly contained a `payload` list. It now contains a regional configuration fragment. Users needing the former single-policy YAML should use `merged.yaml`. All regional files remain unchanged. The build script generates the bundle and both flat formats; updates to the individual remote providers follow their normal refresh intervals.

See the [project README](../../README.md) and [Mihomo rule-provider documentation](https://wiki.metacubex.one/en/config/rule-providers/).
