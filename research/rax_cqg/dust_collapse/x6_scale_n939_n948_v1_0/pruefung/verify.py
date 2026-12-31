# SPDX-License-Identifier: Apache-2.0
"""Verify the published N943 decision, evidence, statuses and arithmetic offline."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
PLAN = "6b4a3c5e2548d2ad95f65970354c09f1d9c34f66"
PROOF = "4c85f2ef37863b1365b3518beb1ba5fb3e663e9c"
GATE = "1e790dd94859554e983c014905c79d47ee7c792b"
DECISION = "fd9ff1dd07cb096cfc58894e8b0807dd163952c166841ab1bbe19431af33e644"

def read(path):
    return (ROOT/path).read_text("utf8")

def check_list(lines):
    out = {}
    for line in lines.strip().splitlines():
        h, name = line.split("  ", 1)
        path = ROOT/name
        assert path.name == name and name not in out
        assert path.is_file() and not path.is_symlink()
        assert sha256(path.read_bytes()).hexdigest() == h, name
        out[name] = h
    return out

def main():
    if not __debug__:
        raise SystemExit("Assertions required")
    parser = argparse.ArgumentParser()
    parser.add_argument("--kurz", action="store_true", help="skip upstream recomputation only")
    args = parser.parse_args()
    hashes = check_list(read("SHA256SUMS"))
    assert set(hashes)=={p.name for p in ROOT.iterdir() if p.name not in ("SHA256SUMS","__pycache__")}
    assert hashes["N943.md"] == DECISION
    decision = read("N943.md")
    assert PLAN in decision and PROOF in decision
    before = check_list(decision.split(chr(96)*3)[1])
    assert set(before) == set(hashes) - {"README.md","Entscheidung.md","lauf.json","verify.py","N943.md"}
    data = json.loads(read("lauf.json"))
    assert [data[k] for k in ("plan","proof","decision")] == [PLAN, PROOF, GATE]
    assert data["base"] == json.loads(read("probe.json"))["baseline"]
    assert (data["P3"],data["Lambda"],data["variant"],data["recursion"]) == ("HOLD",0,"II",False)
    assert data["gate"] == "N943 STOP" and data["n943_sha256"] == DECISION
    assert data["evidence"] == before and len(data["steps"]) == 10
    expected = "DONE DONE PARTIAL NEGATIVE STOP NOT_RUN NOT_RUN NOT_RUN NOT_RUN DONE"
    for i,s in enumerate(expected.split(),939):
        assert data["steps"]["N"+str(i)] == s and f"| N{i} | {s} |" in read("Entscheidung.md")
    subprocess.run([sys.executable,"-IBS",str(ROOT/"nachweis.py")]+(["--kurz"] if args.kurz else []),
                   cwd=ROOT, check=True)
    assert json.loads(read("probe.json"))["candidate"] == "STOP"
    assert json.loads(read("wiederlesen.json"))["all_three_position_obstructions"]
    print("REPLAY OK | N943 STOP | 296 triples | 13320 assignments | N944–N947 NOT_RUN | P3 HOLD")

if __name__ == "__main__":
    main()
