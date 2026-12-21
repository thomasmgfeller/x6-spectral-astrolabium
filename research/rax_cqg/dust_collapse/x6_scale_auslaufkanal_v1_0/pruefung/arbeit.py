# SPDX-License-Identifier: Apache-2.0
"""Exakte Belastungszeugen mit nach aussen gerundeten Dezimalgrenzen."""
import csv, json
from fractions import Fraction as F
from math import factorial

def g(x):
    return 35*x**4-84*x**5+70*x**6-20*x**7

def gp(x):
    return 140*x**3*(1-x)**3

def format_bound(x, upper=False, digits=15):
    n=10**digits
    m=-((-x*n)//1) if upper else (x*n)//1
    return ('-' if m<0 else '')+str(abs(m)//n)+'.'+str(abs(m)%n).zfill(digits)

def bounds(lo,hi):
    assert lo<=hi
    return [format_bound(lo),format_bound(hi,True)]

def first(c):
    # Two opposite impulses, inside the free region throughout. Then one brake.
    A=F(3,100)
    P=F(1,8)
    assert 2*A+P==F(37,200)<F(1,2)
    y=c+16*A
    assert 0<c<y<F(1,2)
    z=gp(F(1,2))*y
    assert F(21,20)<z<F(132,125)
    result=-z*P+(4+z*z/8)*P**2
    # Independent post-impulse energy, before the wall can act.
    h=g(F(1,2))
    direct=((16*(1-h)*P)**2+(16*h*P)**2)/32+2*(1-z*P/4)**2-2
    assert result==direct and -P+z*P**2/4<0
    return result

def repeat():
    a,b=F(21,40),F(9,16)
    h,H=g(a),g(b)
    t=8*(b-a)
    assert t==F(3,10) and 0<h<H<1
    # sin,cos by two adjacent alternating Taylor sums, exact remainders enclosed.
    def sums(index):
        partial=sum((-1)**j*t**(2*j+index)/factorial(2*j+index) for j in range(8))
        return partial,partial+t**(16+index)/factorial(16+index)
    sl,su=sums(1)
    cl,cu=sums(0)
    assert 0<sl<su<1 and 0<cl<cu<1
    def work(sin,cos):
        dr=h*gp(b)*sin/128
        assert 0<dr<4
        return (h*h+H*H-2*h*H*cos)/32-dr+dr*dr/8
    lo,hi=work(su,cu),work(sl,cl)
    rough=work(t-t**3/6,1-t*t/2)
    assert F('-0.001488')<lo<hi<rough<-F(37,25000)
    assert 4*(b-a)==F(3,20)
    return dict(h=str(h),H=str(H),H_prim=str(gp(b)),sin=bounds(sl,su),
                cos=bounds(cl,cu),Arbeit=bounds(lo,hi),
                kurze_Obergrenze=str(rough),Entnahme_groesser_als='37/25000')

def run(old):
    prev=old/'daten'
    data=list(csv.DictReader((prev/'Faelle.csv').read_text().splitlines(),delimiter=';'))
    assert len(data)==832 and len({(r['Box'],r['X'],r['eta1'],r['eta2']) for r in data})==832
    rank=json.loads((prev/'Rang.json').read_bytes())
    lim=json.loads((prev/'Grenzen.json').read_bytes())
    for key in ('Erstes_Fenster','Zweites_Fenster'):
        r=rank[key]
        assert r['Rang']==6 and 0<F(r['Det_Betrag'][0])<=F(r['Det_Betrag'][1])
    cmin,cmax=map(F,lim['C'])
    assert -F(9,40)<cmin<cmax<0
    lines=['Box;X;eta1;eta2;W1_min;W1_max;E_aus1_min;E_aus1_max']
    low=[]; high=[]
    for r in data:
        a,b,C,D=[F(r[s]) for s in ['c1_min','c1_max','C_min','C_max']]
        assert 0<a<=b and cmin<=C<=D<=cmax and D+F(3,20)<F(1,2)
        l,u=first(b),first(a)
        assert l<=u<-F(1,16) and l>-2
        low.append(l);high.append(u)
        lines.append(';'.join([r[x] for x in ('Box','X','eta1','eta2')]+
                              bounds(l,u)+bounds(l+F(5,2),u+F(5,2))))
    assert F(lim['Grundenergie'])==F(392,25)
    out={}
    for label in ('Archiv','Arbeitsblock'):
        l,h=map(F,lim[label])
        assert 0<l<2<h
        out[label]=bounds(l+F(1,2),h+F(1,2))
    summary=dict(Faelle=len(data),Arbeit_erste_Entnahme=bounds(min(low),max(high)),
                 Wiederholte_Entnahme=repeat(),Ausgangsenergie_alle_zulaessigen_Folgen=out,
                 Grundenergie_3_Traeger=str(F(392,25)+3*F(5,2)),
                 Rang_pro_Fenster=6,Innere_Paare_pro_Traeger=3,Ortsachsen_pro_Traeger=1)
    return summary,('\n'.join(lines)+'\n').encode(),(cmin,cmax)
