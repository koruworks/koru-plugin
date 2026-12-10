"""Refresh claude/, the folder the Claude plugin directory reads, from the root.

The Claude directory scans every file in the folder it is given and refuses a
folder that holds scripts or manifests naming image files, which the root
does for other clients. So Claude gets its own folder, and everything in it
except its manifest and README is a copy made here.

Usage: python scripts/sync_claude.py           copy the files
       python scripts/sync_claude.py --check   exit 1 if claude/ is out of date
"""
import filecmp
import pathlib
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DEST = ROOT / "claude"
FILES = {
    ".mcp.json": ".mcp.json",
    "LICENSE": "LICENSE",
    "assets/logo.png": ".claude-plugin/icon.png",
}
DIRS = {"skills": "skills"}


def pairs():
    for src, dst in FILES.items():
        yield ROOT / src, DEST / dst
    for src, dst in DIRS.items():
        for path in sorted((ROOT / src).rglob("*")):
            if path.is_file():
                yield path, DEST / dst / path.relative_to(ROOT / src)


def stale():
    wanted = dict(pairs())
    out = [d for s, d in wanted.items() if not d.is_file() or not filecmp.cmp(s, d, shallow=False)]
    for dst in DIRS.values():
        targets = set(wanted.values())
        out += [p for p in sorted((DEST / dst).rglob("*")) if p.is_file() and p not in targets]
    return wanted, out


wanted, out = stale()
if "--check" in sys.argv[1:]:
    for path in out:
        print(f"out of date: {path.relative_to(ROOT).as_posix()}")
    sys.exit(1 if out else 0)
for dst in DIRS.values():
    shutil.rmtree(DEST / dst, ignore_errors=True)
for src, dst in wanted.items():
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)
print(f"claude/ refreshed: {len(wanted)} files")
