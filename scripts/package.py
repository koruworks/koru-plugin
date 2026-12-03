"""Build the ZIP that the OpenAI plugin portal takes: the plugin files at the ZIP root.

Only the plugin goes in: plugin.json, mcp.json, skills/ and assets/. The
marketplace files for Codex and Claude Code, the scripts and the README stay
out, so the portal sees one manifest.

Usage: python scripts/package.py   ->  dist/koru-<version>.zip
"""
import json
import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
FILES = ["plugin.json", "mcp.json"]
DIRS = ["skills", "assets"]

version = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))["version"]
out = ROOT / "dist" / f"koru-{version}.zip"
out.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for name in FILES:
        z.write(ROOT / name, name)
    for d in DIRS:
        for path in sorted((ROOT / d).rglob("*")):
            if path.is_file():
                z.write(path, path.relative_to(ROOT).as_posix())
print(out)
