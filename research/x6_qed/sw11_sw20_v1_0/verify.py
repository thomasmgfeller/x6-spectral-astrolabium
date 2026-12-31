#!/usr/bin/env python3
"""Offline SW11–20 checks. Standard library only."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

D = Path(__file__).resolve().parent


def require(condition, label):
    if not condition:
        raise SystemExit("FAIL "+label)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    if not __debug__:
        raise SystemExit("Run without -O")
    pinned = {}
    for line in (D/"SHA256SUMS").read_text("ascii").splitlines():
        h,path = line.split("  ")
        require(path not in pinned and Path(path).name == path, path)
        require(sha(D/path)==h,path)
        pinned[path]=h
    require(set(pinned)=={p.name for p in D.iterdir() if p.is_file() and p.name!="SHA256SUMS"},"inventory")
    for f,h in json.loads((D/"reference.json").read_bytes()).items():
        base = D/"reference" if (D/"reference").is_dir() else D.parents[2]
        require(sha(base/f)==h,f)
    for path,h in FROZEN.items():
        require(pinned[path]==h,path)
    data={}
    for name in ("spur_a","spur_b","bindung","angriffe","replay","statistik","blindtest","fpga","systemtest"):
        got=subprocess.check_output([sys.executable,"-IBS",str(D/(name+".py"))],cwd=D)
        require(got.replace(b"\r\n",b"\n")== (D/(name+".json")).read_bytes(),name)
        data[name]=json.loads(got)
    require(sum(data["bindung"].values())==1060,"status checks")
    attacks=data["angriffe"]
    require(sum(sum(attacks[p+"_single_bit_rejected"].values()) for p in ("pre","post"))==7096,"edits")
    case=data["replay"]["selection"]
    require(case["changed"]==2013 and len(case["blocked"])==6 and case["outside_M_joint_before_positive"],"selection")
    require(not data["statistik"]["cases"]["sw09_counts"]["pass"],"SW16")
    require(sum(x["single_bits_rejected"] for x in data["fpga"].values())==904,"transport")
    status=json.loads((D/"status.json").read_bytes())
    require(status["SW15"]=="PASS" and status["hardware"]=="NOT_RUN","scope")
    for step,cases in (("SW17",{k:v["direct_pass"] for k,v in data["blindtest"]["series"].items()}),
                       ("SW19",{k:v["stats"]["pass"] for k,v in data["systemtest"].items()})):
        for flag,label in ((True,"positive"),(False,"negative")):
            require({k for k,v in cases.items() if v is flag}==set(status[step][label]),step)
    print("REPLAY OK | SW15 PASS in M | synthetic only | hardware HOLD")


FROZEN = {
    "Pruefplan.md": "4d2ab475d8540a2226d2a5870b6d7cc9d435db283534e80b2e96851616e926c5",
    "SW15.md": "7798d575069a0e567426d5c1f510fb01c5fc6e22f5e172137e707ace8e31ddbf",
    "Blindplan.md": "08d9a2009a21cc15a8b6289dcf288b7c8511ec5a81407b5db602861b0fb8618d",
    "status.json": "5304b08a37ce148377792f726aa0a2a9dea19e0c639713bef3d5decee1081da2",
    "reference.json": "3ba4c798e12df08890debef8c1bf2216b623a8c124456056011458b901d89e64"
}

if __name__ == "__main__":
    main()
