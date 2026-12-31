#!/usr/bin/env python3
"""Offline SW21–30 checks. Standard library only."""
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
    for name in ("gegenprobe","physik","kritik","abgleich"):
        got=subprocess.check_output([sys.executable,"-IBS",str(D/(name+".py"))],cwd=D)
        require(got.replace(b"\r\n",b"\n")== (D/(name+".json")).read_bytes(),name)
        data[name]=json.loads(got)
    model=data["physik"]["two_pulses"]
    require(len(model["crossings_ns"])==2 and model["H"]==model["W"]==[37],"shared dead time")
    check=data["abgleich"]
    require(check["local"]["start_pair"]==check["local"]["single"]==check["local"]["pulse_pair"],"raw collision")
    require(check["boundary"]["same_records"] and len(check["local"]["blocked"])==15,"custody")
    require(check["sw09"]["edits"]==2013 and not check["sw09"]["honest"]["positive"],"negative")
    require(check["sw19"]["positive"]["positive"] and check["sw19"]["behind_tap"]=="multiplicity","positive")
    for row,key,expected in (("physical","oracle",(4144,4144,False)),
                             ("registered","reconstructed",(4145,4144,True))):
        a=data["gegenprobe"]["SW16"][row]
        b=check["boundary"][key]
        require((a["lower_num"],a["max_upper_num"],a["positive"])==expected==
                (b["L"],b["max_upper"],b["positive"]),row)
    status=json.loads((D/"status.json").read_bytes())
    require(status["SW25"]=="STOP" and status["SW30"]=="HOLD" and
            all(status["SW"+str(i)]=="NOT_RUN" for i in range(26,30)),"decision")
    print("REPLAY OK | SW25 STOP in P | SW26-29 NOT_RUN | hardware HOLD")


FROZEN = {
    "Pruefplan.md": "3b9999bb27ab71d6a81f3f0b99fe4d5abd18dac8108f80cf739464577d76a40b",
    "SW25.md": "ee905233886393699fbcf5305aab0f792decb95a1a51863a421c1769bc6c22d8",
    "status.json": "977ed59c8950b1302176d1cfe671785bf5f85e460604f61cda182efc902591b4",
    "reference.json": "5ae010e069e98045d9abda1b5f9526570d74bd4cf85e6fc853e20ffe4961e8e5"
}

if __name__ == "__main__":
    main()
