from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse,json
from eingaben import PLAN,vorbereiten
from wirkungsantwort import geometrie,masse


def staub(B,y,w,span,order,extra,c,r):
    from brueche import I
    from seitentest import density
    k={(i,j):int(B[j,i]) for i,j in order}
    assert k[21,r]==-9 and k[c,r]==1 and k[extra,r]==1
    assert all(w[j].l==w[j].h==0 for j in (c,r))
    assert not any(i==c and j!=r for i,j in order)
    # All terms entering/leaving c carry a zero target weight. Every incoming
    # current at r vanishes. Use full rows, not only the two probe coefficients.
    for (i,j),coeff in k.items():
        if j in (c,r) or i==c:
            v=coeff*w[j]*(y[j]-y[i])
            assert v.l==v.h==0
    z=[p.mid() for p in y]; s=y[7].mid()-y[3].mid()
    norm=(y[21]-y[3])/span
    antwort={}
    for i,h,abstand in [(c,F(1,4096),I(F(1,16))),(21,F(1,32768),I(F(17,16))-norm)]:
        direkt=-2*k[i,r]*abstand
        def D_voll(ds):
            # Use native raw coordinates, all incoming terms.
            yy=z.copy();yy[i]+=ds*s
            return 19+sum(v*(yy[r]-yy[j])**2 for (j,ziel),v in k.items() if ziel==r)
        mitte=(D_voll(h)-D_voll(-h))/(2*h*s*s)
        assert direkt.l<=mitte<=direkt.h
        # Check both moved endpoints on the full archived field boxes.
        for ds in (-h,h):
            yy=y.copy();yy[i]=yy[i]+ds*span
            assert all(yy[b].l>yy[a].h for a,b in order)
            assert density(r,k,yy).l>0
        antwort[str("c" if i==c else 21)]=direkt
    ratio=antwort["21"]/antwort["c"]
    assert antwort["c"].l==antwort["c"].h==F(-1,8) and ratio.h<0
    return dict(strom_am_r="0",freie_uhrzeile_c="0",quelle_linear_an_freier_uhr_c="keine stationaere Loesung im leeren Sektor",
                klemmantworten={k:v.data() for k,v in antwort.items()},klemmquotient=ratio.data())

def pruefen(vorlauf=True):
    with TemporaryDirectory() as td:
        model,daten=vorbereiten(Path(td),vorlauf)
        gruppen={};faelle=[]
        for name,extra,y,w,span,order,b,c,r in daten:
            sha=sha256(json.dumps(sorted(order),separators=(",",":")).encode()).hexdigest()
            if sha not in gruppen:
                B,L=geometrie(model,order,r+1)
                collar={0,1,2,3,7,8,9,10}
                if b>23:
                    collar.add(b-1)
                minimal={i for i in range(r+1) if not any(j==i for _,j in order)}
                alle=list(range(r+1))
                free={"archivkragen":[i for i in alle if i not in collar],
                      "minimaler_rand":[i for i in alle if i not in minimal],
                      "drei_frei":[21,c,r]}
                assert all(set([21,c,r])<=set(frei) for frei in free.values())
                assert extra in free["minimaler_rand"] and extra in free["archivkragen"]
                record=dict(id=sha,N=r+1,zusatz=extra,ordnung=sorted(order),
                            profildaten={key:masse(L,frei,r,extra,key,PLAN) for key,frei in free.items()})
                gruppen[sha]=(B,record)
            B,record=gruppen[sha]
            assert record["zusatz"]==extra
            faelle.append(dict(name=name,extra=extra,N=r+1,ordnungs_id=sha,
                               staub=staub(B,y,w,span,order,extra,c,r)))
        return dict(quellen=PLAN["quellen"],pruefungen=faelle,ordnungen=[v[1] for v in gruppen.values()],
                    P3="HOLD",acht_pilotradien="NOT_RUN",sechzig_pruefpunkte="NOT_RUN")

if __name__=="__main__":
    assert __debug__,"Python ohne -O starten"
    parser=argparse.ArgumentParser()
    parser.add_argument("--ohne-archivlaeufe",action="store_true")
    parser.add_argument("--ausgabe",type=Path,required=True)
    args=parser.parse_args()
    ergebnis=pruefen(not args.ohne_archivlaeufe)
    args.ausgabe.write_text(json.dumps(ergebnis,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
