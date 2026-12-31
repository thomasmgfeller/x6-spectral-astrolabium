#!/usr/bin/env python3
"""Offline SW01–10 checks. Standard library only."""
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
    for name in ("modell","gegen","angriff","fehler","verlust","schnittstelle","blind"):
        got=subprocess.check_output([sys.executable,"-IBS",str(D/(name+".py"))],cwd=D)
        require(got.replace(b"\r\n",b"\n")== (D/(name+".json")).read_bytes(),name)
        data[name]=json.loads(got)
    require(data["modell"]["mean_fidelity"]=="1" and len(data["modell"]["paths"])==8,"paths")
    require({k:v["F"] for k,v in data["gegen"]["cases"].items()}==
            dict(XY="1",AB="2/3",BA="2/3",mix="2/3",dephase="2/3",IZ="2/3"),"controls")
    require(data["angriff"]["pure_replacement_cases"]==216,"replacement")
    require(data["fehler"]["exact_boundary_checks"]==101,"boundary")
    require(len(data["verlust"]["cases"])==10,"loss")
    require(data["schnittstelle"]["rejected_setting"]==4,"transport")
    cases=data["blind"]["scenarios"]
    require({k for k,v in cases.items() if v["numerical_criterion"]}=={"signal","selection"},"selection")
    require(len(data["blind"]["rejected"])==6,"blind integrity")
    status=json.loads((D/"status.json").read_bytes())
    require(status["SW05"]=="PASS" and status["hardware"]=="NOT_RUN","scope")
    print("REPLAY OK | SW05 PASS in K | selection false positive reproduced | hardware NOT_RUN")


FROZEN = {
    "Pruefplan.md": "bd6ea351ca95b39b21b03872f840964c312006dd43749bbc20fc88dc200024b3",
    "SW05.md": "c2fdff82fe4fa872cd9d4d154bbd11f3934c1f6afa5c542d732fcbe393acf506",
    "Blindplan.md": "6ac3f6a327e88503b96757a9fe23672601e3d237b31afa785fc6b1864cfcd546",
    "status.json": "644843d889dcbc0fb91d80fb91228d8915eb5c842ff7685ce85827a5da336e4b",
    "reference.json": "00ebe5cf5b3a6c01adf5b7f30051e337b4a3f5491e5d13fac57c5632bdb0584b"
}

if __name__ == "__main__":
    main()
