# SPDX-License-Identifier: Apache-2.0
"""Nur nach der Prognose. Direkter Abgleich mit dem vollständigen Modell."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from aufbau import *
sys.path.insert(0,str(O))
import kopplung as old
def bridge(p,end,r,truth):
    base=start(p)
    for j in range(3):
        rec=r[j];st=rec['zertifikat']
        def fn(t):return evaluate(base,r[:j],ZERO,end,t)
        x=[v for s in range(8+j,11)for v in (mid(base['t'][7])+s-7,ZERO,ZERO)]
        for _ in range(15):
            f,J=fn(x);R=approx_inv(J)
            d=[prod(a,f).mid()for a in R];x=[pt(a.mid()-u)for a,u in zip(x,d)]
            if max(map(abs,d))<10**23:break
        assert all(a.mid()==unpack(b).mid()for a,b in zip(x[:3],rec['x']))
        # Die gesamte Referenzbox einschliesslich der Hilfsgrössen liegt im Eindeutigkeitsgebiet.
        assert all((a-b).norm()<st['gross'] for a,b in zip(x,truth[3*j:],strict=True))
        f,J=fn(x);R=approx_inv(J)
        beta=absmax([prod(v,f)for v in R])
        assert beta==st['korrektur']
        for rad,delta in [('gross','defekt'),('radius','klein')]:
            rr=st[rad];_,J=fn([around(a.mid(),rr)for a in x])
            alpha=max(sum((num(int(i==k))-prod(row,col)).norm()for k,col in enumerate(zip(*J)))for i,row in enumerate(R))
            assert alpha==st[delta] and beta*B+alpha*rr<rr*B
def check(n,W,z,p,answer):
    t=old.Joint(f'V{n}-',W if W in plan['Archiv']else 2042);t.q.W=W
    x=list(map(Q,z['x']));y=list(map(Q,z['wege']))
    v=[x[i]for i in t.q.idx]+[y[i]for i in old.I]+[Q(z['nu']),Q(z['werte']['z'])]
    cert=t.certify(v,Q(1,2**38),0,0)
    assert json.loads(raw(cert))=={k:f for k,f in z.items() if k!='delta_h'}
    k,m,a,b,_=t.q.p
    assert params(n)==[boxq(j,Q('1e-62'))for j in (k,k*m,k*m*a,k*m*b)]
    q=lambda i:unpack(boxq(x[i],RAD))
    truth=[h for i in Z for h in [q(i),q(n+i)/S-1,q(2*n+i-8)]]
    for mode in plan['Rand']:
        force=None if mode=='Impuls'else unpack(p['endkraft'])
        bridge(p['start'],force,answer[mode]['frei'],truth)
    # Direkter Gradient und Jacobi-Matrix aus #549, jeweils abseits der Nullstelle.
    # Gewichte werden nach w=S(1+v) umskaliert. Die Probe ändert keine Wegmenge.
    sid={i:(i,n+i,2*n+i-8)for i in Z}
    indexes=[j for i in Z for j in sid[i]]
    sc=Q(S.a,B); assert S.a==S.b
    scale=lambda i:sc if n<=i<2*n else Q(1)
    for m0 in [-1,1]:
        probe=v[:]
        for j,i in enumerate(indexes):
            probe[t.at[i]]+=scale(i)*Q(m0*(1+j),2048)
        f,J,*_=t.eq(probe,Q(1,2**38),0,0)
        xq=t.unpack(probe)[0]
        past=start(p['start'])
        sol=[e for i in Z for e in (num(xq[i]),num(xq[n+i])/S-1,num(xq[2*n+i-8]))]
        prefix=[]
        for i in Z:
            cols=indexes[3*(i-8):]
            for end in (None,unpack(p['endkraft'])):
                rows=[i-1]+cols[:-1] if end is None else cols
                g,D=evaluate(past,prefix,ZERO,end,sol[len(prefix)*3:])
                for idx,h,row in zip(rows,g,D,strict=True):
                    assert (h-num(f[t.at[idx]]*scale(idx))).zero()
                    for j,vv in zip(cols,row,strict=True):
                        assert (vv-num(J[t.at[idx]][t.at[j]]*scale(idx)*scale(j))).zero()
            prefix.append(dict(x=[pack(q0)for q0 in sol[len(prefix)*3:len(prefix)*3+3]],last='0'))
if __name__=='__main__':
    assert __debug__
    def data(name):return json.loads((ROOT/'daten'/(name+'.json')).read_text())
    inputs,out,add=map(data,['Eingaben','Vorhersagen','Zusatz'])
    assert seal(out)==data('Siegel')['vorhersagen']
    for tag,p in inputs.items():
        n,W=map(int,tag.split('_'))
        z=add[tag]if tag in add else json.loads((O/'daten'/f'V{n}-_{W}.json').read_bytes())['versuche']['ohne_Leser']
        check(n,W,z,p,out[tag])
    print('PASS 8 Quellzertifikate · 48 Referenzboxen in Eindeutigkeitsgebieten · 96 Gradientenproben mit 4032 Jacobi-Einträgen')
