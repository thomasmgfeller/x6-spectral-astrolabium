"""Exact local root and order checks for exploratory candidates outside the clock neighbourhood."""
from fractions import Fraction as Q
from types import SimpleNamespace
import json
from ordnung import PAIR, ROOT, mixed_order
from pruefen import interval
from quellen.brueche import I, inverse_seed
from quellen.modell import FREE, POS, ZERO

def rows(y, w, edges, prep):
    n = len(prep.clocks) + len(prep.weights)
    ci = {i:p for p,i in enumerate(prep.clocks)}
    wi = {i:p for p,i in enumerate(prep.weights)}
    f = [I(19) for _ in prep.weights] + [I() for _ in prep.clocks]
    jac = [[I() for _ in range(n)] for _ in range(n)]
    for (a,b), k in edges.items():
        dt = y[b]-y[a]
        if b in wi:
            row = wi[b]
            f[row] += k*dt*dt
            for i,sign in ((a,-1),(b,1)):
                if i in ci:
                    jac[row][ci[i]] += 2*sign*k*dt
        for site,sign in ((a,1),(b,-1)):
            if site not in ci:
                continue
            row = len(prep.weights)+ci[site]
            f[row] += sign*k*w[b]*dt
            for i,d in ((a,-1),(b,1)):
                if i in ci:
                    jac[row][ci[i]] += sign*d*k*w[b]
            if b in wi:
                jac[row][len(prep.clocks)+wi[b]] += sign*k*dt
    return f,jac

def dot(row, column):
    return sum((a*column[j] for j,a in row), I())

def check_derivatives(y, w, edges, prep):
    """At the rational midpoint check every analytic partial from site-wise residuals."""
    ym, wm = [v.mid() for v in y], [v.mid() for v in w]
    _, jac = rows([I(t) for t in ym], [I(v) for v in wm], edges, prep)
    def residual(t, mass):
        d = [Q(19)]*len(t)
        g = [Q(0)]*len(t)
        for (i,j),k in edges.items():
            diff = t[j]-t[i]
            d[j] += k*diff**2
            flow = k*mass[j]*diff
            g[i] += flow
            g[j] -= flow
        return [d[i] for i in prep.weights]+[g[i] for i in prep.clocks]
    h = Q(1,1024)
    coordinates = [(ym,i) for i in prep.clocks]+[(wm,i) for i in prep.weights]
    for col,(field,i) in enumerate(coordinates):
        field[i] += h
        plus = residual(ym,wm)
        field[i] -= 2*h
        minus = residual(ym,wm)
        field[i] += h
        for row,(a,b) in enumerate(zip(plus,minus,strict=True)):
            assert jac[row][col].l == (a-b)/(2*h) == jac[row][col].h
def certify(case):
    side,past,gate=case['Zweig'],case['P'],case['Rand']
    family=[frozenset(p) for p in past]
    order,edges=mixed_order(family,set(range(gate,11)))
    new=tuple(range(23,23+len(family)))
    prep=SimpleNamespace(clocks=(*FREE,*new),weights=(*POS,*new))
    def fields(z):
        y,w=([I(*v) for v in PAIR[side][key]]+[I()]*(1+len(new))
             for key in ("clock_box","weight_box"))
        for i,v in zip(prep.clocks,z[:len(prep.clocks)],strict=True): y[i]=v
        for i,v in zip(prep.weights,z[len(prep.clocks):],strict=True): w[i]=v
        return y,w
    centre=[I(v) for v in case['Startpunkt']]
    radii=[Q(1,10**7)]*len(prep.clocks)+[Q(1,10**10)]*len(prep.weights)
    check_derivatives(*fields(centre),edges,prep)
    f,jm=rows(*fields(centre),edges,prep)
    domain=[v+I(-r,r) for v,r in zip(centre,radii)]
    _,jb=rows(*fields(domain),edges,prep)
    A=inverse_seed(jm)
    norms=[];images=[]
    for i,row in enumerate(A):
        q=sum((I(int(j==i))-dot(row,col)).mag()*radii[j] for j,col in enumerate(zip(*jb)))/radii[i]
        norms.append(q)
        images.append(q+dot(row,f).mag()/radii[i])
    assert max(norms)<1 and max(images)<1, (side,float(max(norms)),float(max(images)))
    y,w=fields([v+I(-r*t,r*t) for v,r,t in zip(centre,radii,images)])
    forward={(i,j):y[j]-y[i] for i,j in sorted(order)}
    wrong=[(i,j) for (i,j),gap in forward.items() if gap.h<0]
    assert wrong and all(0<weight.l<=weight.h<1 for i,weight in enumerate(w) if i not in ZERO)
    assert all(w[i].l==w[i].h==0 for i in ZERO)
    worst=min(wrong,key=lambda pair:forward[pair].h)
    return {"Zweig":side,"Rand":gate,"P":past,"Gleichungen":len(centre),
            "Kontraktion_oben":interval(I(max(norms)))[1],"Bildnorm_oben":interval(I(max(images)))[1],
            "verletzte_Zeitrelationen":wrong, "Zeuge":worst,
            "Uhrabstand_am_Zeugen":interval(forward[worst]),"Modelluhr_21":interval((y[21]-y[3])/(y[7]-y[3]))}

def main():
    if not __debug__: raise RuntimeError("Ohne -O ausführen.")
    entries=json.loads((ROOT/'Startpunkte.json').read_text())
    print(json.dumps([certify(c) for c in entries],indent=2))

if __name__=='__main__':
    main()
