#!/usr/bin/env python3
"""Every skill folder must be listed by exactly one plugin, or installing the plugin silently leaves it out."""
import collections
import json
import pathlib
import sys

root = pathlib.Path(__file__).parent
market = json.loads((root / ".claude-plugin/marketplace.json").read_text())
listed = collections.Counter(s.removeprefix("./") for p in market["plugins"] for s in p["skills"])
found = {f.parent.name for f in root.glob("*/SKILL.md")}

bad = [f"{name}: listed {listed[name]} times, want 1" for name in sorted(found) if listed[name] != 1]
bad += [f"{name}: listed but has no SKILL.md" for name in sorted(set(listed) - found)]
print("\n".join(bad) or f"ok: {len(found)} skills")
sys.exit(1 if bad else 0)
