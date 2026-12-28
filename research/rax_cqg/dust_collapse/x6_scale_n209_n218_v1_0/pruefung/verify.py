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
for name in ("reichweite","traeger","variation","kontrolle"):
    wd=base/name
    raw=check_output([sys.executable,"-IBS","test.py"],cwd=wd)
    logs[name]=raw.decode("utf8").splitlines()
    assert logs[name]==(wd/"Lauf.txt").read_text("utf8").splitlines(),name
    print("PASS",name,len(logs[name]))
from ast import literal_eval
k=logs["kontrolle"]
a=literal_eval(k[0].split(" ",1)[1])
b=dict(literal_eval(next(l for l in logs["reichweite"] if l.startswith("N211 [")).split(" Schicht")[0][5:]))
assert (a['total'],a['positive'],a['protected'],a['six'])==(b['alle'],b['zulässig'],b['davon 59 erhalten'],b['Vorzeichen'])
def block(lines,title,size):
    n=next(i for i,s in enumerate(lines) if s.startswith(title))+1
    return {t[0].split(',')[0]:tuple(map(Q,t[1:])) for t in (s.split() for s in lines[n:n+size])}
for title,name,n in [('N208 87','Referenz 87',7),('Einzelmeldungen 94','Einzelmeldungen 94',10),('M_q=1 88','Neu 88',8)]:
    assert block(k,title,n)==block(logs['traeger'],name,n)
c=block(k,'Doppelweg 100',10)
rows=[s for s in logs['variation'] if s.startswith('M,R')]
assert len(rows)==7
for l,name in zip(rows,('h0','k0','l0','q0','r0','p','s')):
    values=re.findall(r'\[([^,]+),',l)
    assert len(values)==2 and all(abs(Q(v)-r)<Q('1e-7') for v,r in zip(values,c[name]))
print('PASS N218 | 4 Zählungen, 32 Ortsklassen mit M und R (Ausgabegenauigkeit)')
print('PASS N209–N218 | intern | autonome Dynamik NOT_RUN | P3 HOLD')
