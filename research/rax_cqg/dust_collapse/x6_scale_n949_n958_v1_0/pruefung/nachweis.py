# SPDX-License-Identifier: Apache-2.0
"""Replay the unmodified numerical inputs from #697 and the N939–N942 proofs."""
import argparse
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OLD = "231171394fb0bcd8a7a9f75ea4f03aa9a3baab0336fca7bf6807261ce1355087"

def check(name):
    data = subprocess.check_output([sys.executable, "-IBS", str(ROOT/(name+".py"))], cwd=ROOT)
    assert json.loads(data) == json.loads((ROOT/(name+".json")).read_bytes()), name
    print(name, "OK", flush=True)

def replay(full=True):
    if not __debug__:
        raise SystemExit("Assertions required")
    original = (ROOT/"N938.sha256").read_bytes()
    assert sha256(original).hexdigest() == OLD
    jobs = []
    for line in original.decode().splitlines():
        h, name = line.split("  ", 1)
        if name == "lauf.json" or name == "verify.py":
            continue
        if name.endswith((".py", ".json")) or name in ("LICENSE","NOTICE"):
            assert sha256((ROOT/name).read_bytes()).hexdigest() == h, name
            if name.endswith(".json"):
                jobs.append(name[:-5])
    assert len(jobs) == 26
    if full:
        with ThreadPoolExecutor(max_workers=3) as pool:
            list(pool.map(check, jobs))
    else:
        print("N938 inputs checked by SHA-256, full upstream recomputation skipped")
    for name in ("ruecklauf", "probe", "senke", "wiederlesen"):
        check(name)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--kurz",action="store_true")
    replay(not parser.parse_args().kurz)
