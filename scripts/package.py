"""Build the ZIP that the OpenAI plugin portal takes: plugins/koru at the ZIP root.

Usage: python scripts/package.py   ->  dist/koru-<version>.zip
"""
import json
import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "koru"

version = json.loads((PLUGIN / "plugin.json").read_text(encoding="utf-8"))["version"]
out = ROOT / "dist" / f"koru-{version}.zip"
out.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for path in sorted(PLUGIN.rglob("*")):
        if path.is_file():
            z.write(path, path.relative_to(PLUGIN).as_posix())
print(out)
