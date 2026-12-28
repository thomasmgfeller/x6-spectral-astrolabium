# SPDX-License-Identifier: Apache-2.0
"""N259–268. Intervallprüfung der lokalen Rollen und eines gemeinsamen Abschlusses."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from kern import Order,iv,band,Q,D,L,A,ell,mass,side
if not __debug__:raise SystemExit('Ohne Optimierung ausführen')
cap=25000*D
d=Q('4.8')
print('N259–261 siehe zudem Basis.txt und die unabhängige Gegenrechnung N289–293')
one=Order()
one.stem(6)
one.check()
assert len(one.t)==99
j=one.names.index('l')
gain=16*(d-ell)*mass(iv(d),6,2)
print('N262–264 örtliches ℓ ohne b',one.R[j].dec(),'pro b',gain.dec())
for degree in range(5):
    g=Order()
    for _ in range(degree+1):g.stem(6)
    for k in range(1,degree+1):
        z=g.finish([0,k],d)
        assert (L*g.w[z]-mass(iv(d),6,2)).zero()
    g.check()
    assert (g.R[j]-one.R[j]-degree*gain).zero()
    print('Grad',degree,'ℓ',g.R[j].dec(),'Spitze',g.peak()[0],g.peak()[1].dec())
    if degree<=2:
        assert g.peak()[1].mag()<22325*D
        assert set(g.names[i] for i,x in enumerate(g.R) if x.mag()>22324*D)=={'A6','B6'}
    else:assert g.R[j].a>cap

# Bei unveränderten q und r bleibt selbst die frühestmögliche direkte Brücke teuer.
from kern import half_slope
u=side(6)
assert half_slope(u,6,2).a>0 and mass(u,6,2).a>0
floor=one.R[j]+3*16*(u-ell)*mass(u,6,2)
assert floor.a>cap
print('N265 Untergrenze Grad drei bei festen Meldezeiten, gerundet',floor.dec())
# N266. Vier Schlussorte am selben Stamm schützen ihn vor der nächsten Spalte.
t=Q('4.71')
def collection(k,spread=0):
    g=Order()
    packets=[]
    for _ in range(k):
        g.stem(6)
        packet=[]
        for a in range(4):
            packet.append(g.finish([len(g.pins)-1],t+spread*(2*a-3)))
        packets.append(packet)
    depth=0
    while len(packets)>1:
        depth+=1
        assert len(packets)%2==0
        groups=[]
        for a,b in zip(packets[::2],packets[1::2]):
            parents=a+b
            row=[]
            for s in (range(4) if len(packets)>2 else [None]):
                dt=0 if s is None else spread*(2*s-3)
                z=g.add("join",t+Q(depth,10)+dt,parents,late=True,bridge=True)
                assert (g.w[z]*L-A-sum((g.t[z]-g.t[i])**2 for i in parents)).zero()
                row.append(z)
            groups.append(row)
        packets=groups
    g.check()
    assert len(g.t)==107*k-7 and len(g.targets)==18*k and len(g.held)==59*k
    assert all(i in g.past[z] for i in g.targets)
    assert all(i in g.past[z] for e in g.pins for i in e)
    assert g.peak()[1].mag()<cap and g.R[z].b<0
    if not spread:
        assert (g.R[z]+Q('54.864')).zero()
        assert g.peak()[1].inside('24199','24200')
    print('Staffel',k,len(g.t),len(g.targets),len(g.held),g.S.dec(8),g.peak()[1].dec(),g.t[z].dec(3),g.R[z].dec(6),'Versatz',spread)
print('N266–268 K N Ziele Alt S Spitze Zeit R_Ende')
for k in [2,4,8,16,32,64,128]:collection(k)
for k in [2,4,16]:collection(k,Q(1,1000))
assert t+Q(7,10)<Q('5.5')<t+Q(8,10)
# Intervallschranken auf den aggregierenden Stufen bei ±0,003
hi=Q('.106')
assert A+8*hi**2<69 and 12*hi*69<88
print('PASS N259–268')
