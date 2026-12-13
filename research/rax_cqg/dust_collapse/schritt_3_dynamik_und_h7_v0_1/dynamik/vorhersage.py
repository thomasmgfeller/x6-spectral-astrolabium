"""Analytische Vorhersage im flachen, marginal gebundenen Staubinneren. Standardbibliothek."""
from decimal import Decimal as D, localcontext
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ONE = D(1)
ZERO = D(0)


def wurzel3(x):
    y = x.sqrt()
    for _ in range(20):
        y = (2*y+x/(y*y))/3
    return y


def produkt(p,q):
    ergebnis = [ZERO]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):
            ergebnis[i+j] += a*b
    return ergebnis


def integriere(p,z):
    return sum(a*z**(i+1)/(i+1) for i,a in enumerate(p))


def berechne(m,x=D(7)/16):
    with localcontext() as ctx:
        ctx.prec = 65
        r0,nu = D(10),D(256)
        tend = 5*D(5).sqrt()/3
        end = tend*x
        a = (2*m).sqrt()/2
        y = wurzel3(r0*r0.sqrt()-3*a*end)
        zmax = (r0.sqrt()-y)/a
        assert 0 < zmax < 2
        radius = [y*y,2*y*a,a*a]
        linse = [ZERO,ZERO,ZERO,ONE/2,-D(3)/16]
        integrand = produkt(radius,linse)
        lam = nu*m*integriere(integrand,zmax)
        var = [2-radius[0]/10,-radius[1]/10,-radius[2]/10]
        lam_alt = nu*m*integriere(produkt(integrand,var),zmax)
        ergebnisse = dict(T=end,R=y*y,eta=zmax,Lambda=lam,P=1-(-lam).exp(),
                           Lambda_alternativ=lam_alt,P_alternativ=1-(-lam_alt).exp())
        return {k:format(v,'.24f') for k,v in ergebnisse.items()}


def dokument():
    return {key:berechne(m) for key,m in [('1/4',D('.25')),('1',ONE),('4',D(4))]}


if __name__=='__main__':
    print(json.dumps(dokument(),sort_keys=True,ensure_ascii=False,indent=2))
