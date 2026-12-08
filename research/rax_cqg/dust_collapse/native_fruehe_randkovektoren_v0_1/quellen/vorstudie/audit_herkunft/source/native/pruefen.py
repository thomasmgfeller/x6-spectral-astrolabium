"""Rational verification of two finite, driven dust preparations (Python >=3.10)."""
from fractions import Fraction as Q
from hashlib import sha256
from math import ceil, floor
from pathlib import Path
import json
from dataclasses import dataclass

from quellen.brueche import I, inverse_seed
from quellen.modell import DEVICE, FREE, POS, ZERO, make

if not __debug__:
    raise RuntimeError("Ohne -O starten, damit alle Nachweise geprüft werden.")
ROOT = Path(__file__).resolve().parent
INPUT_HASH = {
    "N22.json": "c75c0c97c1b536d0140d77b4f01d8bfa0a2aab487a1b05a2b58f2ebf23159c2f",
    "N23.json": "9a93196f40b528369cdbdb6498c3058d2570a7330949d0f137a48e97b39820ea",
}
PAST = (0, 1, 2, 3, 4, 5, 6, 15, 16, 17, 19, 20, 21, 22)
LINK_FACTORS = (1, -9, 16, -8, 0)
WINDOW = (Q(15, 32), Q(17, 32))


@dataclass(frozen=True)
class Preparation:
    receivers: tuple
    terminal: int

    @property
    def clocks(self):
        return (*FREE, *self.receivers)

    @property
    def weights(self):
        return (*POS, *self.receivers)


def archived(name):
    data = (ROOT / "quellen" / name).read_bytes()
    assert sha256(data).hexdigest() == INPUT_HASH[name]
    return json.loads(data)


def build_order(pair, reference, prep):
    old, coeff = make(pair, reference["Vergangenheit_22"], reference["Zukunft_22"])
    coeff[22, 21] += 100
    coeff[22, 7] -= Q(89, 8)
    end = prep.terminal
    order = old | {(i,j) for i in PAST for j in (*prep.receivers,end)} | {(j,end) for j in prep.receivers}
    assert all((i, k) in order and i != k for i, j in order for b, k in order if j == b)
    assert len(old) == 161 and {(i,j) for i,j in order if i<23 and j<23} == old
    direct = {}
    for i, j in sorted(order):
        count = sum((i, v) in order and (v, j) in order for v in range(end+1))
        value = Q(LINK_FACTORS[min(4, count)]) - Q((i, j) in DEVICE, 10**11)
        if (i,j) == (22,21):
            value += 100
        if (i,j) == (22,7):
            value -= Q(89,8)
        if value:
            direct[i,j] = value
    assert {edge:k for edge,k in direct.items() if edge in old} == coeff
    assert direct[19,21] == 1
    assert all(direct[21,b] == direct[b,end] == 1 for b in prep.receivers)
    assert {j for i,j in order if i==21} == {*prep.receivers,end}
    assert direct[21,end] == (-9 if len(prep.receivers)==1 else 16)
    return order, direct


def fields(pair, side, power, z, prep):
    y, w = ([I(*limits) for limits in pair[side][key]] + [I()]*(prep.terminal+1-22)
            for key in ("clock_box", "weight_box"))
    for site, clock in zip(prep.clocks, z[:len(prep.clocks)], strict=True):
        y[site] = clock
    for site, weight in zip(prep.weights, z[len(prep.clocks):], strict=True):
        w[site] = weight
    y[prep.terminal], w[prep.terminal] = y[7], I(Q(1, 2**power))
    return y, w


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


def interval(v, digits=14):
    scale = 10**digits
    def show(i):
        return ('-' if i<0 else '') + f'{abs(i)//scale}.{abs(i)%scale:0{digits}d}'
    return [show(floor(v.l*scale)), show(ceil(v.h*scale))]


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


def dot(row, column):
    return sum((a*column[j] for j,a in row), I())


