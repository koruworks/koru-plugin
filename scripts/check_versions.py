"""Check that every manifest names the same version, and print it.

Each client reads its own manifest, so a release raises the version in five
places. One left behind ships a plugin that disagrees with itself.

Usage: python scripts/check_versions.py   ->  prints the version, or exits 1
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


found = {
    "plugin.json": read("plugin.json")["version"],
    "claude/.claude-plugin/plugin.json": read("claude/.claude-plugin/plugin.json")["version"],
    ".claude-plugin/marketplace.json": read(".claude-plugin/marketplace.json")["plugins"][0]["version"],
    ".grok-plugin/plugin.json": read(".grok-plugin/plugin.json")["version"],
    ".antigravity-plugin/plugin.json": read(".antigravity-plugin/plugin.json")["version"],
}
if len(set(found.values())) != 1:
    for path, version in found.items():
        print(f"{version}  {path}", file=sys.stderr)
    sys.exit("the manifests disagree on the version")
print(found["plugin.json"])
