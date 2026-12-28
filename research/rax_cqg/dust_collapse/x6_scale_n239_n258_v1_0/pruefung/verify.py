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
for name in ("breite","tiefe","ressource","kontrolle"):
    wd=base/name
    raw=check_output([sys.executable,"-IBS","test.py"],cwd=wd)
    logs[name]=raw.decode("utf8").splitlines()
    assert logs[name]==(wd/"Lauf.txt").read_text("utf8").splitlines(),name
    print("PASS",name,len(logs[name]))
# Vergleich von Rechnungen mit direkter Reaktion und Wirkungsinterpolation.
control={}
for s in logs['kontrolle']:
    if ' N ' in s and ' S ' in s:
        key,n,act=s.split()[0:5:2]
        control[key]=(int(n),Q(act),{})
    if s.startswith('R '):
        _,role,c,lo,hi=s.split()
        control[key][2][role]=(int(c),Q(lo),Q(hi))
assert len(control)==9
count=0
for s in logs['tiefe']:
    if s.startswith(' N'):
        key={'N246':'Baum','N250':'Netz','N251':'Paket'+s.split()[-1]}.get(s.split()[0])
        if key:seen=set()
    elif key and s.startswith('N inkl.'):
        assert int(s.split()[3])==control[key][0]
    elif key and s.startswith('S bis'):
        assert Q(s.split()[-2])==control[key][1]
    elif key and ' x ' in s:
        role,_,num,_,r=s.split()
        assert control[key][2][role]==(int(num),Q(r),Q(r)),(key,role)
        count+=int(num)
        seen.add(role)
    elif key and s.startswith('PASS'):
        assert seen==set(control[key][2])
assert count==sum(n-59-3*m for n,m in [(226,24),(323,36),(1086,144),(915,120)])
for row in logs['ressource']:
    if row.startswith(('Basis 100 S','Netz 142 S')):
        k='Basis' if row.startswith('Basis') else 'Nachricht'
        assert abs(Q(row.split()[3])-control[k][1])<Q('1e-7')
labels=iter(['Basis',None,'18neu',None,'144','Ring'])
pairs=0
for s in logs['breite']:
    if s.startswith('Vollordnung '):
        key=next(labels)
        if key:assert control[key][0]==int(s.split()[3])
    if s.startswith('   ') and ' M, w, R:' in s and key:
        data=control[key][2][dict(s='s1').get(s.split()[0],s.split()[0])]
        assert abs(data[1]-Q(s.split()[-1]))<Q('1e-6') and data[1]==data[2]
        pairs+=1
assert pairs>=21
print('PASS sechs Wirkungen,',count,'neue Orte nach Rolle und',pairs,'weitere Reaktionsvergleiche')
print('PASS N239–N258 | interne Prüfung | P3 HOLD')