def terminal_attachments(order, prep, y):
    """Necessary conditions only. Keep all nonterminal relations and reattach the end."""
    end = prep.terminal
    base = {(a,b) for a,b in order if b!=end}
    optional = sorted(set(range(23))-set(PAST))
    extra = Q(1,1024)
    wide = [t+I(-extra,extra) for t in y]
    cases = []
    for mask in range(1<<len(optional)):
        q = set(PAST) | {a for bit,a in enumerate(optional) if mask & (1<<bit)}
        pred = q | set(prep.receivers)
        if any(b in pred and a not in pred for a,b in base):
            continue
        coeff = {a:LINK_FACTORS[min(4,sum((a,b) in base for b in pred))] for a in pred}
        K = sum(coeff.values())
        moment = sum((k*wide[a] for a,k in coeff.items()),I())
        witness = {"Uhrmoment":interval(moment)}
        if K==0:
            constant = 19+sum((k*wide[a]*wide[a] for a,k in coeff.items()),I())
            witness["Dichte_bei_Nullmoment"] = interval(constant)
            status = ("Uhrmoment" if moment.h<0 or moment.l>0 else
                      "Dichte" if constant.h<0 or constant.l>0 else "offen")
        else:
            required = moment/K
            latest = max(wide[a].l for a in pred)
            witness.update(notwendige_Enduhr=interval(required), spaetester_Vorgaenger_unten=interval(I(latest))[0])
            if required.h<=latest:
                status = "Zeitordnung"
            else:
                density = 19+sum((k*(required-wide[a])*(required-wide[a]) for a,k in coeff.items()),I())
                # Suppress dependency inflation in the required end time by exact expansion.
                mid = {a:y[a].mid() for a in pred}
                u = sum(k*mid[a] for a,k in coeff.items())/K
                delta = {a:wide[a]-mid[a] for a in pred}
                shift = sum((k*delta[a] for a,k in coeff.items()),I())
                centered = (19 + sum(k*(mid[a]-u)**2 for a,k in coeff.items())
                            + sum((k*delta[a]*(2*(mid[a]-u)+delta[a]) for a,k in coeff.items()),I())
                            - shift*shift/K)
                density = I(max(density.l,centered.l),min(density.h,centered.h))
                witness["Dichte_bei_freier_Enduhr"] = interval(density)
                status = "Dichte" if density.h<0 or density.l>0 else "offen"
        cases.append({"zusaetzliche_alte_Vorgaenger":sorted(q-set(PAST)),
                      "K":K,"Entscheidung":status,"Zeuge":witness})
    counts = {s:sum(c["Entscheidung"]==s for c in cases)
              for s in ("Uhrmoment","Zeitordnung","Dichte","offen")}
    assert len(cases) == 18 and counts["offen"] == 0
    return {"zusaetzlicher_Uhrradius":str(extra),"Anbindungen":len(cases),
            "Zaehler":counts,"Einzelfaelle":cases}


