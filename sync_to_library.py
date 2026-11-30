#!/usr/bin/env python3
"""Sync the rewritten analysis reports to the existing library doc nodes in place."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SK = Path("C:/Users/song/AppData/Local/Programs/WorkBuddy/resources/app.asar.unpacked/resources/plugins/workbuddy-builtin/skills/library")
CREATE_DOC = SK / "doc" / "create_doc.py"
MAP = json.loads((ROOT / "data" / "library_node_map.json").read_text(encoding="utf-8"))


def main():
    only = set(sys.argv[1:])  # optional: specific md filenames
    failures = []
    for fname, node_id in MAP["nodes"].items():
        if only and fname not in only:
            continue
        src = ROOT / "analysis" / fname
        if not src.exists():
            print(f"SKIP (missing) {fname}")
            continue
        cmd = [
            sys.executable, str(CREATE_DOC),
            "--space-id", MAP["space_id"],
            "--node-block-id", node_id,
            "--confirm-overwrite",
            "--content-file", str(src),
        ]
        print(f"SYNC {fname} -> {node_id} ({src.stat().st_size} bytes)")
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
        out = (r.stdout or "").strip()
        err = (r.stderr or "").strip()
        print("   ", out[:300] if out else err[:300])
        if r.returncode != 0 or out.startswith('{"error"'):
            failures.append(fname)
    print("\nDONE. failures:", failures if failures else "none")


if __name__ == "__main__":
    main()
