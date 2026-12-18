# SPDX-License-Identifier: Apache-2.0
"""Kontrolle der Rundungszellen, Gegenpaare und des zusätzlichen Messwerts."""
from modell import *
from erzeugen import raw
def rnd(x,d):return Q(round(x*10**d),10**d)
def run(out):
    def get(file):return json.loads((out/(file+'.json')).read_text())
    r=get('Referenz');co=get('Kollision');r.update(co);r.update(get('Zusatzreferenz'))
    c=get('Zertifikate');U=get('Zusatzmessung');m=get('Messung');a=get('Nachmessung')
    assert c.keys()==U.keys()==r.keys()
    forces={};weights={};shifts={};margin={}
    err=2*K*Q('1e-70')
    for i,s in r.items():
        x=[list(map(Q,t)) for t in s['X']]
        n=s['n']
        f=controls(x[1])+controls(x[2])
        w=x[1][n+4]
        forces[i]=f;weights[i]=w
        shifts[i]=[v-t for v,t in zip(f,controls(x[0])*2)]
        for d,t in [(int(d),v[i]) for d,v in {**m,**a}.items() if i in v]+[(13,U[i]['forces'])]:
            assert list(map(Q,t))==[rnd(z,d)for z in f]
            gap=Q(1,2*10**d)-norm([z-rnd(z,d) for z in f])
            assert gap>err
            if d==13:margin[i]=gap
        for d,t in U[i]['w4'].items():
            assert abs(w-Q(t))+err<Q(1,2*10**int(d))
    i,=co;j=co[i]['partner']
    assert U[i]['forces']==U[j]['forces'] and Q(r[i]['D'])*Q(r[j]['D'])<0
    assert min(margin[i],margin[j])-err>Q('1.87e-15')
    def gap(A,i,j):return norm([x-y for x,y in zip(A[i],A[j])])
    assert gap(forces,i,j)+2*err<Q('6.18e-14')
    assert abs(weights[i]-weights[j])-2*err>Q('1.35e-8')
    assert U[i]['w4']['8']!=U[j]['w4']['8']
    def pretty(v):return format(dec(v),'.16E')
    pairs={}
    for n in [25,26]:
        b,d=[k for k,s in r.items()if s['n']==n and s['group']=='Grenze']
        assert Q(r[b]['D'])*Q(r[d]['D'])<0 and gap(shifts,b,d)+4*err<Q('4e-20')
        assert gap(forces,b,d)-2*err>Q('6e-8')
        pairs[str(n)]=dict(keys=[b,d],force_gap=pretty(gap(forces,b,d)),change_gap=pretty(gap(shifts,b,d)))
    result=dict(differences=pairs,collision=dict(keys=[j,i],input=U[i]['forces'],D=[pretty(Q(r[h]['D'])) for h in [j,i]],
        smallest_margin=pretty(min(margin[i],margin[j])),force_gap=pretty(gap(forces,i,j)),w4=[pretty(weights[l]) for l in [j,i]],
        w4_gap=pretty(abs(weights[i]-weights[j]))))
    (out/'Gegenproben.json').write_text(raw(result))
if __name__=='__main__':run(HERE/'daten')
