# SPDX-License-Identifier: Apache-2.0
"""N912. N906 graph replay extended to independent starts for unselected X."""
import sys, copy, json
from itertools import combinations,permutations
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from dritte import k,I,starts,template,T,U,W,extra,zero,tables,pairs,transport,limits
from motor import M
from norm import read

R0=Q('2e-6')
H0=Q('.010')
assert (Q('1e-6')+H0*Q('1e-5'))*k.D+8*(M+16*R0**2).mag()*R0*H0**2<R0*k.D
def replay(m,sel,tube):
    o=copy.copy(template)
    for name in ('t','past','R','names','w','warn'):
        setattr(o,name,getattr(template,name).copy())
    assert len(o.held)==118 and len(o.targets)==36
    pins=[i for side in o.pins for i in side[1:]]
    H,D,J,B,Y,S,R,A,G,F,L=[x-y for x,y in zip(tube[0],starts)]
    for j,(l,r) in enumerate(m):
        o.add('X',T+H if j in sel else T+k.band(0,R0),[pins[l],pins[r]],late=True,bridge=True)
    assert sum(map(len,o.past))==4282
    parents=[198+j for j in sel]+[pins[i] for i in extra]
    assert all(i not in o.past[j] for i,j in permutations(parents,2))
    z=o.add('Z',T+Q(1,2)+D,parents,late=True,bridge=True)
    assert z==207
    sliders=[]
    def split(parent,v,b,label):
        shadow=copy.copy(o)
        for name in ('t','past','R','names','w','warn'):
            setattr(shadow,name,getattr(o,name).copy())
        for _ in range(3):
            shadow.add(label,T+b,[parent],late=True,bridge=True)
        assert not shadow.warn
        us=[o.add(label,T+v,[parent],late=True,bridge=True) for _ in range(3)]
        assert max((o.R[i]-shadow.R[i]).mag() for i in range(us[0])) < 25000*k.D
        for i in us:
            sliders.append(o.R[i])
            o.t[i]=T+b
            o.R[i]=zero
        return us
    us=split(z,U+J,U+B,'U')
    w=o.add('W',T+W+Y,us,late=True,bridge=True)
    rs=split(w,Q('.58')+S,Q('.58')+R,'R')
    y=o.add('Y',T+Q('.60')+A,rs,late=True,bridge=True)
    fs=split(y,Q('.63')+G,Q('.63')+F,'F')
    l=o.add('L',T+Q('.65')+L,fs,late=True,bridge=True)
    assert y==215 and l==219 and (Q('.02')+L-G).a>0
    assert (W+Y-U-J).a>0 and (Q('.02')+A-S).a>0
    for i,d in [(z,tube[0][29]),(w,tube[0][30]),(y,tube[0][31]+tube[0][34]),(l,tube[0][35])]:
        assert (o.R[i]+d).mag()<25000*k.D
    o.R.extend(sliders)
    o.names.extend(['slider']*9)
    o.check()
    assert all(o.R[i] is template.R[i] for i in (98,197))
    assert all(o.R[i].mag()<k.D for i in range(198,207) if i-198 not in sel)
    name,peak=o.peak()
    assert peak.mag()<25000*k.D
    return name,limits(peak,6),min(w.a for w in o.w),max(w.b for w in o.w)

def check():
    if not __debug__:raise SystemExit("Run without -O")
    ms=sorted(set(tables()))
    assert len(ms)==55
    result={'transported':transport(set(ms))}
    for method in ('taylor','integral'):
        tubes={}
        for i,p in enumerate(read(method)['profiles']):
            tube=[k.I(I(a).a,I(b).b) for a,b in p['tube']]
            assert len(tube)==41
            assert all(x.mag()<25000*k.D for x in tube[28:])
            for j in (23,26):
                assert tube[j].inside(0,12) and tube[j+1].mag()<k.D
            tubes[tuple(p['ns'])]=(i,tube)
        counts=Counter()
        rows={}
        lo,hi=k.D,0
        peak=Q(0)
        sigs=set()
        for m in ms:
            line=''
            for sel in combinations(range(9),3):
                edges=[m[i] for i in sel]
                mult=Counter(j for e in edges for j in e)
                if any(mult[j] for j in extra):
                    line+='-'
                    continue
                sigs.add(tuple(mult[j] for j in range(6)))
                code,tube=tubes[tuple(sorted(mult.values()))+(0,0)]
                name,force,a,b=replay(m,sel,(tube,None))
                lo,hi=min(lo,a),max(hi,b)
                peak=max(peak,*map(lambda x:abs(Q(x)),force))
                assert code==len(set.intersection(*map(set,edges)))
                line+=str(code)
                counts[code]+=1
            rows[''.join(str(m.count(e)) for e in pairs)]=line
        assert counts=={0:232,1:48,2:16} and len(sigs)==16
        assert 0<lo<=hi<k.D and peak<25000
        assert result.setdefault('cases',rows)==rows
        result[method]=dict(weights=limits(k.I(lo,hi),13),counts=dict(counts),peak_upper=limits(I(peak),6)[1])
    return result

if __name__=='__main__':print(json.dumps(check(),sort_keys=True,indent=2))
