#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Rebuild the finite input table of X6/Felder.lean. Standard library only.

python3 generate_fields.py [path/to/X6_Metrik_or_its_zip] [--write]
The default checks data equality without replacing anything.
"""
from pathlib import Path
import argparse, json, hashlib
from io import BytesIO
from zipfile import ZipFile
from fractions import Fraction as Q

HERE=Path(__file__).resolve().parent
T=10**90
A=10**11
Z=(15,17,20,22)
FIELDS=('w','V','W','L')

def read(path,name):
    if path.is_dir(): return (path/name).read_bytes()
    with ZipFile(path) as z: return z.read('X6_Metrik/'+name)

def fetch(path):
    b=read(path,'Felder.json')
    assert hashlib.sha256(b).hexdigest()=='9e86d891014b76acd2aabefff717b8bb486462be2aa066dc7f0890da1b805d4e'
    cases=json.loads(b)['cases']
    arc=read(path,'X6_Autonomie_Schritt_5_Pruefpaket.zip')
    assert hashlib.sha256(arc).hexdigest()=='57f1d9012a455ae76d4f388b545ddce9df6380bbebcfa3face5ef60589c87ae0'
    for n in (5,4):
        p=f'X6_Autonomie_Schritt_{n}/'
        with ZipFile(BytesIO(arc)) as z:
            if n==5:witnesses=json.loads(z.read(p+'Zeugen.json'))
            arc=z.read(p+f'X6_Autonomie_Schritt_{n-1}_Pruefpaket.zip')
    with ZipFile(BytesIO(arc)) as z:
        m,tau=json.loads(z.read('X6_Autonomie_Schritt_3/Vorstudie/Eingaben/Modell.json'))
    return cases,witnesses,m,tau

def source(data, model, tau):
    n=data['N']
    times={0:Q(0),1:Q(1),2:2+Q(32,2**21),2*n-1:Q(1,2**20)}
    p=dict(zip(Z,(Q(0),Q(-1,10**14),Q(1,10**14),Q(0))))
    for i in (*range(4),7,*Z):times[n+i]=Q(model['fixed'][str(n+i)])
    for i,v in zip(Z,tau['H']['32'],strict=True):times[i]=Q(v)+p[i]/2**21
    assert sorted(set(range(2*n))-set(times))==data['variables']
    Y={i:(x,x) for i,x in times.items()}
    rad=Q(1,10**28)
    for i,z in zip(data['variables'],data['center72'],strict=True):
        x=Q(z,10**72)
        Y[i]=(x-rad,x+rad)
    P=[sorted(i for i,k in model['E'] if j==k)for j in range(n)]
    special={(15,16):-1,(16,18):-1,(17,18):-1,(18,7):-1,(22,7):-89*A//8,(22,21):19969*A//256}
    C=[{i:A*(1,-9,16,-8,0)[min(sum(i in P[k] for k in p),4)]+special.get((i,j),0)
        for i in p}for j,p in enumerate(P)]
    w=[Y[i+n]for i in range(n)]
    V=[(len(p),)*2 for p in P]
    W=[tuple(sum(w[i][s] for i in p)for s in range(2)) for p in P]
    L=[0]*n
    for j in sorted(range(n),key=lambda k:len(P[k])): L[j]=max([L[i]+1 for i in P[j]]+[0])
    return Y,P,C,dict(w=w,V=V,W=W,L=[(k,k)for k in L])

def interval(a):
    return '⟨'+', '.join(map(str,a))+'⟩'
def scaled(a):
    z=Q(a*T)
    assert z.denominator==1
    return int(z)
def difference(a,b):
    return interval((scaled(a[0]-b[1]),scaled(a[1]-b[0])))

def entries(path):
    cases,witnesses,m,tau=fetch(path)
    rows=[]
    for case,example in zip(cases,witnesses,strict=True):
        n=case['n']
        assert n==example['N']
        t,P,C,f=source(example,m[str(n)],tau)
        for r in case['fields']:
            j=r['site'];name=r['field'];a=f[name]
            assert n==r['n']
            k=r['counterexample']
            if k:
                assert k['predecessor'] in P[j] and r['status']=='CONE_FAIL'
            else: assert r['status']=='SIGNATURE_FAIL'
            edges=['⟨%d, %d, %s, %s⟩'%(i,C[j][i],difference(t[j],t[i]),difference(a[i],a[j])) for i in P[j]]
            items=',\n     '.join(edges)
            row=(n,j,FIELDS.index(name),interval(r['m']),interval(r['b']),interval(r['h']),
                 'true' if k else 'false',k['predecessor'] if k else 0,k['ratio_squared_lower'] if k else 0,items)
            rows.append('  ⟨%d, %d, %d, %s, %s, %s, %s, %d, %d,\n    [%s]⟩'%row)
    assert len(rows)==100
    return 'def samples : List Row := [\n'+',\n'.join(rows)+']\n'

def main():
    if not __debug__:raise ValueError('Run without -O')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('path',type=Path,nargs='?',default=HERE.parent/'X6_Metrik')
    p.add_argument('--write',action='store_true')
    args=p.parse_args()
    path=HERE/'X6/Felder.lean'
    content=path.read_text(encoding='utf-8')
    first,last=('-- BEGIN DATA\n','-- END DATA\n')
    before,rest=content.split(first)
    old,after=rest.split(last)
    new=entries(args.path)
    if args.write:path.write_text(before+first+new+last+after,encoding='utf-8')
    else:assert new==old,'Source table mismatch'
    print('PASS · 100 Zeilen aus #527 und Felder.json')
if __name__=='__main__':main()
