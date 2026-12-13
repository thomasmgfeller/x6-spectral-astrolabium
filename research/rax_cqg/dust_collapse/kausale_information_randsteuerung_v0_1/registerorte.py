"""Enumerate one-origin broadcasts and certify a minimum set of informed sites."""
from mindestzahl import minimum
from functools import lru_cache
from pathlib import Path
import argparse,gzip,json
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from steuerung import LocalControl
from pruefen_kausal import ROOT,manifest,sources


class FastControl:
    """Eliminate the individual geometry equations once, retaining all field freedoms."""
    def __init__(self, full, sites):
        self.full=full
        aug,piv=DomainMatrix.from_Matrix(full.base.row_join(full.values)).rref()
        assert full.base.cols not in piv
        mat=aug.to_Matrix()
        free=sorted(set(range(full.n))-set(piv))
        x0=sp.zeros(full.n,1)
        H=sp.zeros(full.n,len(free))
        for j,i in enumerate(free): H[i,j]=1
        for k,i in enumerate(piv):
            x0[i]=mat[k,-1]
            for j,c in enumerate(free):H[i,j]=-mat[k,c]
        assert full.base*x0==full.values and (full.base*H).is_zero_matrix
        self.rows={};self.cols=len(free)
        first=full.keys[0]
        for i in sites:
            left=full.lookup[first,i]
            for g in full.keys[1:]:
                right=full.lookup[g,i]
                for ch in (0,1):
                    difference=right[ch]-left[ch]
                    value=right[2]-left[2] if ch else 0
                    row=(difference*H).row_join(sp.Matrix([value-(difference*x0)[0]]))
                    self.rows.setdefault((i,ch),[]).append(row)
        self.sites=tuple(sites)

    @lru_cache(maxsize=2000)
    def possible(self,sources,loads):
        rows=[row for (i,ch),block in self.rows.items() if i not in (loads if ch else sources) for row in block]
        if not rows:return True
        piv=DomainMatrix.from_Matrix(sp.Matrix.vstack(*rows)).rref()[1]
        return self.cols not in piv

    def evidence(self,src,load):
        roles=lambda open_sites:{(g,i):f'{i}/{g if i in open_sites else "gemeinsam"}' for g in self.full.keys for i in self.sites}
        result=self.full.run(roles(src),roles(load))
        assert result['moeglich']==self.possible(frozenset(src),frozenset(load))
        return result


def run():
    manifest(ROOT,'SIGNALPLAN.sha256')
    out={}
    with sources() as (geos,states,solver,sites,masses,previous):
        sites=sorted(sites); old=geos[26][0][3]
        for tag,keys in [('paar',(26,29)),('drei',(26,28,29))]:
            models={t:FastControl(LocalControl(geos,solver,keys,{g:sites for g in keys},t),sites) for t in masses}
            placement={}
            for mode in ('quelle_und_last','nur_quelle','nur_last'):
                rows={};latest={}
                for origin in range(23):
                    allowed=frozenset(i for i in sites if i==origin or (origin,i) in old)
                    assert all(allowed==frozenset(i for i in sites if i==origin or (origin,i) in geos[g][0][3]) for g in keys)
                    src=allowed if mode!='nur_last' else frozenset()
                    load=allowed if mode!='nur_quelle' else frozenset()
                    rows[str(origin)]=dict(informiert=sorted(allowed),parameter={str(t):models[t].possible(src,load) for t in masses})
                for t in masses:
                    good={int(i) for i,r in rows.items() if r['parameter'][str(t)]}
                    latest[str(t)]=sorted(i for i in good if not any((i,j) in old for j in good))
                good={int(i) for i,r in rows.items() if all(r['parameter'].values())}
                maxall=sorted(i for i in good if not any((i,j) in old for j in good))
                # Extreme success and failure cases also get direct, uneliminated certificates.
                minbad=sorted(i for i in range(23) if i not in good and not any((j,i) in old for j in set(range(23))-good))
                support={}
                for i in sorted(set(maxall+minbad)):
                    allowed=frozenset(rows[str(i)]['informiert'])
                    src=allowed if mode!='nur_last' else frozenset()
                    load=allowed if mode!='nur_quelle' else frozenset()
                    support[str(i)]={str(t):models[t].evidence(src,load) for t in masses}
                placement[mode]=dict(urspruenge=rows,spaeteste=latest,spaeteste_alle=maxall,
                                     frueheste_ohne_gemeinsamen_erfolg=minbad,zeugnisse=support)
            out[tag]=dict(platzierung=placement,minimale_empfaenger=minimum(models,sites,masses),
                          minimale_nur_quelle=minimum(models,sites,masses,only_sources=True))
            print(tag,'minimal',out[tag]['minimale_empfaenger']['beispiel'],'weitere Lösungen',len(out[tag]['minimale_empfaenger']['alle_minimalen'])-1,flush=True)
            for k,z in placement.items():print(k,'max',z['spaeteste_alle'],'origins',[i for i,r in z['urspruenge'].items() if all(r['parameter'].values())],flush=True)
    return out


if __name__=='__main__':
    if not __debug__:raise SystemExit('Ohne -O starten.')
    p=argparse.ArgumentParser();p.add_argument('--erzeugen',action='store_true');args=p.parse_args()
    if not args.erzeugen:manifest(ROOT,'SHA256SUMS')
    data=json.dumps(run(),sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
    target=ROOT/'Registerorte.json.gz'
    if args.erzeugen:target.write_bytes(gzip.compress(data,mtime=0))
    else:assert gzip.decompress(target.read_bytes())==data
    print('Ursprünge, Gleichungszeugnisse und Mindestanzahl kontrolliert.')
