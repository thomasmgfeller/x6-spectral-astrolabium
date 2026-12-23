# SPDX-License-Identifier: Apache-2.0
"""I1.17. HTML mit beiden Prüfprotokollabschnitten und optional mit Node.js prüfen."""
from pathlib import Path
from decimal import Decimal as D, localcontext
import json
import subprocess
import sys

if not __debug__:
    raise SystemExit('Ohne -O ausführen.')
root=Path(__file__).resolve().parent
html=(root/'X6_SCALE_I1_17.html').read_text(encoding='utf-8')
log=(root/'Lauf.txt').read_text(encoding='utf-8').splitlines()
raw=html.split('<script id="data" type="text/plain">',1)[1].split('</script>',1)[0].strip()
rows=raw.splitlines()
assert len(rows)==3
for tag,line in zip(('Paar 0','Paar 1','Sechs Enden'),rows,strict=True):
    (k,)=(j for j,t in enumerate(log) if t.startswith(tag+' | × 10^18 ab für '))
    assert line==log[k+1]
p,q,r=([int(a) for a in line.split()] for line in rows)
assert len(p)==len(q)==12 and len(r)==9
assert all(p[j]==q[j] for j in (0,1,2,8,9,10,11))
assert p[3]>q[3] and p[5]<q[5]
for data in (p,q,r):
    assert data[3]==data[4] and 0<=data[2]-sum(data[3:6])<=2
for a in (p,q):
    assert 0<=2*a[8]+1-a[6]-a[7]<=2
print('PASS | HTML mit 33 Intervallgrenzen aus P, Q und der Erweiterung abgeglichen.')


def vergleich():
    js=html.split('<script id="math">',1)[1].split('</script>',1)[0]
    code='const document={getElementById:()=>({textContent:'+json.dumps(raw)+'})};\n'+js
    code+="""
const data = [pair(0),pair(1),Array.from({length:2501},(_,i)=>six(i-1250))];
console.log(JSON.stringify(data));
"""
    a,b,states=json.loads(subprocess.check_output(['node','-e',code]))
    E=D(10)**18
    def check(v,lo,hi,n):
        val=D(v.replace('−','-').replace(',','.').removesuffix(' %'))
        assert lo<=hi and max(abs(lo-val),abs(hi-val))<D(10)**(-n)
    def weights(row,data,d):
        m=data[2]
        check(row['sum'],m/E,(m+1)/E,12)
        for fac,w,(amount,fraction) in zip((1,1,-2),data[3:6],row['rows'],strict=True):
            u=w+fac*d
            check(amount,u/E,(u+1)/E,12)
            check(fraction,100*u/D(m+1),100*(u+1)/D(m),6)
    for row,data in ((a,p),(b,q)):
        weights(row,data,0)
        for i,v in enumerate(row['diff'],3):
            check(v,(q[i]-p[i]-1)/E,(q[i]-p[i]+1)/E,12)
    for k,row in zip(range(-1250,1251),states,strict=True):
        d=D(k)/10**9
        weights(row,r,d*E)
        check(row['delta'],d,d,9)
        check(row['mean'],r[6]/E,(r[6]+1)/E,12)
        shifts=[]
        for f,z,v in zip((-1,5,1,-5,-4,4),(9,9,9,9,2,2),row['clocks'],strict=True):
            m=d*f/(64*(D(2)**-20)*(D(z)/40))
            lo,hi=sorted((r[7]*m,(r[7]+1)*m))
            check(v,(r[6]+lo)/E,(r[6]+1+hi)/E,10)
            shifts.append(m*z)
        assert abs(sum(shifts))<D('1e-40')
    print('PASS | Node.js. P, Q und 2501 Reglerstellungen mit 15006 Enduhren geprüft.')


if __name__=='__main__':
    if sys.argv[1:]==['--node']:
        with localcontext() as ctx:
            ctx.prec=58
            vergleich()
    elif sys.argv[1:]:
        raise SystemExit('Aufruf mit oder ohne --node')
