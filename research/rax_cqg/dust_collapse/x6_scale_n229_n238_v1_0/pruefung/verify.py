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
for name in ("struktur","prozess","bilanz","kontrolle"):
    wd=base/name
    raw=check_output([sys.executable,"-IBS","test.py"],cwd=wd)
    logs[name]=raw.decode("utf8").splitlines()
    assert logs[name]==(wd/"Lauf.txt").read_text("utf8").splitlines(),name
    print("PASS",name,len(logs[name]))
cases={}
for s in logs['kontrolle']:
    if ' N ' in s and ' Ziele ' in s:
        key=s.split()[0]
        table={}
        cases[key]=(Q(s.split()[4]),table)
    elif re.fullmatch(r'[a-zA-Z]+\d*(?: -?\d+\.\d+){4}',s):
        tag,*vals=s.split()
        if tag[0] in 'ahklpqrs':table[tag]=tuple(map(Q,vals))
labels=iter(['Basis','Abstimmung',None,'8-lokal','8-geteilt',None,'8-gemeinsam','18-lokal'])
n=0
def check():
    if key:
        assert sorted(rows)==sorted(cases[key][1].values()),key
key=None
for s in logs['bilanz']:
    if s.startswith('Fall '):
        check()
        rows=[]
        key=next(labels)
        if key:assert Q(s.split(' S ')[1].split()[0])==cases[key][0]
    if key and s.startswith("('") and len(s.split(') ')[1].split())==4:
        rows.append(tuple(map(Q,s.split(') ')[1].split())))
        n+=1
check()
assert n==23+24+32+31+30+69
assert any('683/51051' in s for s in logs['bilanz'])
assert any('683/51051' in s for s in logs['kontrolle'])
print('PASS sechs Wirkungsvergleiche,',n,'neue Orte mit M, Gewicht, L, R (gerundet, als Multimenge)')
print('PASS N229–N238 | intern | P3 HOLD')
