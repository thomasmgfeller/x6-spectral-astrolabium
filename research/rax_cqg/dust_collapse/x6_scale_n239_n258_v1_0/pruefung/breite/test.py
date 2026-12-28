# SPDX-License-Identifier: Apache-2.0
"""N239–244. Intervalltest der Zeitwahl, erweiterte X6-Vorprüfung.
Grundgleichungen aus N199, N216 und N237. Python ab 3.10.
"""
from functools import lru_cache
from collections import Counter
from fractions import Fraction as Q
from dataclasses import dataclass
if not __debug__:
    raise RuntimeError("assert-Pruefungen muessen aktiviert sein.")
@dataclass(frozen=True)
class I:
    l:Q
    h:Q
    def __post_init__(self):
        assert self.l <= self.h
    def __add__(self,x):
        x=box(x)
        return I(self.l+x.l,self.h+x.h)
    __radd__=__add__
    def __neg__(self):
        return I(-self.h,-self.l)
    def __sub__(self,x):
        return self+-box(x)
    def __rsub__(self,x):
        return x+-self
    def __mul__(self,x):
        x=box(x)
        r=[i*j for i in (self.l,self.h) for j in (x.l,x.h)]
        return I(min(r),max(r))
    __rmul__=__mul__
    def __pow__(self,x):
        assert x == 2
        return self*self
    def rounded(self,n=12):
        assert round(self.l,n)==round(self.h,n)
        z=round(self.l*10**n)
        return ('-' if z<0 else '') + f'{abs(z)//10**n}.{abs(z)%10**n:0{n}d}'
def box(x):
    return x if isinstance(x,I) else I(Q(x),Q(x))
def near(x,b):
    return I(Q(x)-Q(b),Q(x)+Q(b))
def root(f,left,right,eps):
    lo,hi=Q(left),Q(right)
    assert box(f(lo)).h<0 and box(f(hi)).l>0
    while hi-lo>Q(eps):
        m=(lo+hi)/2
        z=box(f(m))
        if z.h<0: lo=m
        elif z.l>0: hi=m
        else:
            # f ist monoton. Teste beide Viertelpunkte direkt.
            l,r=(lo+m)/2,(hi+m)/2
            assert box(f(l)).h<0 and box(f(r)).l>0
            lo,hi=l,r
    return I(lo,hi)
A=Q(137,2)
L=Q(4096*137,1062)
x=Q(1,64); t=Q(1,4); a=Q(17,10); b=Q(18,10)
U=Q(45,2)
V=Q(37,2)-12*x-x*x
def W(y):
    return Q(73,2)+(y-x)**2-9*y**2+16*(2+y)**2
y=root(lambda z:9*z*W(z)-2*U-x*V,x,t,'1e-40')
H=A+2*((t-y)**2-9*(t-x)**2+16*t*t)
F0=V*(6+x)+W(y)*(y-x)-9*(t-x)*H
G0=-W(y)*(32-x+8*y)+(t-y)*H
def K(v):
    return A+(v-t)**2-18*(v-y)**2+32*(v-x)**2-16*v**2
def E(v,w):
    return A+(w-v)**2-9*(w-t)**2+32*(w-y)**2-16*(w-x)**2
def G(v,w):
    return G0-18*(v-y)*K(v)+32*(w-y)*E(v,w)
def F(v,w):
    return 2*F0+G0+2*(23*v-32*x+9*y)*K(v)-32*(y-x)*E(v,w)
v=near("1.13025358156932349256429537023698","1e-23")
w=near("1.65467793842674027029298210556638","4e-23")
# Rechteck-Existenz (Poincare-Miranda)
assert F(v.l,w).h<0<F(v.h,w).l
assert G(v,w.l).h<0<G(v,w.h).l
assert x<y.l<y.h<t<v.l<v.h<w.l<w.h<a<b
T=16*(v*K(v)-t*H)
Mq=A+2*(a-w)**2-18*(a-v)**2
Mr=A+(b-a)**2-18*(b-w)**2+32*(b-v)**2
for e in [U,V,W(y),H,K(v),E(v,w),Mq,Mr]:
    assert 0<box(e).l and box(e).h<L