def certify(pair, side, power, seed, edges, order, prep):
    end = prep.terminal
    z = [I(v) for v in seed]
    radius = [Q(1,10**7)]*len(prep.clocks) + [Q(1,10**10)]*len(prep.weights)
    domain = [a+I(-r,r) for a,r in zip(z,radius,strict=True)]
    nominal_fields = fields(pair,side,power,z,prep)
    check_derivatives(*nominal_fields,edges,prep)
    f, jm = rows(*nominal_fields,edges,prep)
    _, jb = rows(*fields(pair,side,power,domain,prep),edges,prep)
    pre = inverse_seed(jm)
    norms, images = [], []
    for i, row in enumerate(pre):
        norm = sum((I(int(i==j))-dot(row,col)).mag()*radius[j]
                   for j,col in enumerate(zip(*jb))) / radius[i]
        norms.append(norm)
        images.append(norm + dot(row,f).mag()/radius[i])
    assert max(norms)<1 and max(images)<1, (side,power,float(max(norms)),float(max(images)))
    tight = [a+I(-r*t,r*t) for a,r,t in zip(z,radius,images,strict=True)]
    y,w = fields(pair,side,power,tight,prep)
    currents = {(a,b):k*w[b]*(y[b]-y[a]) for (a,b),k in edges.items()}
    def clock_row(site):
        return sum((j for (a,b),j in currents.items() if a==site),I())-sum(
            (j for (a,b),j in currents.items() if b==site),I())
    def density_row(site):
        return 19+sum((k*(y[b]-y[a])*(y[b]-y[a]) for (a,b),k in edges.items() if b==site),I())
    # Independent site-wise residuals, evaluated on the narrower solution enclosure.
    assert all(v.l<=0<=v.h for v in [*(clock_row(i) for i in prep.clocks),*(density_row(i) for i in prep.weights)])
    assert min((y[j]-y[i]).l for i,j in order)>0
    assert all(0<w[i].l<=w[i].h<1 for i in set(range(end+1))-set(ZERO))
    assert all(w[i].l==w[i].h==0 for i in ZERO)
    assert all((y[b]-y[a]).mag()<8 for a,b in (*DEVICE,(15,18)))
    tau = [(v-y[3])/(y[7]-y[3]) for v in y]
    inside = [i for i,v in enumerate(tau) if WINDOW[0]<=v.l and v.h<=WINDOW[1]]
    possible = [i for i,v in enumerate(tau) if WINDOW[0]<=v.h and v.l<=WINDOW[1]]
    assert inside==possible and 21 in inside and tau[19].h<WINDOW[0] and all(tau[b].l>WINDOW[1] for b in prep.receivers)
    spatial = [i for i in inside if i!=21 and (i,21) not in order and (21,i) not in order]
    incoming = {b:sum((k*(y[b]-y[a]) for (a,j),k in edges.items() if j==b),I()) for b in prep.receivers}
    net = sum((j for (a,_),j in currents.items() if a==21),I())
    paths = [(19,21)] + [(21,b) for b in prep.receivers] + [(b,end) for b in prep.receivers]
    assert all(x.l>0 for x in incoming.values()) and all(currents[e].l>0 for e in paths)
    if len(prep.receivers)==1:
        assert currents[21,end].h<0 and net.h<0
    else:
        assert currents[21,end].l>0 and net.l>0
    assert not spatial
    assert density_row(end).h<0 or density_row(end).l>0
    assert clock_row(end).h<0 or clock_row(end).l>0
    # A free terminal clock with any positive terminal weight fixes its own time.
    # Compare it to its required predecessor even when all predecessor clocks move.
    terminal_col = {a:k for (a,b),k in edges.items() if b==end}
    total = sum(terminal_col.values())
    assert total == (-27 if len(prep.receivers)==1 else 50)
    required = sum((k*y[a] for a,k in terminal_col.items()),I()) / total
    alpha = {a:Q(a==23)-terminal_col.get(a,0)/total for a in range(end)}
    gap = sum((k*y[a] for a,k in alpha.items()),I())
    assert sum(alpha.values())==0 and gap.l>0
    sensitivity = sum(abs(k) for k in alpha.values())
    uniform_radius = Q(1,2)
    margin = gap.l-sensitivity*uniform_radius
    assert margin>Q(43,100)
    # Direct interval check with independently widened inputs and combined coefficients.
    wide = [v+I(-uniform_radius,uniform_radius) for v in y]
    direct_gap = sum((k*wide[a] for a,k in alpha.items()),I())
    assert direct_gap.l == margin
    release = {"K":str(total),"notwendige_freie_Enduhr":interval(required),
               "Y23_minus_notwendiger_Enduhr":interval(gap),
               "L1_Norm_der_Zeitkoeffizienten":str(sensitivity),
               "zusaetzlicher_Radius_je_roher_Vorgaengeruhr":str(uniform_radius),
               "verbleibender_Zeitwiderspruch_unten":interval(I(margin))[0]}
    return {
        "freie_Uhren": len(prep.clocks), "freie_positive_Gewichte": len(prep.weights),
        "Randgewicht": str(Q(1,2**power)),
        "Enduhrfreigabe": release,
        "alternative_Endvergangenheiten": terminal_attachments(order,prep,y),
        "Kontraktionsnorm_oben": interval(I(max(norms)))[1],
        "Bildnorm_oben": interval(I(max(images)))[1],
        "minimale_kausale_Uhrluecke_unten": interval(I(min((y[j]-y[i]).l for i,j in order)))[0],
        "Modelluhr": {str(i):interval(tau[i]) for i in (19,21,*prep.receivers,end)},
        "Fensterereignisse": inside, "zu_21_unvergleichbar_im_Fenster": spatial,
        "neue_freie_Gewichte": {str(b):interval(w[b]) for b in prep.receivers},
        "S": {str(b):interval(v) for b,v in incoming.items()},
        "Kantenstroeme": {f"{i}-{j}":interval(currents[i,j]) for i,j in paths+[(21,end)]},
        "Ausgangssumme_21":interval(net), "D_Ende":interval(density_row(end)), "G_Ende":interval(clock_row(end)),
    }


def main():
    pair = archived("N22.json")
    reference = archived("N23.json")
    experiments = {}
    for name,prep,filename in [("N25",Preparation((23,),24),"startpunkte.json"),
                                ("N26",Preparation((23,24),25),"startpunkte_gabel.json")]:
        order,edges = build_order(pair,reference,prep)
        seeds = json.loads((ROOT/filename).read_text())
        cases = {}
        for side in ("heavy","light"):
            for power in (20,21):
                key = f"{side}_{power}"
                cases[key] = certify(pair,side,power,seeds[key],edges,order,prep)
        experiments[name] = {"Relationen":len(order),"freie_Nachfolger":prep.receivers,
                             "spaeter_Rand":prep.terminal,"Faelle":cases}
    record = {"Quelle_main":"9fb42082c09855ce71bf9d0a426bc4258853f859",
              "alte_Vergangenheit_der_freien_Nachfolger": PAST, "Versuche":experiments,
              "physische_Massen":None, "T_Stern_geeicht":False, "Schalenflaechen":None,
              "P3":"HOLD","physische_Pilotradien_ausgefuehrt":0,"P3_Pruefpunkte_ausgefuehrt":0}
    print(json.dumps(record,indent=2,ensure_ascii=False))

if __name__=="__main__":
    main()
