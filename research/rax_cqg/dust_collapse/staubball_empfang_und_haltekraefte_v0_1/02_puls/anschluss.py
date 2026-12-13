"""Check a native later record site, using the pinned stationarity rows."""
from fractions import Fraction as F
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from hashlib import sha256

ROOT=Path(__file__).resolve().parent

def rechnen():
    plan=json.loads((ROOT/"Anschlussplan.json").read_bytes())
    quelle=ROOT/"quellen/CST_DUST_Uhrenversuch_Pruefpaket.zip"
    assert sha256(quelle.read_bytes()).hexdigest()==json.loads((ROOT/"Pruefplan.json").read_bytes())["quelle_sha256"]
    with TemporaryDirectory() as tmp:
        basis=Path(tmp)
        with ZipFile(quelle) as z:
            z.extractall(basis)
        with ZipFile(basis/"basis/CST_DUST_Seitensignal_an_Ereignis_21_Pruefpaket.zip") as z:
            z.extractall(basis/"seite")
        seit=basis/"seite"
        sys.path.insert(0,str(seit))
        try:
            from basislauf import sources
            from seitentest import structure,density
            from brueche import I
            daten=sources()
        finally:
            sys.path.pop(0)
        schaltung=json.loads((seit/"Messorte.json").read_bytes())
        out={}
        for name,fall in sorted(daten.items()):
            y=[I(*v) for v in fall["y"]]
            b=len(y);c=b+1;r=b+2
            alt=set(map(tuple,fall["order"]))
            alt|={(i,b) for i in schaltung["P"]}
            alt|={(b if i==23 else i,c) for i in schaltung["Q"]}
            vorg={i for i,j in alt if j==c}|{c}
            neu=alt|{(i,r) for i in vorg}
            k=structure(neu,r+1)
            assert structure(alt,r)=={e:k[e] for e in alt}
            assert all(not (i,j) in neu for i in (r,) for j in range(r))
            assert {i for i in vorg if not any((i,j) in alt for j in vorg)}=={c}
            span=y[7]-y[3]
            y.extend([y[21]+span*I(-F(1,16384),F(1,16384)),y[7],
                      y[3]+F(plan["normierte_uhr_r"])*span])
            assert all((y[j]-y[i]).l>0 for i,j in neu)
            # Old marked couplings occur only at old targets; the r row is ordinary.
            dr=density(r,k,y)
            assert k[c,r]==1
            fluss=k[c,r]*I(0)*(y[r]-y[c])
            assert fluss.l==fluss.h==0
            status="PASS" if dr.l>=0 else "FAIL" if dr.h<0 else "OFFEN"
            # Complete census of old down-sets containing c. r is the only new site.
            extras=sorted(set(range(r))-vorg)
            vorgaenger={i:{j for j,z in alt if z==i} for i in range(r)}
            zukunft={i:{z for j,z in alt if j==i} for i in range(r)}
            kategorien={}
            varianten=[]
            for bits in range(1<<len(extras)):
                extra={v for j,v in enumerate(extras) if bits & (1<<j)}
                ideal=vorg|extra
                if not all(vorgaenger[i]<=ideal for i in extra):
                    continue
                kk={i:(1,-9,16,-8,0)[min(4,len(zukunft[i]&ideal))] for i in ideal}
                voll=structure(alt|{(i,r) for i in ideal},r+1)
                assert all(voll[i,r]==wert for i,wert in kk.items()) and kk[c]==1
                dat=density(r,{(i,r):v for i,v in kk.items()},y)
                zeitabstand=I(min((y[r]-y[i]).l for i in ideal),min((y[r]-y[i]).h for i in ideal))
                if zeitabstand.h<=0:
                    st="Uhrordnung_FAIL"
                elif zeitabstand.l<=0:
                    st="Uhrordnung_OFFEN"
                else:
                    st="PASS" if dat.l>=0 else "Dichte_FAIL" if dat.h<0 else "Dichte_OFFEN"
                kategorien[st]=kategorien.get(st,0)+1
                varianten.append(dict(zusaetzliche_vorgaenger=sorted(extra),D_r=dat.data(),
                                     mindestabstand=zeitabstand.data(),status=st))
                if not extra:
                    assert dat.data()==dr.data()
            # Write v = (Y_r-Y_c)/(Y_7-Y_3). Then D_r = C0 + C1*v + C2*v^2.
            yc=y[c]
            c0=density(r,k,y[:r]+[yc])
            c1=2*span*sum((k[i,r]*(yc-y[i]) for i in vorg),I())
            c2=span*span*sum(k[i,r] for i in vorg)
            out[name]=dict(N=r+1,alte_relationen=len(alt),neue_relationen=len(neu)-len(alt),
                           normzeit_r=plan["normierte_uhr_r"],D_r=dr.data(),J_cr=fluss.data(),status=status,
                           minimal_polynom=[c0.data(),c1.data(),c2.data()],
                           kandidaten=varianten,varianten_anzahl=kategorien)
        return out

if __name__=="__main__":
    print(json.dumps(rechnen(),indent=2,ensure_ascii=False))