print("y, T, Schranke M",y.rounded(),T.rounded(),box(L).rounded())
def D(d):
    return (d-b)**2-9*(d-a)**2+32*(d-w)**2-16*(d-v)**2
def validate(m,u,d):
    assert box(d).l>max(b,u.h)
    s=A+(d-u)**2+(m//2)*D(d)
    assert 0<s.l and s.h<L
    return s
# M_p = T/u und m = (M_p - A)*M_p^2 / T^2.
mcrit=I((L-A)*L**2/T.h**2, (L-A)*L**2/T.l**2)
assert 144 < mcrit.l < mcrit.h < 145
print('mcrit',mcrit.rounded())
ref=Q(11,2)
assert D(ref).l > 0 and 1 < D(4).l < D(4).h < 2
for m in range(4,147,2):
    n=61+13*m//2
    u=root(lambda z:z*(A+m*z*z)-T,1,ref,'1e-19')
    p=A+m*u**2
    s=A+(ref-u)**2+(m//2)*D(ref)
    if m>=18:
        assert s.l>L
    else:
        assert 0<s.l and s.h<L
    if m==146:
        assert p.l>L
        print('m=146 p unzulaessig', (p*(1/L)).rounded())
        break
    assert 0<p.l and p.h<L
    if m<=16:
        assert u.l>Q(7,2)
        fixed=ref
    else:
        assert u.h<Q(7,2)
        fixed=Q(4)
    s0=validate(m,u,fixed)
    d=I(*[max(Q(4),min(ref,2*z-Q(3,2))) for z in (u.l,u.h)])
    s1=validate(m,u,d)
    if m==6:
        Rp=-m*T+(ref-u)*s
        Rs=-s*((ref-u)+(m//2)*((ref-b)-9*(ref-a)+32*(ref-w)-16*(ref-v)))
        print('R_p,R_s,R_p2',Rp.rounded(),Rs.rounded(),(-m*T).rounded())
    if m==18:
        s54=validate(m,u,Q(54,10))
        z=root(lambda d:A+(d-u)**2+9*D(d)-L,'5.4','5.5','1e-18')
        print('18 d=5.4',s54.rounded(),(s54*(1/L)).rounded(),'d_crit',z.rounded())
    if m<=20 or m==144:
        print('m,N,u,w_p,w_s(ref),w_s(2-stufig),d(stetig),w_s(stetig)',m,n,*[j.rounded() for j in [u,p*(1/L),s*(1/L),s0*(1/L),d,s1*(1/L)]])
print('N241 | 71 gerade Breiten 4 bis 144, zwei alternative Zeitvorgaben')
# Alle ungeordneten Partitionsgrössen mit b >= 4, ein s über allen p und r.
@lru_cache(None)
def side(m):
    return root(lambda z:z*(A+m*z*z)-T,1,ref,'1e-19')

def parts(m, least=4):
    if not m:
        yield ()
    for k in range(least,m+1):
        for tail in parts(m-k,k):
            yield (k,)+tail

def single_s(g,d):
    assert box(d).l>max(side(k).h for k in g)
    return A+sum((d-side(k))**2 for k in g)+(sum(g)//2)*D(d)

groups=[g for m in range(4,19,2) for g in parts(m)]
assert len(groups)==46
for block in range(4,19):
    assert (A+block*side(block)**2).h<L
    if block>4:
        assert side(block).h<side(block-1).l
for d in [ref,Q('5.48'),Q('5.4')]:
    scores={g:single_s(g,d)*(1/L) for g in groups}
    assert all(e.l>0 and (e.h<1 or e.l>1) for e in scores.values())
    ok=[g for g,e in scores.items() if e.h<1]
    worst=max(scores,key=lambda g:scores[g].h)
    print('d',float(d),'zulässig',len(ok),'/46, Maximum bei',worst,scores[worst].rounded())
    if d==ref:
        assert ok==[g for g in groups if sum(g)<18] and len(ok)==30
    else:
        assert len(ok)==46
# Unabhängige Fehler in jeder q-, r- und s-Uhr, p bleibt auf seiner Wurzel.
eps=Q(1,1000)
def margin(i):
    # nach aussen gerichtete Anzeige der positiven Grenzen
    scale=10**10
    left=(i.l*scale)//1
    right=-((-i.h*scale)//1)
    assert left>=0
    return f"[{left//scale}.{left%scale:010d}, {right//scale}.{right%scale:010d}]"

qa=near(a,eps)
rb=near(b,eps)
def qr_masses(qa,rb):
    assert w.h<qa.l<qa.h<rb.l
    cq=A+2*(qa-w)**2-18*(qa-v)**2
    cr=A+(rb-qa)**2-18*(rb-w)**2+32*(rb-v)**2
    assert 0<cq.l and cq.h<L and 0<cr.l and cr.h<L
    return cq,cr
qr_masses(qa,rb)
for d0 in [ref,Q('5.48'),Q('5.4')]:
    dt=near(d0,eps)
    # halbe Ableitung der Paarklammer nach d, auch bei variablem q und r
    assert ((dt-rb)-9*(dt-qa)+32*(dt-w)-16*(dt-v)).l>0
    assert max(rb.h,side(4).h)<dt.l
    # w_s steigt mit q,d und fällt mit r. Die Extremwerte werden
    # an zwei gemeinsamen Ecken erreicht, auch bei individuellen Uhren.
    bands={}
    for g in groups:
        edge=[]
        for shift in [-eps,eps]:
            dd,aa,bb=d0+shift,a+shift,b-shift
            term=(dd-bb)**2-9*(dd-aa)**2+32*(dd-w)**2-16*(dd-v)**2
            edge.append((A+sum((dd-side(k))**2 for k in g)+(sum(g)//2)*term)*(1/L))
        bands[g]=I(edge[0].l,edge[-1].h)
        assert bands[g].l>0
        if d0==ref and sum(g)==18:
            assert bands[g].l>1
        else:
            assert bands[g].h<1
    print('±0.001 bei q,r,s, d=',float(d0),'w_s(18)',margin(bands[18,]),
          'garantiert zulässig',sum(e.h<1 for e in bands.values()),'/46')

# Rohdaten der vollständigen Ordnungen. Die sechs anderen Armkombinationen
# sind jeweils doppelt vorhanden. Die 59 Vergleichsorte sind keine Zielorte.
def original_y(i,j):
    Uij=Q(69,2)-2*(i+j)
    Vij=Q(73,2)-i*i-j*j-2*(i+j)*x-x*x
    def Wij(g):
        return Q(73,2)+(g-x)**2-9*g*g+8*((i+g-1)**2+(j+g-1)**2)
    return root(lambda g:9*g*Wij(g)-2*Uij-x*Vij,x,t,'1e-40')
others=[(5,2),(4,4),(4,1),(2,5),(2,2),(1,4)]
ys={k:original_y(*k) for k in others}

def full(groups,d,reject=False,detail=False):
    """Ein gemeinsames s, beliebig viele p mit Paaren über Blockgrenzen."""
    m=sum(groups)
    assert m%2==0 and all(k>=4 for k in groups)
    aq,br=a,b
    time=[]; above=[]; below=[]; tags=[]
    def bits(n):
        while n:
            l=n&(-n)
            yield l.bit_length()-1
            n^=l
    def add(tag,z,*parents):
        j=len(time)
        P=0
        for i in parents:
            assert i<j and time[i].h<box(z).l
            P|=(1<<i)|below[i]
        for i in bits(P):
            above[i]|=1<<j
        time.append(box(z)); tags.append(tag)
        below.append(P); above.append(0)
        return j
    c=add('C',Q(-5,4))
    for z in range(4):
        c=add('C',z,c)
    left=[c]; right=[c]
    for z in range(4,13):
        left.append(add('A',z,left[-1]))
        right.append(add('B',z,right[-1]))
    for (i,j),g in ys.items():
        for _ in range(2):
            add('g0',13+g,add('f0',13+x,add('e0',13,left[10-i],right[10-j])))
    assert len(time)==59
    es=[]; gs=[]
    for _ in range(m):
        e=add('e',13,left[7],right[7])
        g=add('g',13+y,add('f',13+x,e))
        es.append(e); gs.append(g)
    base=len(time)
    rs=[]
    for i in range(0,m,2):
        h=add('h',13+t,gs[i],gs[i+1])
        q=add('q',13+aq,*[add('l',13+w,add('k',13+v,h)) for _ in range(2)])
        rs.append(add('r',13+br,q))
    # Ein Versatz der e um eins verbindet benachbarte gerade Blöcke im Ring.
    es=es[1:]+es[:1]
    ps=[]
    offset=0
    for k in groups:
        ps.append(add('p',13+side(k),*es[offset:offset+k]))
        offset+=k
    final=add('s',13+d,*ps,*rs)
    assert len(time)==60+13*m//2+len(groups)
    R=[box(0) for _ in time]
    M={}; layers=Counter()
    for j in range(len(time)):
        S=box(A)
        values=[]
        for i in bits(below[j]):
            n=(above[i]&below[j]).bit_count()
            if n>=4:
                continue
            if j>=base:
                assert i>=59  # kein neuer Beitrag an den 59 anderen Orten
                if tags[j] in ('q','r') or tags[j].startswith('s'):
                    assert i>=base   # Schutz aller e, f, g
            if j==final:
                layers[n,tags[i]]+=1
            coef=(1,-9,16,-8)[n]
            gap=time[j]-time[i]
            S+=coef*gap**2
            values.append((i,coef*gap))
        M[j]=S
        if j==final and reject:
            assert j==len(time)-1 and S.l>L
            continue
        scale=box(L/8) if j<4 else S
        assert scale.l>0 and scale.h<L
        for i,flow in values:
            R[i]+=flow*scale
            R[j]-=flow*scale
    residual=sum(R)
    assert residual.l<=0<=residual.h
    target=range(59,base)
    for i in target:
        assert R[i].l<=0<=R[i].h and R[i].h-R[i].l<Q('1e-13')
    if m==6:
        assert sum(R[i].l>0 or R[i].h<0 for i in range(base,len(time)))==23
        assert 19446<sum(R[:base]).l<sum(R[:base]).h<19447
        sx=sum(R[i] for i in range(len(time)) if i<base or tags[i] in ('h','k'))
        assert -30709<sx.l<sx.h<-30708
    diff=M[final]-single_s(groups,d)
    assert diff.l<=0<=diff.h and diff.h-diff.l<Q('1e-10')
    exp={(0,'p'):len(groups),(0,'r'):m//2,(1,'q'):m//2,(2,'l'):m,(3,'k'):m}
    assert dict(layers)==exp
    print('Vollordnung',m,'Zweige,',len(time),'Orte inkl. Vorschlag, d',
          box(d).rounded(9),'Zielnullen',3*m,'geschützt 59',
          'STOP' if reject else 'OK','w_letzte Spalte',(M[final]*(1/L)).rounded(9))
    if detail:
        print('  Aktive Schichten am letzten Zeugen',sorted(layers.items()))
        for tag in ('h','k','l','q','r','p','s'):
            i=tags.index(tag)
            print('  ',tag,'M, w, R:', M[i].rounded(7),(M[i]*(1/L)).rounded(9),R[i].rounded(6))

for n_br,clk in [(6,'5.5'),(18,'5.5'),(18,'5.48'),(18,'5.4'),(144,'4')]:
    full((n_br,),Q(clk),n_br==18 and clk=='5.5',n_br in (6,144))

# N242–244. Keine feste Endzeit. Eine Regel für vollständige Elternangebote.
def term(d,aa,bb):
    return (d-bb)**2-9*(d-aa)**2+32*(d-w)**2-16*(d-v)**2

def half_slope(d,aa,bb):
    return d-bb-9*(d-aa)+32*(d-w)-16*(d-v)

def center(mass, earliest, err=0):
    # Lokale Mitte des grössten offenen Sollzeitintervalls bei festem err.
    # Die hier getesteten oberen Wurzeln liegen unter 12.
    low=box(earliest)
    if mass(low).h<0:
        low=root(mass,low.h,12,'1e-18')
    else:
        assert mass(low).l>0
    high=root(lambda d:mass(d)-L,box(earliest).h,12,'1e-18')
    assert low.h+2*err<high.l
    d=(low+high)*Q(1,2)
    assert d.l-err>box(earliest).h
    assert mass(d-err).l>0 and mass(d+err).h<L
    return d

# Eindeutige steigende Seite für alle 46 Angebote.
assert half_slope(side(18),qa,rb).l>0
for g in groups:
    u0=side(g[0])
    def mass(d):
        return A+sum((d-side(k))**2 for k in g)+(sum(g)//2)*D(d)
    assert mass(u0).h<L
    d=center(mass,u0,eps)
    if g in [(4,),(6,),(18,),(6,6,6)]:
        print('N242 Mittelpunkt',g,'d',d.rounded(9),'M',mass(d).rounded(8))
print('N242 | 46 Mittelpunkte, Sollwerte q,r, d-Fehler bis 0.001')

# N243. Globale Breite mit beliebig vielen vorbereiteten Zwölfergruppen.
u12=side(12)
assert b+eps<u12.l<u12.h<Q('3.85')
def per12(d,ea=0,eb=0):
    return (d-u12)**2+6*term(d,a+ea,b+eb)

assert half_slope(u12,qa,rb).l>0
assert per12(Q('3.85'),eps,-eps).h<0<per12(4,-eps,eps).l
dstar=root(per12,Q('3.85'),4,'1e-18')
print('N243 | universelles d bei gleichen exakten Meldezeiten',
      dstar.rounded(),'w',box(A/L).rounded())
slope_at_star=dstar-u12+6*half_slope(dstar,a,b)
print('N243 | R_s je Zwölferblock',(-A*slope_at_star).rounded(8))
full((12,)*3,dstar,detail=True)
for C in (1,10,100,1000,10000):
    def mass(d):
        return A+C*per12(d)
    d=center(mass,u12)
    print('N243 | C',C,'Mitte',d.rounded(9),'M',mass(d).rounded(8))

# N244. Gleichartige Blöcke. Tiefste Lage des Scheitels bei q-, r+.
# Halbe Ableitung von F ergibt 49d - (u+6(b-9a+32w-16v)).
vertex=(u12+6*(rb-9*qa+32*w-16*v))*Q(1,49)
assert rb.h<vertex.l<vertex.h<u12.l
assert Q('3.85')-2*eps>u12.h
assert (A+2181*per12(Q('3.85'),eps,-eps)).h<0
print('N244 | Einhüllung der Scheitelzeit',margin(vertex))
def boundary(C,eleft,eright):
    def mass(d,shift):
        return A+C*per12(d,shift,-shift)
    high=root(lambda d:mass(d,eright)-L,Q('3.85'),5,'1e-18')
    low=root(lambda d:mass(d,eleft),Q('3.85'),5,'1e-18')
    width=high-low
    gap=mass(high-2*eps,eleft)
    assert (width.l>2*eps and gap.l>0) or (width.h<2*eps and gap.h<0)
    print('C',C,'Zweige',12*C,'untere Grenze',low.rounded(),
          'obere Grenze',high.rounded(),'Breite',width.rounded(),
          'M_unten(U-2eps)',gap.rounded(7))
    if width.l>2*eps:
        d=(low+high)*Q(1,2)
        assert mass(d-eps,eleft).l>0 and mass(d+eps,eright).h<L
        return True
    return False

for name,left,right,cmax in [('blind',-eps,eps,681),
                            ('abgelesen, ungünstigste Realisierung',-eps,-eps,2181),
                            ('q und r exakt',0,0,2183)]:
    print('N244 |',name)
    assert boundary(cmax,left,right)
    assert not boundary(cmax+1,left,right)
# Realisierte heterogene Uhren am Grenzfall 2181:
# 3C Paare mit frühen q und späten r, 3C mit späten q und frühen r.
C=2181
def mixed(d):
    return A+Q(C,2)*(per12(d,eps,-eps)+per12(d,-eps,eps))
choice=center(mixed,u12,eps)
print("N244 | heterogen, C 2181, d",choice.rounded(10),
      "M bei d±eps",mixed(choice-eps).rounded(6),mixed(choice+eps).rounded(6))
print('PASS')
