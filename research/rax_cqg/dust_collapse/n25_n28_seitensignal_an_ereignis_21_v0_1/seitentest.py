"""Exact checks of the field extension and of two flat geometry witnesses."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import json
from brueche import I
from basislauf import sources
from antwort import response,H
from auslese import port_reader, ERROR, LEVEL

ROOT=Path(__file__).resolve().parent
LAYERS=(1,-9,16,-8,0)
WINDOW=I(F(15,32),F(17,32))
SLACK=F(1,16384)

def square(v):
    return I(0 if v.l<=0<=v.h else min(v.l*v.l,v.h*v.h),v.mag()**2)

def show(v,digits=12):
    s=10**digits
    def fixed(i):
        return ('-' if i<0 else '')+f'{abs(i)//s}.{abs(i)%s:0{digits}d}'
    return [fixed(int(v.l*s//1)),fixed(-int(-v.h*s//1))]

def structure(order,n):
    past=[set() for _ in range(n)]
    future=[set() for _ in range(n)]
    for a,b in order:
        past[b].add(a);future[a].add(b)
    assert all(i not in past[i] and all(past[k]<=past[i] for k in past[i]) for i in range(n))
    return {(a,b):LAYERS[min(4,len(future[a]&past[b]))] for a,b in order}

def density(site,edges,y):
    return 19+sum((k*square(y[site]-y[a]) for (a,b),k in edges.items() if b==site),I())

def test_reader(a,b):
    count=0
    for flip in (False,True):
        currents=(b,a) if flip else (a,b)
        x,y=currents
        base={"Summe":x+y,"Differenz":x-y}
        expected=["unter_Schwelle","detektiert"] if flip else ["detektiert","unter_Schwelle"]
        cover={k:v+I(-ERROR,ERROR) for k,v in base.items()}
        assert port_reader(cover)==expected
        for e1 in (-ERROR,ERROR):
            for e2 in (-ERROR,ERROR):
                raw={"Summe":base["Summe"]+e1,"Differenz":base["Differenz"]+e2}
                assert port_reader(raw)==expected
                count+=1
        assert port_reader({"Summe":base["Summe"]}) is None
    return count

def flat_witness(side,order,t,p,b,c):
    archive=ROOT/'basis'/'Ortszeugen.json'
    assert sha256(archive.read_bytes()).hexdigest()=='af35a6ecf04e465e1499b392f7e96bec03f90a14105b6a520ac9458d87169fe2'
    xyz=[[I(v) for v in x] for x in json.loads(archive.read_bytes())[side]['gleiches_Seitenbit']]
    assert len(xyz)==22
    frac=(t[22]-t[17])/(t[21]-t[17])
    xyz.append([u+frac*(v-u) for u,v in zip(xyz[17],xyz[21],strict=True)])
    xyz.extend([[I(v) for v in x] for x in p['coords'][side]])
    assert c==24 and b==23
    # Complete cone tests for every independently allowed side-clock displacement.
    timings=t.copy();timings[b]+=I(-SLACK,SLACK)
    minimum=None;relations=set()
    for i,j in combinations(range(25),2):
        dt=timings[j]-timings[i]
        cone=square(dt)-sum((square(x-y) for x,y in zip(xyz[i],xyz[j],strict=True)),I())
        assert cone.l>0 or cone.h<0,(side,i,j,show(cone))
        if cone.l>0:
            assert dt.l>0 or dt.h<0
            relations.add((i,j) if dt.l>0 else (j,i));mag=cone.l
        else:
            mag=-cone.h
        minimum=mag if minimum is None else min(minimum,mag)
    assert relations==order
    offset=F(1,32768)
    exterior={15,17,20,22,b,c}
    margins={}
    for r in (1024,2048):
        # Evaluate squared outside distance minus squared sphere radius, divided by 2r.
        # The centre lies r-offset below event 21 along the z axis.
        gaps=[]
        for i,vec in enumerate(xyz):
            dx,dy,dz=[u-v for u,v in zip(vec,xyz[21],strict=True)]
            dz-=offset
            dt=(timings[i]-t[21])/8
            if i==21:dt=I()
            value=dz+dt+(square(dx)+square(dy)+square(dz)-square(dt))/(2*r)
            gaps.append(value.l if i in exterior else -value.h)
        assert min(gaps)>0,(side,r,min(gaps))
        margins[str(r)]=show(I(min(gaps)))[0]
    separation=sum((square(u-v) for u,v in zip(xyz[21],xyz[b],strict=True)),I())
    return {"Paare":300,"strikte_Relationen":len(order),"kleinste_Kegelmarge_unten":show(I(minimum))[0],
            "Abstand_21_Seite_quadratisch":show(separation),"beide_Radien_Seitenmargen_unten":margins,
            "Radius_unvermeidbarer_relativer_Punktfehler":"1/3",
            "Flaeche_unvermeidbarer_relativer_Punktfehler":"3/5"}

def check(case,plan):
    y=[I(*v) for v in case['y']];w=[I(*v) for v in case['w']]
    old=set(map(tuple,case['order']));weights={(a,b):F(k) for a,b,k in case['coeff']}
    n=len(y);b=n;c=n+1
    past=set(plan['P']);common={b if i==23 else i for i in plan['Q']}
    order=old|{(i,b) for i in past}|{(i,c) for i in common}
    layers=structure(order,n+2)
    old_layers=structure(old,n)
    assert all(old_layers[e]==layers[e] for e in old)
    assert {(i,j) for i,j in order if max(i,j)<n}==old
    assert all(e in order and layers[e]==1 for e in [(19,21),(19,b),(21,c),(b,c)])
    assert (21,b) not in order and (b,21) not in order
    edges={e:weights.get(e,0) if e in old else k for e,k in layers.items()}
    assert all(k==edges[e] for e,k in weights.items())
    scale=y[7]-y[3];t=[(v-y[3])/scale for v in y]
    # The same state variable, rather than two independently rounded near-equal numbers.
    y.extend([y[21], y[7]]);t.extend([t[21],I(1)]);w.extend([I(),I()])
    shifted=y.copy();shifted[b]+=scale*I(-SLACK,SLACK)
    assert WINDOW.l<t[21].l-SLACK and t[21].h+SLACK<WINDOW.h
    slack=min((shifted[j]-shifted[i]).l for i,j in order)
    assert slack>0
    d_b=density(b,edges,shifted);d_c=density(c,edges,shifted)
    assert d_b.l>0 and d_c.l>0
    for (i,j),k in edges.items():
        if j>=n:
            flux=k*w[j]*(shifted[j]-shifted[i]);assert flux.l==flux.h==0
    # Changing just the lateral past to the past of 21 reproduces its ordinary
    # bulk column but omits the archived extra contact at 22 -> 21.
    p21={i for i,j in old if j==21}
    assert past==p21|{18}
    alt=old|{(i,b) for i in p21}|{(i,c) for i in common}
    bare=structure(alt,n+2)
    assert all(bare[i,b]+(100 if i==22 else 0)==weights.get((i,21),0) for i in p21)
    wrong=density(b,bare,y)
    identity=-100*square(y[21]-y[22])
    assert wrong.h<0 and max(wrong.l,identity.l)<=min(wrong.h,identity.h)
    a=edges[19,21]*w[21]*(y[21]-y[19])
    v=edges[19,b]*w[b]*(y[b]-y[19])
    def extension_check(active_y):
        stamped=active_y+[active_y[21], active_y[7]]
        if not all(stamped[j].l>stamped[i].h for i,j in order):
            return False
        stamp=(active_y[21]-active_y[3])/(active_y[7]-active_y[3])
        # The signed drive at the passive sibling also enters its one-sided density derivative.
        correction=2*I(-H,H)*(stamped[b]-stamped[19])+I(0,H*H)
        return (WINDOW.l<stamp.l<=stamp.h<WINDOW.h and
                (density(b,edges,stamped)+correction).l>0 and density(c,edges,stamped).l>0)
    measured,report=response(y[:n],w[:n],weights,old,a,show,extension_check)
    # Model for a separately readable local instrument. For each sign sigma its
    # quadratic readout action has derivative q_sigma - (jA + sigma*jB).
    # Its contributions to all other field equations vanish when this residual is zero.
    tests=test_reader(a,v)
    secant_tests=test_reader(measured,I())
    assert tests==secant_tests
    report["Auslese_Gegenkontrolle_Fehler_Ecken_mit_Porttausch"]=secant_tests
    report["separate_Anregung_am_leeren_Port_Wirkungsaenderung"]="0"
    # Complementarity is strict under the entire drive. Thus changing only the
    # empty link contributes w_b times its density perturbation, identically zero.
    assert extension_check(y[:n]) and w[b].l==w[b].h==0
    out={"N":n+2,"Seitenort":b,"Empfangsort":c,"Ordnungspaare":len(order),
         "Modelluhr_21_und_Seite":show(t[21]),"Uhr_Empfang":"1",
         "kleinste_Ordnungsluecke_unten":show(I(slack))[0],
         "D_Seite_mit_Uhrspielraum":show(d_b),"D_Empfang_mit_Uhrspielraum":show(d_c),
         "D_leere_Kontrollsonde_ohne_18":show(wrong),"J_19_21":show(a),"J_19_Seite":show(v),"Fehlerecken_mit_Porttausch":tests,"Wirkungsantwort":report}
    if n==23:
        out['flacher_Kontrollzeuge']=flat_witness(case['side'],order,t,plan,b,c)
        out['Aufteilungskontrolle']=split_control(old,weights,y[:23],w[:23])
    else:
        successors=[j for j in range(23,n-1) if (21,j) in old]
        flows={str(j):show(edges[21,j]*w[j]*(y[j]-y[21])) for j in successors}
        assert flows and all(F(z[0])>0 for z in flows.values())
        out['erhaltene_positive_Stroeme_von_21']=flows
    return out

def split_control(old,edges,y,w):
    # Separate negative control. Matched terminal twins, one shared device gain from 22.
    p={i for i,j in old if j==21}
    assert not any(i==21 for i,j in old)
    r=old|{(i,23) for i in p}
    k=structure(r,24)
    match={i:k[i,23]+(100 if i==22 else 0) for i in p}
    assert all(match[i]==edges.get((i,21),0) for i in p)
    assert sum(match.values())==83
    total=w[21]*(y[21]-y[19])
    # Equal time, same incoming coefficients. Exact cancellation for every split s in [0,1].
    # At s=0 and s=1 the total is identical. At 1/2 both ports are positive.
    half=total/2
    both=port_reader({"Summe":total,"Differenz":I()})
    assert half.l>LEVEL and both==["detektiert","detektiert"]
    assert test_reader(total,I())==8
    # An arbitrarily small positive fraction can be hidden by admissible noise in contrast.
    s=F(1,4096)
    assert 0<s*total.l and 2*s*total.h<ERROR
    return {"Gesamtstrom":show(total),"positive_Kontrolle_je_Port":show(half),
            "verdeckter_positiver_Anteil":str(s),"geerbte_Zusatzkopplung_22_23":100}

def main():
    if not __debug__:raise RuntimeError("Ohne -O ausführen.")
    plan=json.loads((ROOT/'Messorte.json').read_bytes());records=sources()
    cases={key:check(value,plan) for key,value in sorted(records.items())}
    assert len(cases)==10
    result={"Ausgangscommit":"57c02779e308d021b67561302cf1d1cabbf31655","Modelluhr_Spielraum":str(SLACK),
            "Kanalfehler":str(ERROR),"Nachweisschwelle":str(LEVEL),"Faelle":cases,
            "Pilotradien":"0/8 NOT_RUN","P3_Pruefpunkte":"0/60 NOT_RUN","P3":"HOLD"}
    print(json.dumps(result,indent=2,sort_keys=True,ensure_ascii=False))

if __name__=="__main__":
    main()
