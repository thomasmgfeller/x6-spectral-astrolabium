# SPDX-License-Identifier: Apache-2.0
"""Geöffnete Vergleiche, vollständige zeitliche Haltereaktion und deren Summe."""
import sys,hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'kern'))
from kraft import *
V=ROOT/'vorstudie'
def unpack(x):return I(*x)
def box(v):return num(Q(v))+I(-10**24,10**24)
def hold(x,p,j,dx,mode,load,flux):
    # Alle alten Zeitzeilen, auf die der veränderte Teil einwirkt.
    t={int(i):unpack(a)for i,a in p['zeit'].items()}
    v={}
    for i in T:t[i],v[i],_=x[3*(i-8):3*(i-7)]
    k=unpack(p['k']);h=unpack(p['H'])
    A={j-1:k*(dx[2]-dx[0])}
    for a,i,c in C:
        if i>=j and (a in P or a<j):
            dt,dv,_=dx[3*(i-j):3*(i-j+1)]
            A[a]=A.get(a,ZERO)-S*c*((1+v[i])*dt+dv*(t[i]-t[a]+dt))
    assert (A[j-1]+flux).zero()
    assert all(not y.zero()for a,y in A.items() if a!=j-1 or mode=='Quelle')
    assert (sum(A.values(),ZERO)+load).zero()
    assert max(y.width()for y in A.values())<B//10**25
    mat=h*dx[2]if j>8 else None
    if mat is not None:assert not mat.zero()
    return dict(zeit={str(a):pack(y)for a,y in A.items()},material=pack(mat)if mat is not None else None)
def compare(out,full):
    for row in (ROOT/'Vorvergleich.sha256').read_text().splitlines():
        h,p=row.split('  ')
        assert hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h
    read=lambda name:json.loads((V/'daten'/(name+'.json')).read_bytes())
    old=read('Vorhersagen');values=read('Vergleich');inputs=read('Eingaben')
    results={};count=0
    for tag,m in out.items():
        n=int(tag[:2]);ref=full[tag]['frei']['x']
        p=inputs[tag]['start']
        for i,v in p['zeit'].items():assert box(ref[int(i)]).meet(unpack(v))
        assert all(z['steller_ok']for z in full[tag].values())
        x=list(map(unpack,m['null']))
        truth=[z for i in T for z in (box(ref[i]),box(ref[n+i])/S-1,box(ref[2*n+i-8]))]
        for u,v in zip(x,truth,strict=True):
            assert u.meet(v) and (point(u)-v).norm()<m['zertifikat']['aussen']
        r=results[tag]={}
        for mode,label in [('Quelle','Endkraft'),('Bilanz','Impuls')]:
            seq=old[tag][label]
            base=[unpack(z)for row in seq['frei']for z in row['x']]
            assert all(a.meet(b)for a,b in zip(x,base,strict=True))
            u=r[mode]={}
            for j in T:
                for sign in ['-','+']:
                    key=str(j)+sign
                    assert seq['frei'][:j-8]==seq[key][:j-8]
                    end=[unpack(z)for row in seq[key][j-8:]for z in row['x']]
                    load=num(Q(sign+'1e-6'))
                    rec=m['orte'][str(j)][mode][sign]
                    dx=[load*unpack(v)for v in rec['Y']]
                    dB=unpack(rec['dB'])*load
                    match=values[tag][label]['antworten'][key]
                    assert dB.meet(unpack(match['delta_endkraft']))
                    for i,z in enumerate(dx):
                        assert z.meet(end[i]-base[i+3*(j-8)])
                        assert (x[i+3*(j-8)]+z).meet(end[i])
                        if i%3==0:assert z.meet(unpack(match['delta'][i//3+j-8]))
                    a=hold(x,p,j,dx,mode,load,unpack(rec['dT'])*load)
                    assert (-unpack(a['zeit'][str(match['frueher'])])).meet(unpack(match['rest']))
                    u[key]=dict(dx=diag(dx),dB=pack(dB),halten=a)
                    count+=1
        for sign in ['-','+']:
            delta=full[tag][sign]['aenderung']
            orientation=1 if sign=='+'else -1
            test=lambda i:orientation*(num(Q(delta[i]))+I(-2*10**24,2*10**24))
            assert min(test(y).a for y in ('t7','t8','t16','w16'))>0 and test('U10').b<0
            assert (test('t8')-orientation*unpack(r['Quelle']['8'+sign]['dx'][0])).a>0
    assert count==96
    print('PASS 96 Vergleiche mit #551 | 96 Reaktionssummen | 16 Rückwirkungen | 24 Stellerprüfungen')
    return results
