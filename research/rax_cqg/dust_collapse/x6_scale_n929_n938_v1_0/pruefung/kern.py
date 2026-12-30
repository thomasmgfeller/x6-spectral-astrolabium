#!/usr/bin/env python3
"""Gegenproben zur eingereichten Prognose, keine Ausführung oder Freigabe der N-Serie.
Aufruf: python3 -IBS X6_Artefaktcheck_N259_N298.py  (Python ab 3.10)
Keine Fremdpakete, kein Netzwerk. Neue Implementierung nach den Gleichungen aus
https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/d72eebe01bd50fbb79142d223e7d2dae348dea12/research/rax_cqg/dust_collapse/x6_scale_n239_n258_v1_0/pruefung
Zentrum und Vorzeichentest wie N239. Reaktionsnorm wie N255, Zeiten relativ zu 13.
Zusatzhypothese im Pfadversuch: vier fixe Gewichte JE Kopie, vorgegebene Kontakte,
wiederverwendbare p/r, kein Ressourcenverbrauch und keine Ausfalltoleranz unterstellt.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, prod, log2

if not __debug__:
    raise SystemExit("Ohne -O oder -OO ausführen.")
D = 10**52

class I:
    """Abgeschlossene Intervalle auf dem Raster 10^-52. Rundung immer nach aussen."""
    __slots__ = ('a','b')
    def __init__(self,a,b):
        assert type(a)==type(b)==int and a<=b
        self.a,self.b=a,b
    def __add__(self,y):
        y=iv(y)
        return I(self.a+y.a,self.b+y.b)
    __radd__=__add__
    def __neg__(self):
        return I(-self.b,-self.a)
    def __sub__(self,y):
        return self+(-iv(y))
    def __rsub__(self,y):
        return iv(y)+(-self)
    def __mul__(self,y):
        y=iv(y)
        z=[s*t for s in (self.a,self.b) for t in (y.a,y.b)]
        return I(min(z)//D,-((-max(z))//D))
    __rmul__=__mul__
    def __pow__(self,n):
        assert n==2
        return self*self
    def __repr__(self):
        return f'[{Q(self.a,D)}, {Q(self.b,D)}]'
    def dec(self,digits=9):
        # Nur identische Rundungen beider Grenzen ausgeben.
        assert 0 <= digits <= 52
        scale=10**digits
        l,h=[round(Q(t*scale,D)) for t in (self.a,self.b)]
        assert l==h
        return ('-' if l<0 else '')+f'{abs(l)//scale}.{abs(l)%scale:0{digits}d}'
    def mag(self):
        return max(abs(self.a),abs(self.b))
    def inside(self,left,right):
        return Q(left)*D<self.a and self.b<Q(right)*D
    def zero(self):
        return self.a<=0<=self.b

def iv(v):
    if isinstance(v,I):
        return v
    assert not isinstance(v,float)
    p=Q(v)*D
    return I(p//1,-((-p)//1))

def band(v,r):
    return I(iv(Q(v)-Q(r)).a,iv(Q(v)+Q(r)).b)

def root(f,lo,hi,places=17):
    # Eine negative linke und positive rechte Grenze muss auch für die
    # ungewissen Parameter nachgewiesen sein. Es wird nie nach innen gerundet.
    a,b=iv(lo).a,iv(hi).b
    def g(n): return f(I(n,n))
    assert g(a).b<0 and g(b).a>0
    while b-a>10**(52-places):
        m=(a+b)//2
        z=g(m)
        if z.b<0: a=m
        elif z.a>0: b=m
        else:
            a,b=(a+m)//2,(m+b)//2
            assert g(a).b<0 and g(b).a>0
    assert g(a).b<0 and g(b).a>0
    return I(a,b)

A=Q(137,2)
L=Q(4096*137,1062)
x=Q(1,64)
h=Q(1,4)
q=Q(17,10)
r=Q(18,10)
eps=Q(1,1000)
C=(1,-9,16,-8)

@lru_cache(None)
def branch(i,j):
    # i und j sind Zeitabstände zu den Armenden der e-Eltern.
    u=Q(69,2)-2*(i+j)
    v=Q(73,2)-i*i-j*j-2*x*(i+j)-x*x
    def mass(t):
        return Q(73,2)+(t-x)**2-9*t**2+8*((t+i-1)**2+(t+j-1)**2)
    assert i+j>=3 and 16*(i+j-2)>2*x
    y=root(lambda t:9*t*mass(t)-2*u-x*v,x,h,39)
    return u,v,y,mass(y)

U,V,y,W=branch(3,3)
v=band("1.13025358156932349256429537023698","1e-23")
ell=band("1.65467793842674027029298210556638","4e-23")
H=A+2*((h-y)**2-9*(h-x)**2+16*h*h)

def K(z):
    return A+(z-h)**2-18*(z-y)**2+32*(z-x)**2-16*z**2

def faces(z,w):
    # Linearkombination vor Intervalleinschluss vereinfachen.
    E=A+(w-z)**2-9*(w-h)**2+32*(w-y)**2-16*(w-x)**2
    f0=V*(6+x)+(y-x)*W-9*(h-x)*H
    g0=-(32-x+8*y)*W+(h-y)*H
    return (2*f0+g0+2*(23*z-32*x+9*y)*K(z)-32*(y-x)*E,
            g0-18*(z-y)*K(z)+32*(w-y)*E)

# Satz von Poincaré-Miranda auf dem v,ell-Rechteck für (2 R_f+R_g,R_g).
assert faces(I(v.a,v.a),ell)[0].b<0<faces(I(v.b,v.b),ell)[0].a
assert faces(v,I(ell.a,ell.a))[1].b<0<faces(v,I(ell.b,ell.b))[1].a
T=16*(v*K(v)-h*H)
@lru_cache(None)
def side(m):
    # Strikt wachsende linke Seite, R_e=0 über die Seitenbedingung.
    return root(lambda t:t*(A+m*t**2)-T,1,6)

def B(t,qa=q,rb=r):
    return (t-rb)**2-9*(t-qa)**2+32*(t-ell)**2-16*(t-v)**2

def mass(t,m=18,copies=1,qa=q,rb=r):
    return A+copies*((t-side(m))**2+(m//2)*B(t,qa,rb))

def half_slope(t,m=18,copies=1):
    return copies*(t-side(m)+(m//2)*(t-r-9*(t-q)+32*(t-ell)-16*(t-v)))

def times():
    print("L =", L, iv(L).dec(12))
    assert 64*12*3==2304 and 64*(59+12*3+42)==8768
    assert half_slope(side(18)).a>0 and mass(side(18)).b<0
    lo=root(mass,'3.41',4)
    hi=root(lambda t:mass(t)-L,5,'5.5')
    mid=(lo+hi)*Q(1,2)
    print("18, ein p: D / U / Mitte",lo.dec(),hi.dec(),mid.dec())
    assert mid.inside('4.47392887','4.47392889')
    for d in ('5.50','5.48'):
        t=iv(d)
        wt=mass(t)*(1/L)
        print("18, ein p, d",d,"w_s",wt.dec(12))
        assert (wt.a>D if d=='5.50' else wt.inside(0,1))
    # Monotonie in q sowie d positiv, in r negativ.
    a,b,t=band(q,eps),band(r,eps),band("5.48",eps)
    assert (t-b).a>0 and (t-a).a>0
    assert (t-side(18)+9*(t-b-9*(t-a)+32*(t-ell)-16*(t-v))).a>0
    low,high=[mass(iv("5.48")+s,18,1,q+s,r-s)*(1/L) for s in (-eps,eps)]
    assert low.a>0 and iv("0.999").b<high.a<high.b<D
    print("18, Fehlerband w_s, gerundete Extrema",low.dec(),high.dec())
    rs=-mass(iv("5.48"))*half_slope(iv("5.48"))
    assert rs.b<-107000*D
    print("18, R_s bei 5.48",rs.dec(5))
    for d in ("5.50","5.46","4.00"):
        wt=mass(iv(d),12,2)*(1/L)
        print("2 x 12, gemeinsamer Abschluss, d",d,"w_b",wt.dec(12))
        assert (wt.inside(0,1) if d=="4.00" else wt.a>D)
    assert (mass(iv("5.48"),12,3)*(1/L)).a>D
    print("3 x 12, gemeinsamer Abschluss, d 5.48, w", (mass(iv('5.48'),12,3)*(1/L)).dec())
    assert L==Q(280576,531)

class Order:
    """Direkte Prüfung jeder Spalte. Für jeden Ort werden alle Vorfahren
    gespeichert. n zählt alle Zwischenorte, auch auf parallelen Wegen."""
    def __init__(self):
        self.t=[]; self.past=[]; self.R=[]; self.names=[]; self.w=[]
        self.targets=[]; self.held=[]; self.anchors=[]; self.base=[]
        self.pins=[]; self.warn=[]; self.S=iv(0)
        self.old_ids=set(); self.target_ids=set()
    def add(self,name,time,parents=(),fixed=False,late=False,bridge=False):
        time=iv(time)
        j=len(self.t)
        pred=set(parents)
        assert len(pred)==len(parents)
        assert all(0<=i<j and self.t[i].b<time.a for i in pred)
        anc=pred.union(*(self.past[i] for i in pred))
        n=dict.fromkeys(anc,0)
        for k in anc:
            for i in self.past[k]: n[i]+=1
        massj=iv(A)
        local=[]
        for i,count in n.items():
            if count>=4: continue
            if late: assert i not in self.old_ids
            if bridge: assert i not in self.target_ids
            dt=time-self.t[i]
            massj=massj+C[count]*dt**2
            local.append((i,C[count]*dt))
        coeff=iv(L/8) if fixed else massj
        weight=coeff*(1/L)
        if not weight.inside(0,1):
            self.warn.append((j,name,weight))
        Sj=1024*(weight-Q(1,8))**2-weight*(19+Q(1062,137)*(massj-A))*Q(1,2)
        if not fixed:
            assert (Sj-(16-1024*weight**2)).zero()
        self.S=self.S+Sj
        self.t.append(time); self.past.append(anc); self.w.append(weight)
        self.R.append(iv(0)); self.names.append(name)
        for i,z in local:
            flow=coeff*z
            self.R[i]=self.R[i]+flow
            self.R[j]=self.R[j]-flow
        return j
    def stem(self,m,shift=0,jitter=0):
        assert m>=4 and m%2==0
        add=self.add
        begin=len(self.t)
        last=()
        for i,t0 in enumerate([Q(-57,4),-13,-12,-11,-10]):
            last=(add('C'+str(i),t0,last,fixed=(i<4)),)
        arms={}
        for letter in ('A','B'):
            arm=[last[0]]
            for k in range(1,10):
                arm.append(add(letter+str(k),k-10,[arm[-1]]))
            arms[letter]=arm
        self.anchors.append((arms['A'][4],arms['A'][7]))
        def triple(i,j,tag,dt):
            e=add('e'+tag,dt,[arms['A'][10-i],arms['B'][10-j]])
            f=add('f'+tag,x,[e])
            g=add('g'+tag,branch(i,j)[2],[f])
            return e,f,g
        for ij in [(5,2),(4,4),(4,1),(2,5),(2,2),(1,4)]*2:
            triple(*ij,'0',0)
        assert len(self.t)==begin+59
        self.held.extend(range(begin,begin+59))
        self.old_ids.update(range(begin,begin+59))
        trg=[triple(3,3,'',shift if k==0 else 0) for k in range(m)]
        self.targets.extend(k for triple0 in trg for k in triple0)
        self.target_ids.update(k for t3 in trg for k in t3)
        self.base.extend(self.R[begin:begin+59])
        rlist=[]
        for a,b in zip(trg[::2],trg[1::2]):
            u=add('h',h,[a[2],b[2]],late=True)
            ls=[]
            for _ in range(2):
                k=add('k',v,[u],late=True)
                ls.append(add('l',ell,[k],late=True))
            qi=add('q',band(q,jitter),ls,late=True)
            rlist.append(add('r',band(r,jitter),[qi],late=True))
        p=add('p',side(m),[z[0] for z in trg],late=True)
        self.pins.append([p]+rlist)
        assert len(self.t)-begin==60+13*m//2
    def finish(self,indices,d,jitter=0):
        parents=[i for k in indices for i in self.pins[k]]
        return self.add('b',band(d,jitter),parents,late=True,bridge=True)
    def check(self,zeroes=True):
        assert not self.warn,self.warn
        assert sum(self.R).zero()
        assert all(self.R[i] is z for i,z in zip(self.held,self.base,strict=True))
        if zeroes:
            assert all(self.R[i].zero() and self.R[i].mag()<D//10**13 for i in self.targets)
        # Diese Einschlüsse kontrollieren die Rechnung. Der exakte Existenzbeweis
        # nutzt den Vorzeichentest oben und die Abschirmung aller Abschlüsse.
    def peak(self,where=None):
        which=max(range(len(self.R)) if where is None else where,key=lambda i:self.R[i].mag())
        return self.names[which],self.R[which]

def separate():
    print("m  N  R_A4  R_A7  stärkster Vergleichsort  stärkster Ort insgesamt")
    for m in (4,6,8,10,12):
        net=Order()
        net.stem(m)
        net.finish([0],"5.50")
        net.check()
        i,j=net.anchors[0]
        role,val=net.peak(net.held)
        tag,tot=net.peak()
        print(m,len(net.t),net.R[i].dec(),net.R[j].dec(),role,val.dec(),tag,tot.dec())
        if m==6: assert tot.mag()<25000*D
        else: assert val.a>25000*D or val.b< -25000*D
    assert len(net.t)==139
    assert net.R[j].inside("45793.736513811","45793.736513813")
    assert 64*len(net.t)==8896 and 64*(59+36+42+1)==8832
    alt=Order()
    alt.stem(12,shift=eps)
    alt.finish([0],"5.50")
    alt.check(zeroes=False)
    delta=12*eps+32*eps**2
    assert (alt.R[i]-net.R[i]-delta).zero()
    assert (alt.R[i]-net.R[i]).inside(".01203199",".01203201")
    print("Änderung R_A4 bei e + 0.001",delta)
    trg18=Order()
    trg18.stem(18)
    b18=trg18.finish([0],"5.48")
    trg18.check()
    assert len(trg18.targets)==54 and len(trg18.t)==178
    assert (trg18.R[b18]+mass(iv("5.48"))*half_slope(iv("5.48"))).zero()
    assert trg18.R[b18].b< -107000*D
    # Nur zum Vergleich mit der reduzierten M-Formel, keine Ableitungen
    # einer verworfenen Spalte als zugelassene Ortsreaktionen interpretieren.
    bad=Order()
    for _ in range(2): bad.stem(12)
    b0=bad.finish([0,1],'5.46')
    assert len(bad.warn)==1 and bad.warn[0][0]==b0 and bad.w[b0].a>D
    assert (bad.w[b0]-mass(iv('5.46'),12,2)*(1/L)).zero()

def path(k,jitter):
    net=Order()
    for _ in range(k): net.stem(6,jitter=jitter)
    for i in range(k-1):
        slot=net.finish([i,i+1],"4.80",jitter)
        if jitter==0: assert (net.w[slot]-mass(iv("4.80"),6,2)*(1/L)).zero()
    net.check()
    assert len(net.t)==100*k-1 and len(net.targets)==18*k and len(net.held)==59*k
    role,z=net.peak()
    assert z.mag()<25000*D
    p=max(net.R[i].mag() for i in range(len(net.R)) if i not in net.old_ids)
    # Auf ganze Einheiten aufgerundete obere Grenzen, selbst im Fehlerband.
    if not jitter:
        print("Pfad",k,"Orte",len(net.t),"Ziele",len(net.targets),"Vergleich",len(net.held),
              "Maximum",role,z.dec(9),"Restbetrag höchstens",(p+D-1)//D,"S",net.S.dec(8))
        if k==3:
            print("b: Gewicht und Reaktion",net.w[-1].dec(12),net.R[-1].dec(9))
            print("Innere l-Reaktion", net.R[net.names.index("l",99)].dec())
    else:
        # Die breite Intervallauswertung des Brückenterms allein genügt
        # bereits für 25000. Zusätzlich enge Schranke durch Monotonie.
        t,qa,rb=band("4.8",eps),band(q,eps),band(r,eps)
        def slope(d,u,z):
            return 2*(d-side(6)+3*((d-z)-9*(d-u)+32*(d-ell)-16*(d-v)))
        assert slope(t,qa,rb).a>0 and (t-qa).a>0 and (t-rb).a>0
        assert mass(t,6,2,qa,rb).inside(0,L)
        # M und P steigen mit d sowie jeder q und fallen mit jeder r.
        d=iv("4.8")+eps
        upper=mass(d,6,2,q+eps,r-eps)*slope(d,q+eps,r-eps)
        assert upper.b<21611*D
        other=max(x.mag() for j,x in enumerate(net.R)
                  if j not in net.held and net.names[j]!='b')
        assert other<20146*D
        print("K=3, ±0.001 je q,r,b: |R_b| höchstens", (upper.b+D-1)//D,
              "übrige neue Orte höchstens",(other+D-1)//D,
              "unveränderte grösste Altreaktion",net.peak(net.held)[1].dec())
    return net

def star_control(reference):
    star=Order()
    for _ in range(4): star.stem(6)
    for j in (1,2,3): star.finish([0,j],"4.80")
    star.check()
    assert len(reference.t)==len(star.t)==399
    assert (reference.S.a,reference.S.b)==(star.S.a,star.S.b)
    role,peak=star.peak()
    assert role=="l" and peak.a>30000*D
    print("Stern 4: S",star.S.dec(8),"Spitze",role,peak.dec())
    # Bei identischen Spalten ist S additiv. Jedes weitere b über
    # denselben Stamm fügt am l-Ort denselben Beitrag hinzu.
    gain=16*(iv("4.8")-ell)*mass(iv("4.8"),6,2)
    assert (peak-reference.R[reference.names.index("l",99)]-gain).zero()
    print("Zuwachs an l pro weiterer Brücke",gain.dec())

def cycle_control():
    ring=Order()
    for _ in range(4): ring.stem(6)
    for j in range(4): ring.finish([j,(j+1)%4],"4.8")
    ring.check()
    assert len(ring.t)==400 and ring.peak()[1].mag()<25000*D
    print("Ring 4:",ring.peak()[0],ring.peak()[1].dec(9))

def controls():
    # Zusatzbedingung: jede der vier ausgehenden p/r-Verbindungen
    # je Brücke verbraucht mindestens eine ganze Einheit. Keine Teilung
    # einer Einheit auf zwei Kanten, keine Speicher und keine neuen Quellen.
    assert 2*(1+3)>6
    # Vier Deckungskanten ergeben drei Zwischenorte.
    assert A+sum(C[i]*(i+1)**2 for i in range(4))==Q("49.5")
    assert C[3]*((4-eps)**2-16)==64*eps-8*eps**2
    a=Q("343.25")
    eta=Q("0.002")
    f1=1-2*a*eta
    f2=1-3*a*eta
    assert abs(f1)<1<abs(f2)
    print("Euler, isoliert und gekoppelt",f1,f2)
    # Gleiche Verschiebung aller sechs Uhren innerhalb einer Ebene.
    # Nichtlineare 2-Ebenen-Hilfsiteration, feste äussere Ebenen.
    def flux(d): return 5*d*(A+5*d*d)
    u0,u1=eps,-eps
    for _ in range(4):
        d0,d1,d2=Q('0.1')+u0,Q('0.1')+u1-u0,Q('0.1')-u1
        assert all(d>0 and 0<A+5*d*d<L for d in (d0,d1,d2))
        u0,u1=u0+eta*(flux(d1)-flux(d0)),u1+eta*(flux(d2)-flux(d1))
    assert u0==-u1 and abs(u0)>eps
    print("Explizite Gegenprobe nach 4 Hilfsschritten, |u|",iv(abs(u0)).dec(12))
    total=prod(range(1,18,2))
    good=3*15*prod(range(1,12,2))-2*15**3
    assert good==461025 and Q(good,total)==Q(683,51051)
    print("Kontaktabhängigkeit bei 5.50 in Bit, gerundet",round(log2(total/good),6))
    for threshold in [3,4,6]:
        freq=[0,0,0]
        for k in range(7):
            freq[(k>=threshold)+(6-k>=threshold)]+=comb(6,k)
        print("Quorum",threshold,"Anzahl Muster mit 0, 1, 2 Ausgaben",freq)
        assert freq=={3:[0,44,20],4:[20,44,0],6:[62,2,0]}[threshold]
    # Störfall als neu aufgebaute Ordnung. Reines Gegenbeispiel zur Folgerung
    # aus Redundanz, keine Simulation des in der Vorlage undefinierten Netzes.
    for n in (4,2):
        g=Order()
        origin=g.add("u",0)
        wires=[g.add("x",3,[origin]) for _ in range(n)]
        j=g.add("v",6,wires)
        expected=A+9*n+(16*36 if n==2 else 0)
        assert (g.w[j]*L-expected).zero()
        assert (len(g.warn)==1 and g.w[j].a>D) if n==2 else not g.warn
        print("Parallelträger",n,"M_v",expected)

if __name__=='__main__':
    times()
    separate()
    for size in (2,3,4,8,16,32,64,128):
        result=path(size,0)
        if size==4: star_control(result)
    path(3,eps)
    cycle_control()
    controls()
    print("Gegenproben bestanden. Keine P3-Ausführung. P3 HOLD.")
