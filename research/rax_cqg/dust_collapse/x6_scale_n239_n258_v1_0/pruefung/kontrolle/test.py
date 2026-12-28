# SPDX-License-Identifier: Apache-2.0
"""N255–257. Grundgitter und Polynome aus N238, neue Ordnungen und Krümmung."""
from fractions import Fraction as Q
from functools import lru_cache

if not __debug__:
    raise SystemExit('Ohne -O starten')
# Alle Zeiten in Einheiten 1/E. Zentren des N218-Würfels.
E=2*10**40
x,t=E//64,E//4
v,w,u=[2*i for i in (11302535815693234925642953702369783303949,
                      16546779384267402702929821055663844881126,
                      46956479011719660864534192950407365185382)]

assert 942*E**3<u*(137*E**2//2+6*u*u)<943*E**3
assert 137*E**2//2+18*u*u<470*E**2

def root(f,lo,hi):
    assert f(lo)<0<f(hi)
    while hi-lo>1:
        k=(lo+hi)//2
        if f(k)<0:lo=k
        else:hi=k
    assert f(lo)<0<=f(hi)
    return lo

@lru_cache(None)
def gap(i,j):
    a,b=(10-i)*E,(10-j)*E
    U=69*E*E//2-2*E*(a+b)
    V=73*E*E//2-a*a-b*b-2*x*(a+b)-x*x
    def poly(y):
        W=73*E*E//2+(y-x)**2-9*y*y+8*((a+y-E)**2+(b+y-E)**2)
        return 9*y*W-2*E*U-x*V
    return root(poly,x,t)

@lru_cache(None)
def side(d):
    return u if d==6 else root(lambda k:k*(137*E*E+2*d*k*k)-u*(137*E*E+12*u*u),1*E,11*E//2)

F=4096*137*E**2
unit=E//100
def build(m,mode,d=550,width=0):
    # Elternlisten und ungekürzte Wirkung, ohne Import des Haupttests
    names=[]; T=[]; P=[]
    def put(role,clk,parents=()):
        p=list(parents)
        assert len(set(p))==len(p) and all(T[j]<clk for j in p)
        names.append(role); T.append(clk); P.append(p)
        return len(P)-1
    for i,a in enumerate((-57*E//4,-13*E,-12*E,-11*E,-10*E)):
        put('c',a,[i-1] if i else [])
    arms=[]
    for _ in range(2):
        arm=[4]
        for j in range(1,10):
            arm.append(put('A',(j-10)*E,[arm[-1]]))
        arms.append(arm)
    for a,b in [(7,7)]*m+[(5,8),(6,6),(6,9),(8,5),(8,8),(9,6)]*2:
        e=put('e',0,[arms[0][a],arms[1][b]])
        put('g',gap(a,b),[put('f',x,[e])])
    start=len(T)
    rs=[]
    alt=mode in ('tree','mix','stack')
    for i in range(0,m,2):
        parents=[25+3*i,28+3*i]
        if mode=='abc' and not i:
            a,b,c=[int(Q(z)*E) for z in ('0.15249364617969150544875337876383303',
                '0.18416055004432218944114888657563634','0.24114075753681517962566371004185119')]
            aa=[put('a',a,parents) for j in range(4)]
            bb=[put('b',b,[j]) for j in aa for k in range(4)]
            parents=[put('c1',c,[j]) for j in bb+[bb[0]]*6]
        h=put('h',t,parents)
        ends=[put('l',w,[put('k',v,[h])]) for _ in range(2)]
        q=put('q',(166 if alt else 170)*unit,ends)
        rs.append(put('r',(460 if alt else 180)*unit,[q]))
    size=m if mode in ('flat','abc') else 12 if mode=='ring' else 6
    if mode=='ring': # um 1 versetzte Seitenpartition
        rt=root(lambda z:(z-side(12))**2+6*((z-180*unit)**2-9*(z-170*unit)**2
                         +32*(z-w)**2-16*(z-v)**2),side(12),4*E)
        ps=[put('p',side(12),[23+3*((i+j+1)%m) for j in range(12)]) for i in range(0,m,12)]
        put('s1',rt,ps+rs)
    else:
        level=[]
        for i in range(0,m,size):
            p=put('p',side(size),[23+3*j for j in range(i,i+size)])
            level.append(put('s1',(480 if alt else d)*unit,[p]+rs[i//2:(i+size)//2]))
        if mode=='tree':
            for lev,time in enumerate([490,1050],2):
                level=[put('s'+str(lev),time*unit,level[j:j+2]) for j in range(0,len(level),2)]
        if mode in ('stack','mix'):
            for lev in range(2,5):
                n=width if lev==2 or mode=='stack' else 2*width
                level=[put('s'+str(lev),(470+10*lev)*unit,[k for j,k in enumerate(level[i:i+n]) if j%width!=r])
                       for i in range(0,len(level),n) for r in range(width)]
            if mode=='mix':put('end',520*unit,level)
    return names,T,P,start,arms[0][4]

def trial(key,m,mode,d=550,width=0):
    names,T,P,old,A4=build(m,mode,d,width)
    N=len(T)
    # Ganze transitive Hülle und Anzahl der strikten Zwischenorte
    H=[]; C=[]; aff=[[] for _ in T]
    for j,parents in enumerate(P):
        U=set(parents)
        for k in parents:U.update(H[k])
        H.append(U)
        n=dict.fromkeys(U,0)
        for k in U:
            for i in H[k]:n[i]+=1
        C.append({i:(1,-9,16,-8)[z] for i,z in n.items() if z<4})
        for i in [j,*C[-1]]:aff[i].append(j)
    def column(j):
        D=sum(c*(T[j]-T[i])**2 for i,c in C[j].items())
        M=137*E*E//2+D
        W=1062*M if j>=4 else F//8
        return W,(W-F//8)**2-2*W*(19*137*E**2+1062*D)
    values=[column(i) for i in range(N)]
    assert max(T)-min(T)<26*E and all(abs(z)*4096*137 < 600*1062*F for z,_ in values)
    bad=[j for j,(W,_) in enumerate(values) if not 0<W<F]
    assert bad==([N-1] if key=='18stop' else [])
    if bad:
        print(key,'N',N,'verworfen',names[-1],'w %.10f'%(values[-1][0]/F))
        return
    assert all(min(z,F-z)*10**9>F for z,_ in values)
    S=Q(1024*sum(y for _,y in values),F*F)
    # Normierte Ableitungen aus einem Polynom bis Grad 4
    def jets(indices,stop=N):
        which={j for i in indices for j in aff[i] if j<stop}
        def point(a):
            for i in indices:T[i]+=a*E*(indices[i] if isinstance(indices,dict) else 1)
            cost=sum(column(j)[1] for j in which)
            for i in indices:T[i]-=a*E*(indices[i] if isinstance(indices,dict) else 1)
            return cost
        c0,c1,c2,c3,c4=map(point,(-2,-1,0,1,2))
        norm=48*1062**2*E**4
        return Q(c0-8*c1+8*c3-c4,norm),Q(-c0+16*c1-30*c2+16*c3-c4,norm)
    R=[jets([i])[0] for i in range(N)]
    held=[i for i in range(old) if i<23 or i>=23+3*m]
    assert len(held)==59 and all(jets([i],old)[0]==R[i] for i in held)
    assert all(j<old for i in held for j in aff[i])
    assert sum(R)==0 and max(map(abs,R[23:23+3*m]))<Q(1,10**26)
    I=sum(R[:old])
    J=sum(R[i] for i in H[A4]|{A4})
    assert I>0>J
    # Zwei statische Richtungen im Zielraum
    print(key,'N',N,'S %.8f'%S,'Ziele',3*m,'Alt 59','I %.5f J %.5f'%(I,J),'A4 %.8f'%R[A4])
    a=23 if mode!='abc' else 29
    h1=jets({a:6,a+2:-1})[1]
    h2=jets([a+1])[1]
    assert h1>7000 and h2< -2200
    if key=="Netz":
        sel=[i for i,z in enumerate(names) if z=="s3"]
        for direction,target in [(dict.fromkeys(sel,1),Q("-686.5")),({sel[0]:1,sel[1]:-1},Q("-686.02"))]:
            r,h=jets(direction)
            assert r==0 and h==sum(v*v for v in direction.values())*target
            print("s3 Krümmung pro Normquadrat",target)
    print('H(6e-g), H(f) %.6f %.6f'%(h1,h2))
    for tag in sorted(set(names[old:])):
        rr=[R[j] for j in range(old,N) if names[j]==tag]
        print('R',tag,len(rr),'%.8f %.8f'%(min(rr),max(rr)))
    return R[A4]+1080*m
trials=[('Basis',6,'flat'),('18stop',18,'flat'),('18neu',18,'flat',548),('144',144,'flat',400),
        ('Ring',36,'ring'),('Baum',24,'tree'),('Netz',36,'stack',480,6),
        ('Paket6',144,'mix',480,6),('Paket5',120,'mix',480,5),('Nachricht',6,'abc')]
constants=[trial(*a) for a in trials]
assert len(set(constants)-{None})==1

# N244 unabhängig mit quadratischer Lösungsformel. floor(sqrt) im Zeitgitter.
from math import isqrt
def limit(C,sign,upper):
    a=170*unit+sign*E//1000
    b=180*unit-sign*E//1000
    terms=[(1,side(12)),(6,b),(-54,a),(192,w),(-96,v)]
    j=sum(c*t for c,t in terms)
    k=sum(c*t*t for c,t in terms)+Q(137*E**2//2-(Q(F,1062) if upper else 0),C)
    assert sum(c for c,_ in terms)==49
    return (j+isqrt(int(j*j-49*k)))//49
for lo,hi,C in [(-1,1,681),(-1,-1,2181),(0,0,2183)]:
    for n in (C,C+1):
        gap2=limit(n,hi,True)-limit(n,lo,False)-E//500
        assert (gap2 if n==C else -gap2)>E//10**8
        print('N244',n,'Reserve %.12f'%(gap2/E))
print('PASS')
