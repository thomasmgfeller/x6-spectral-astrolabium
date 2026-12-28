# SPDX-License-Identifier: Apache-2.0
"""N245–251. Zeitgitter aus N218, volle unreduzierte Spalten, alle Reaktionen."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from math import prod

if not __debug__:
    raise SystemExit("Bitte ohne -O starten")
E=10**40
A=137*E**2//2
F=4096*137*E**2
x=E//64
v=11302535815693234925642953702369783303949
w=16546779384267402702929821055663844881126
u=46956479011719660864534192950407365185382
T=u*(A+6*u*u)
assert 94286*E**3//100 < T-10**100 < T+10**100 < 943*E**3
assert w+10**16<1655*E//1000
print("N245 M2 immer < A. A/L =",Q(1062*A,F))
assert Q(1062*A,F)==Q(1062,8192)
assert A-27*(37*E//10)**2<0
print("N248 m, untere Schranke u und (m/2)(u-w)^2")
for m,c in enumerate([5261,4695,4323,4052,3840,3669,3525],2):
    z=c*E//1000
    assert z*(A+2*m*z*z)<94286*E**3//100
    test=Q(m*(c-1655)**2,10**6)
    assert test>26
    print(2*m,c/1000,float(test))
a=Q(137,2)
assert a+16*(3*a/8)-8*4*(26-a/16)==Q(-431,2)
print("N248 M3 unter Annahme M4>0 strikt kleiner als -215.5")

@lru_cache(None)
def gap(i,j):
    # Wie N238, hier Armabstände statt Armnummern.
    U=69*E**2//2-2*(i+j)*E**2
    V=73*E**2//2-(i*i+j*j)*E**2-2*(i+j)*E*x-x*x
    def f(g):
        W=73*E**2//2+(g-x)**2-9*g*g+8*(((i-1)*E+g)**2+((j-1)*E+g)**2)
        return 9*g*W-2*E*U-x*V
    lo,hi=x,E//4
    assert f(lo)<0<f(hi)
    while hi-lo>1:
        k=(lo+hi)//2
        if f(k)<0: lo=k
        else: hi=k
    return lo

def members(mask):
    while mask:
        low=mask & -mask
        yield low.bit_length()-1
        mask-=low

def fmt(n,d,prec=8):
    k=round(Q(n*10**prec,d))
    return ('-' if k<0 else '')+str(abs(k)//10**prec)+'.'+str(abs(k)%10**prec).zfill(prec)

def trial(name,depth,mode='tree',width=0,close=False,expect='',old=False,noise=False):
    # depth zählt Zeugenebenen ohne optionalen Schlussort.
    print('\n',name)
    B=2**(depth-2) if mode=='merge' else 1
    leaves=2**(depth-1) if mode=='tree' else B*width
    m=6*leaves
    roles=[]; age=[]; past=[]; future=[]; inputs=[]
    def add(tag,t,*parents):
        j=len(age)
        mask=0
        for i in parents:
            assert t>age[i] and not (mask>>i)&1
            mask |= (1<<i) | past[i]
        for i in members(mask):
            future[i]|=1<<j
        age.append(t); past.append(mask); future.append(0)
        roles.append(tag); inputs.append(tuple(sorted(parents)))
        return j
    end=add('c',-57*E//4)
    for i in range(13,9,-1):
        end=add('c',-i*E,end)
    arms=[]
    for letter in 'AB':
        chain=[end]
        for i in range(1,10):
            chain.append(add(letter,(i-10)*E,chain[-1]))
        arms.append(chain)
    def branch(i,j,tag):
        e=add('e'+tag,0,arms[0][10-i],arms[1][10-j])
        f=add('f'+tag,x,e)
        return e,add('g'+tag,gap(i,j),f)
    for i,j in [(5,2),(4,4),(4,1),(2,5),(2,2),(1,4)]*2:
        branch(i,j,'_')
    assert len(age)==59
    eg=[branch(3,3,'') for _ in range(m)]
    base=len(age)
    a,b,d=(170,180,550) if old else (166,460,480)
    unit=E//100
    prev=[]
    for offset in range(0,m,6):
        rs=[]
        for j in range(offset,offset+6,2):
            h=add('h',E//4,eg[j][1],eg[j+1][1])
            q=add('q',a*unit,*[add('l',w,add('k',v,h)) for _ in range(2)])
            rs.append(add('r',b*unit,q))
        p=add('p',u,*(e for e,_ in eg[offset:offset+6]))
        prev.append(add('s1',d*unit,p,*rs))
    stock={i:Q(12) for i in prev}
    if mode=='tree':
        for lev in range(2,depth+1):
            t=600 if old else {2:490,3:1050,4:1060}[lev]
            prev=[add('s'+str(lev),t*unit,*prev[j:j+2]) for j in range(0,len(prev),2)]
    else:
        blocks=[prev[i:i+width] for i in range(0,len(prev),width)]
        for lev in range(2,depth+1):
            arity=2 if mode=='merge' and lev>=3 else 1
            assert len(blocks)%arity==0
            nxt=[]; uses=Counter()
            for first in range(0,len(blocks),arity):
                group=[]
                for k in range(width):
                    P=[block[i] for block in blocks[first:first+arity]
                       for i in range(width) if i!=k]
                    j=add('s'+str(lev),(480+10*(lev-1))*unit,*P)
                    stock[j]=sum(stock[i]/(width-1) for i in P)
                    if width==5: assert all(stock[i]%4==0 for i in P)
                    uses.update(P); group.append(j)
                nxt.append(group)
            assert uses==Counter({i:width-1 for block in blocks for i in block})
            blocks=nxt
            assert sum(stock[i] for block in blocks for i in block)==12*leaves
        assert len(blocks)==1
        if close:
            j=add('end',(480+10*depth)*unit,*blocks[0])
            stock[j]=sum(stock[i] for i in blocks[0])
            assert stock[j]==12*leaves
            print('Formale Eingänge',stock[j],'pro erster Kante',stock[prev[0]]/(width-1))
        if mode=='merge':
            assert len(age)==59+43*width*B-width+int(close)
    assert len(set(inputs[base:]))==len(inputs)-base-m//2  # die k-Paare
    witnesses=[p for tag,p in zip(roles,inputs) if tag.startswith('s') or tag=='end']
    assert len(set(witnesses))==len(witnesses)
    assert len(age)<=1100 and max(age)-min(age)<26*E
    R=[0]*len(age)
    action=0; baseline=0; by_role={}
    failures=set(); low=F; high=0; bands={}
    for j,tag in enumerate(roles):
        delta=0; terms=[]; layers=Counter()
        err=0
        for i in members(past[j]):
            n=(future[i]&past[j]).bit_count()
            if n>=4: continue
            c=(1,-9,16,-8)[n]
            if j>=base: assert i>=59
            if j>=base and tag not in ('h','k','l','p'): assert i>=base
            gap0=age[j]-age[i]
            delta+=c*gap0**2
            # Outward bounds on D from independent ±0.001 clock errors.
            def eps(label):
                return E//1000 if label in ('q','r','end') or label.startswith('s') else 0
            e=eps(tag)+eps(roles[i])
            assert gap0>e
            err+=abs(c)*e*(2*gap0+e)
            terms.append((i,c*gap0))
            layers[n,roles[i]]+=1
        M=A+delta
        W=F//8 if j<4 else 1062*M
        cost=(W-F//8)**2-2*W*(19*137*E**2+1062*delta)
        if j>=4: assert cost==(F//8)**2-W*W
        if tag.startswith('s') or tag=='end':
            row=(M,sorted(layers.items()))
            assert by_role.setdefault(tag,row)==row
        assert abs(M)<6000*E**2
        if W<=0 or W>=F:
            failures.add(tag)
            assert tag==expect and W < -F//100
            continue
        assert not failures
        assert W*10**12>F and (F-W)*10**12>F
        low=min(low,W); high=max(high,W)
        if noise:
            if err: err+=10**63  # 10^-17 auf M für die Grundzeiten
            assert W-1062*err>F//10**12 and W+1062*err<F-F//10**12
            if err:
                pair=(W-1062*err,W+1062*err)
                assert bands.setdefault(tag,pair)==pair
        if j<base: baseline+=cost
        action+=cost
        for i,cg in terms:
            R[i]+=cg*W; R[j]-=cg*W
    assert failures==({expect} if expect else set())
    den=1062*E**3
    assert sum(R)==0
    assert max(abs(q) for q in R[59:base])*10**30<den
    assert roles[8]=='A' and age[8]==-6*E and R[8]==R[17]
    assert fmt(R[8]+m*1080*den,den)=='-11661.75974560'
    print('R_A4',fmt(R[8],den),'Achsenabschnitt',fmt(R[8]+m*1080*den,den))
    print('N inkl. Vorschläge',len(age),'Zielnullen',3*m,'Alt unverändert',59,
          'STOP-Zahl',roles.count(expect))
    print('S bis Ausgang, S akzeptiert, Differenz',*(fmt(k*1024,F*F) for k in (baseline,action,action-baseline)))
    print('Akzeptiert: w min/max',fmt(low,F),fmt(high,F),'max |R|',fmt(max(map(abs,R)),den))
    for tag,(M,counts) in by_role.items():
        print(tag,'M',fmt(M,E**2),'w',fmt(1062*M,F),'Schichten',counts)
        if tag==expect: print('STOP, gesamte letzte Schicht abgewiesen')
    for tag in sorted(set(roles[base:])-failures):
        vals={R[i] for i in range(base,len(age)) if roles[i]==tag}
        assert len(vals)==1
        print(tag,'x',roles.count(tag),'R',fmt(vals.pop(),den))
    if noise:
        for tag,(l,r) in bands.items():
            print('±0.001',tag,'w * 10^6 eingeschlossen',l*10**6//F,-(-r*10**6//F))
    if mode=='tree' and depth==3:
        assert len(age)==226 and fmt(by_role['s3'][0],E**2)=='299.31461038'
    if mode=='merge':
        assert by_role['s3'][0]==A+E**2*(6602-6850 if width==5 else 10)//100
        assert by_role['s4'][0]==A+E**2*(6346-6850 if width==5 else 10)//100
        assert by_role['end'][0]==A+width*E**2//100

trial('N245 Referenz',2,old=True,expect='s2')
trial('N246 Baum',3,noise=True)
trial('N247 Baum mit vierter Ebene',4,expect='s4')
trial('N249 drei je Ebene',3,'stack',3,expect='s3')
trial('N250 sechs je Ebene',4,'stack',6,noise=True)
for width in (6,5):
    trial('N251 Blockbreite '+str(width),4,'merge',width,close=True,noise=True)
print('PASS')
