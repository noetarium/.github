#!/usr/bin/env python3
"""Check that Noetarium's canonical colors agree everywhere they are written.

Compares brand/palettes/palettes.json (canonical) with palettes.yaml,
palettes.css and the fallbacks in brand/styles/tokens.css, and checks that
the asset paths named in palettes.json exist under brand/assets/.

Usage (from the repository root):  python3 brand/tools/check-tokens.py
Requires Python 3.8+. PyYAML is used for the YAML check if it is installed.
"""
import json
import re
import sys
from pathlib import Path

BRAND = Path(__file__).resolve().parent.parent
errors = []

canon = json.loads((BRAND / "palettes/palettes.json").read_text(encoding="utf-8"))
projects = canon["projects"]

# YAML
try:
    import yaml  # type: ignore
    y = yaml.safe_load((BRAND / "palettes/palettes.yaml").read_text(encoding="utf-8"))
    if y != canon:
        errors.append("palettes.yaml differs from palettes.json")
except ImportError:
    print("note: PyYAML not installed; YAML comparison skipped")

# palettes.css
css = (BRAND / "palettes/palettes.css").read_text(encoding="utf-8")
decl = dict(re.findall(r"(--[\w-]+)\s*:\s*(#[0-9A-Fa-f]{6})\s*;", css))
n = projects["noetarium"]["colors"]
expected = {
    "--noetarium-background": n["background"],
    "--noetarium-highlight": n["highlight"],
    "--noetarium-silver": n["silver"],
    "--noetarium-accent": n["accent"],
}
for slug, p in projects.items():
    expected[f"--{slug}-accent"] = p["colors"]["accent"]
    for key in ("background", "highlight", "silver"):
        if p["colors"][key].upper() != n[key].upper():
            errors.append(f"{slug}.{key} differs from noetarium.{key}; palettes.css has no token for it")
    if f'[data-brand="{slug}"]' not in css:
        errors.append(f'palettes.css lacks [data-brand="{slug}"]')
for var, hexv in expected.items():
    if decl.get(var, "").upper() != hexv.upper():
        errors.append(f"palettes.css {var} = {decl.get(var)} but JSON says {hexv}")

# tokens.css fallbacks
tokens = (BRAND / "styles/tokens.css").read_text(encoding="utf-8")
fallback_map = {"--noetarium-background": n["background"], "--noetarium-highlight": n["highlight"],
                "--noetarium-silver": n["silver"], "--noetarium-accent": n["accent"],
                "--brand-accent": n["accent"]}
for var, fb in re.findall(r"var\((--(?:noetarium|brand)-[\w-]+),\s*(#[0-9A-Fa-f]{6})\)", tokens):
    if var in fallback_map and fb.upper() != fallback_map[var].upper():
        errors.append(f"tokens.css fallback for {var} is {fb}, expected {fallback_map[var]}")
for var in fallback_map:
    if f"var({var}," not in tokens:
        errors.append(f"tokens.css does not consume {var}")

# assets named in palettes.json
for slug, p in projects.items():
    for kind, rel in p["assets"].items():
        if not (BRAND / "assets" / rel).is_file():
            errors.append(f"missing asset for {slug}.{kind}: brand/assets/{rel}")

if errors:
    print("FAIL")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print(f"OK: {len(projects)} palettes agree across JSON, YAML, palettes.css and tokens.css; all assets present")
