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
for name in ("anschluss","kausal","struktur","kontrolle"):
    wd=base/name
    raw=check_output([sys.executable,"-IBS","test.py"],cwd=wd)
    logs[name]=raw.decode("utf8").splitlines()
    assert logs[name]==(wd/"Lauf.txt").read_text("utf8").splitlines(),name
    print("PASS",name,len(logs[name]))
def mainrow(prefix):
    row,=[s for s in logs["anschluss"] if s.startswith(prefix)]
    return row[len(prefix):].split()
blocks="\n".join(logs["kontrolle"]).split("Orte ")[1:]
assert len(blocks)==3
for n,block in zip((81,84,87),blocks):
    a=block.splitlines()
    assert a[0].startswith(str(n)+" ")
    for tag,val in zip("vwu",a[1].split()[-3:],strict=True):
        lo,hi=map(Q,mainrow(f"Box {n} {tag} "))
        c=Q(int(val),10**60)
        assert lo<c-Q(1,10**33)<c+Q(1,10**33)<hi
    for key,code in zip(["A6","B6","A7","B7","('h', 0)","('k', 0)","('l', 0)","p"],
                        ["A6","B6","A7","B7","h0","k0","l0","p0"],strict=True):
        r,=[s for s in a if s.startswith(key+" (")]
        lo,hi=map(int,re.findall(r"-?[0-9]+",r[len(key):]))
        x,y=map(int,mainrow(f"Last {n} {code} "))
        assert 10*x<=lo<hi<=10*y
    dim=mainrow(f"Zertifikat {n} Orte: Trägheit (-,+) ")
    assert any(s.endswith(" ".join(dim[:2])) and s.startswith("Charakteristisches") for s in a)
    assert dim[-1]==a[3].split()[3]
assert logs["struktur"][0].endswith(" ".join(mainrow("N197: Dreier ")))
for line in logs["anschluss"]:
    if line.startswith("r, Komponenten"):
        q,shape,k22,tr,cnt=re.fullmatch(r".*keit: (\d) (\(.*\)) (\d+) (\S+) (\d+)",line).groups()
        assert any(s.startswith(f"Komponenten {shape} q {q} Fälle {cnt} K22 {k22} ") for s in logs["struktur"])
print("PASS N208 | Zeitboxen, 24 Lastintervalle, Trägheiten und Strukturvergleich")
print("PASS N199–N208 | intern | autonome Dynamik NOT_RUN | P3 HOLD")
