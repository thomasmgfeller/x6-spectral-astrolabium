"""Recheck the archived existence certificates before passing field bounds to this experiment."""
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT=Path(__file__).resolve().parent
PACKAGES={
    "n23":("PR422_Pruefpaket.zip","53d31f19e46250da5b80f755a15c291b1b4b5b5754d47ac64830d872ff41611f"),
    "fortsetzung":("CST_DUST_Staubball_N25_N26_Pruefpaket.zip","9f458e4dd2c31d01efa4a6b4e9ca4a65a5a510b4c9a4d8c356cb12071948d31c")}
def read(path):
    return json.loads(Path(path).read_bytes())

def pack_record(side,order,coeff,y,w):
    return dict(side=side,order=sorted(order),coeff=[[i,j,str(v)] for (i,j),v in sorted(coeff.items())],
                y=[v.data() for v in y],w=[v.data() for v in w])

def worker(kind):
    sys.path.insert(0,str(Path.cwd()))
    if kind=="n23":
        from modell import make
        from stationaer import certify
        from brueche import I
        base=read("Ergebnisse.json"); data=read("eingaben/Vergleichspaar.json")
        seeds=read("eingaben/Startwerte.json"); xyz=[list(map(F,p)) for p in read("eingaben/Ortskoordinaten.json")]
        order,base_edges=make(data,base["Vergangenheit_22"],base["Zukunft_22"])
        coeff=dict(base_edges); coeff[22,21]+=100; coeff[22,7]-=F(89,8)
        result={}
        for side in ("heavy","light"):
            cert=certify(data[side],seeds[side],order,base_edges,xyz,side)
            assert json.loads(json.dumps(cert))==base["Randpraeparationen"][side]["Zwei_Links_Nennpunkt"]
            y=[I(*v) for v in cert["rohe_Uhren"]];w=[I(*v) for v in cert["Gewichte"]]
            for j in (0,1,2,3,7,8,9,10):
                y[j]=I(*data[side]['clock_box'][j]);w[j]=I(*data[side]['weight_box'][j])
            result["N23_"+side]=pack_record(side,order,coeff,y,w)
        return result
    import pruefen as src
    pair=src.archived("N22.json"); reference=src.archived("N23.json"); records=read("Ergebnisse.json")
    result={}
    for name,prep,fn in [("N25",src.Preparation((23,),24),"startpunkte.json"),
                         ("N26",src.Preparation((23,24),25),"startpunkte_gabel.json")]:
        order,edges=src.build_order(pair,reference,prep)
        for label,start in read(fn).items():
            side,power=label.split("_");power=int(power)
            cert=src.certify(pair,side,power,start,edges,order,prep)
            assert cert==records["Versuche"][name]["Faelle"][label]
            radii=[F(1,10**7)]*len(prep.clocks)+[F(1,10**10)]*len(prep.weights)
            domain=[src.I(k)+src.I(-r,r) for k,r in zip(start,radii,strict=True)]
            y,w=src.fields(pair,side,power,domain,prep)
            result[name+"_"+label]=pack_record(side,order,edges,y,w)
    return result

def sources():
    data={}
    for kind,(fn,digest) in PACKAGES.items():
        p=ROOT/"basis"/fn
        assert sha256(p.read_bytes()).hexdigest()==digest
        with TemporaryDirectory() as tmp, ZipFile(p) as z:
            assert z.testzip() is None
            z.extractall(tmp)
            for line in (Path(tmp)/"SHA256SUMS").read_text().splitlines():
                h,name=line.split("  ",1)
                assert sha256((Path(tmp)/name).read_bytes()).hexdigest()==h
            reply=subprocess.check_output([sys.executable,"-B",str(Path(__file__).resolve()),kind],cwd=tmp)
            data.update(json.loads(reply))
    return data

if __name__=="__main__":
    print(json.dumps(worker(sys.argv[1])))
