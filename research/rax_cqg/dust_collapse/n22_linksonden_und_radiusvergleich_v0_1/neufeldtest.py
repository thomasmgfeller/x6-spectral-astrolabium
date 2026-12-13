"""Ordnet die gemessene Sondenfortsetzung dem archivierten N23-Zertifikat zu."""
import csv
import json
from collections import Counter
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'eingaben/n23'
sys.path.insert(0,str(SOURCE))
from ordnungen import closures, compatible, as_relation
from filter import Model
from pruefen import certify

def main():
    pair=json.loads((ROOT/'eingaben/Vergleichspaar.json').read_bytes())
    sensor=json.loads((ROOT/'Sondennachweis.json').read_bytes())
    proof=json.loads((SOURCE/'Zertifikate.json').read_bytes())
    with (SOURCE/'Gesamtregister.tsv').open() as stream:
        register=list(csv.DictReader(stream,delimiter='\t'))
    rel=set(map(tuple,pair['relation']))
    futures,pasts=closures(rel)
    order_list=[(p,f) for f in futures for p in pasts if compatible(rel,p,f)
                and not set(f)&{0,1,2,3} and not set(p)&{7,8,9,10}]
    assert len(order_list)==2240
    out={}
    for prep,observed in sensor['preparations'].items():
        orders={(tuple(row['causal_and_clock_check']['past']),tuple(row['causal_and_clock_check']['future'])) for row in observed}
        assert len(orders)==1
        p,f=orders.pop()
        idx=order_list.index((p,f))
        record,=[row for row in register if row['Vergangenheit']==','.join(map(str,p))
                 and row['Zukunft']==','.join(map(str,f)) and row['Praeparation']==prep]
        model=Model(as_relation(rel,p,f))
        clocks,weights=model.screen(pair,prep,10)
        stats=Counter()
        used={prep:set()}
        method=certify(prep,idx,'-',model,clocks,weights,proof,stats,used)
        assert method=='scharf' and record['Nachweis']==method
        assert record['Sonde_im_Fenster']=='AUSGESCHLOSSEN' and sum(stats.values())>0
        out[prep]={'index':idx,'proof':method,'replayed':dict(stats),'record':record}
    return out

if __name__=='__main__':
    print(json.dumps(main(),indent=2,ensure_ascii=False))
