#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Verify the published files, paired experiments and archival measurements offline."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise SystemExit('Assertions required')
base = Path(__file__).resolve().parent
entries = {}
for row in (base / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
    digest, name = row.split("  ", 1)
    if name in entries or name in ('', '.', '..') or Path(name).name != name:
        raise SystemExit("Invalid or duplicate checksum entry")
    entries[name] = digest
    path = base / name
    if path.is_symlink() or sha256(path.read_bytes()).hexdigest() != digest:
        raise SystemExit("Checksum mismatch " + name)
required = {"ar.js", "archive.py", "archive_runner.js", "caution.js", "demo.js", "planner.js",
            "replay.js", "spectrum.js", "evaluation.js", "stress.js", "verify.py", "test_browser.py",
            "synthetic.json", "stress.json", "archive.json", "index.html", "workbench.js", "workbench.css",
            "AR.md", "ARCHIVE.md", "PLAN.md", "STRESS.md", "README.md"}
tests = ["test_" + module + ".js" for module in ("ar", "caution", "demo", "planner", "replay", "spectrum")]
if set(entries) != required.union(tests):
    raise SystemExit("Incomplete or unexpected checksum list")
# Pin shared browser assets, including the parser used by the reporting CLI.
for name in ["lab.css", "io.js"]:
    path = base.parent / name
    rows = (base.parent / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    if path.is_symlink() or sha256(path.read_bytes()).hexdigest() + "  " + name not in rows:
        raise SystemExit("Parent asset changed " + name)
print("SHA-256 OK", len(entries), "files and 2 shared assets", flush=True)
for script in tests + ["evaluation.js", "stress.js"]:
    subprocess.run(["node", script], cwd=base, check=True)
subprocess.run([sys.executable, "-IBS", "archive.py"], cwd=base, check=True)
print("PASS NS11–NS20 offline reproduction. Browser tests are separate.")
