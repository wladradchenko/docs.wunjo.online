#!/usr/bin/env python3
"""Convert the upstream Kdenlive 404handler.php redirect rules to _ext/redirects.json.

Upstream serves the in-app short links (effect_link/<id>, transition_link/<id>)
through a PHP 404 handler. GitHub Pages cannot run PHP, so the rules are kept
as data and turned into static redirect pages by _ext/wunjo_redirects.py.

Usage: python tools/import_php_redirects.py path/to/404handler.php
"""
import json
import re
import sys
from pathlib import Path

RULE = re.compile(r'^\s*"\^((?:effect|transition)_link)\\/([^"]+)"\s*=>\s*"([^"]+)"', re.M)

src = Path(sys.argv[1]).read_text(encoding="utf-8")
rules = {}
for kind, asset_id, target in RULE.findall(src):
    key = f"{kind}/{asset_id}"
    # PHP arrays keep a duplicate key in its first position with its last value
    rules[key] = re.sub(r"/{2,}", "/", target)

out = Path(__file__).resolve().parent.parent / "_ext" / "redirects.json"
out.write_text(json.dumps(rules, indent=1, sort_keys=False) + "\n", encoding="utf-8")
print(f"{len(rules)} rules -> {out}")
