# SPDX-License-Identifier: Apache-2.0
"""Offline-Nachrechnung mit Vergleich der beiden Verfahren."""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
import re
import sys

if not __debug__:
    raise SystemExit("Ohne -O ausführen.")
base=Path(__file__).resolve().parent
paths=set()
for line in (base/"SHA256SUMS").read_text("utf-8").splitlines():
    digest,name=line.split("  ",1)
    p=(base/name).resolve()
    assert p.is_relative_to(base) and name not in paths
    assert sha256(p.read_bytes()).hexdigest()==digest,name
    paths.add(name)
assert paths=={p.relative_to(base).as_posix() for p in base.rglob("*")
               if p.is_file() and p!=base/"SHA256SUMS" and "__pycache__" not in p.parts}
print("PASS SHA-256",len(paths))
logs={}
for name in ("lokal","wirkung","ressource","kontrolle"):
    wd=base/name
    raw=check_output([sys.executable,"-IBS","test.py"],cwd=wd)
    logs[name]=raw.decode("utf8").splitlines()
    assert logs[name]==(wd/"Lauf.txt").read_text("utf8").splitlines(),name
    print("PASS",name,len(logs[name]))
control={a[0]:tuple(map(Q,a[1:])) for a in (s.split() for s in logs['kontrolle'][20:43])}
assert len(control)==23
reference={}
for line in logs['wirkung'][2:9]:
    name,M,w,L,c,R=line.split()
    reference[name[0]]=tuple(map(Q,(w,M,L,R)))
assert len(reference)==7
for name,row in control.items():
    assert reference[name[0]]==row,name
for line in logs['lokal'][-3:-1]:
    assert reference[line[0]][:2]==tuple(map(Q,line.split()[-3:-5:-1]))
r=logs['ressource']
i=next(i for i,s in enumerate(r) if s.startswith("Aufbau (6,)"))
for name,line in zip("hklpqrs",r[i+1:i+8]):
    a,b=map(Q,re.findall(r'\[([^,]+),',line))
    assert abs(a-reference[name][1])<Q('1e-7') and abs(b-reference[name][3])<Q('1e-7')
print("PASS 23 Orte mit w, M, L, R und Zusatzvergleiche (Ausgabegenauigkeit)")
print("PASS N219–N228 | intern | P3 HOLD")
