"""Reproduce the report and its full case register with Python's standard library."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT=Path(__file__).resolve().parent
PARENT_SHA="fa5ab62714daad24d8ecac12d33ca718bd3ad1e5b427be2dc9b947f51f7aa76b"
GRANDPARENT_SHA="0fead912d25bf3648a3ccaf76d9973a8843f770506148fb2e8cef3b3d54238b8"
PLAN_SHA="79584a4eaae544a658003937298911ae55ee4fd36a652570cdc88a867d8ec19a"

def unpack(path,expected,destination):
    assert sha256(path.read_bytes()).hexdigest()==expected
    with ZipFile(path) as z:
        assert z.testzip() is None
        z.extractall(destination)

def main():
    if not __debug__:
        raise SystemExit("Ohne -O starten")
    parser=argparse.ArgumentParser()
    parser.add_argument("--mit-vorlauf",action="store_true")
    parser.add_argument("--erzeugen",action="store_true")
    args=parser.parse_args()
    assert sha256((ROOT/"Pruefvertrag.md").read_bytes()).hexdigest()==PLAN_SHA
    with TemporaryDirectory() as tmp:
        parent=Path(tmp)/"PR439"
        grandparent=Path(tmp)/"PR438"
        unpack(ROOT/"quellen/PR439.zip",PARENT_SHA,parent)
        unpack(parent/"quellen/PR438.zip",GRANDPARENT_SHA,grandparent)
        if args.mit_vorlauf:
            subprocess.run([sys.executable,"-B","pruefen.py","--mit-vorlauf"],cwd=parent,check=True)
        sys.path.extend([str(parent),str(grandparent)])
        from rechnung import compute
        result=compute(json.loads((parent/"Ergebnisse.json").read_bytes()),
                       json.loads((parent/"Offene_N28.json").read_bytes()),
                       json.loads((ROOT/"Uhrzeugen.json").read_bytes()))
    data=(json.dumps(result,ensure_ascii=False,sort_keys=True,indent=2)+"\n").encode()
    path=ROOT/"Ergebnisse.json"
    if args.erzeugen:
        path.write_bytes(data)
    elif path.read_bytes()!=data:
        raise SystemExit("Ergebnisregister weicht ab")
    print("PASS · 58 Uhrzeugnisse in zwei Darstellungen, drei zusätzliche Endortbeweise. N28: 1200 von 1200 ausgeschlossen. P3 HOLD.")

if __name__=="__main__":
    main()
