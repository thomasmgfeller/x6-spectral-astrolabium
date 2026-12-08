"""Offline replay of the crossed preparation and continuation calculation."""
import argparse
from collections import Counter
from contextlib import contextmanager
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations, product
import gzip
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import sympy as sp

ROOT = Path(__file__).resolve().parent
SIZES = (23, 25, 26)
CODES = (1, 2, 3)
COEFF = (1, -9, 16, -8)
PARENT = "3f55225a7c77e8a0c6b9de5360ab49053d55e2146b150a94ff9cd1ec15d9369f"


def verify_manifest(root, filename):
    for line in (root / filename).read_text().splitlines():
        digest, path = line.split(maxsplit=1)
        assert sha256((root / path).read_bytes()).hexdigest() == digest, path


def read_pack(pack, folder):
    with ZipFile(pack) as archive:
        archive.extractall(folder)
    verify_manifest(folder, "SHA256SUMS")


@contextmanager
def inputs():
    pack = next((ROOT / "quellen").glob("*.zip"))
    assert sha256(pack.read_bytes()).hexdigest() == PARENT
    with TemporaryDirectory() as tmp:
        v = Path(tmp) / "valenz"
        c = Path(tmp) / "kanal"
        read_pack(pack, v)
        read_pack(next((v / "quellen").glob("*.zip")), c)
        sys.path[:0] = [str(v), str(c)]
        from poset_pruefen import prepare
        from pruefen_kausal import sources
        motifs = {}
        for k in CODES:
            doc = json.loads((v / "daten" / f"Fruehideal_{k}.json").read_bytes())
            labels, _, _, _, future, _ = prepare(doc)
            assert labels == list(range(6))
            motifs[k] = {(a,b) for a in range(6) for b in future[a]}
        with sources(with_native=True) as data:
            yield motifs, data


def sizes(order, n):
    return {(a, b): sum((a, x) in order and (x, b) in order for x in range(n)) for a,b in order}


def join(p, rel, n):
    return rel | {(n+a, n+b) for a,b in p} | {(n+a,j) for a in range(6) for j in range(n)}


def mixed(table):
    return [(k,l,m,n,table[k,m]-table[k,n]-table[l,m]+table[l,n])
            for k,l in combinations(CODES,2) for m,n in combinations(SIZES,2)]


def action(motifs, orders):
    B = {}
    hist = {}
    for k, n in product(CODES,SIZES):
        p, rel = motifs[k], orders[n]
        joined = join(p,rel,n)
        h = Counter(sizes(joined,n+6).values())
        f = Counter(sum(a==i for a,b in p) for i in range(6))
        past = Counter(sum(b==j for a,b in rel) for j in range(n))
        check = Counter(sizes(p,6).values()) + Counter(sizes(rel,n).values())
        for l, nl in f.items():
            for m, nm in past.items():
                check[l+m] += nl*nm
        assert h == check
        B[k,n] = n+6-sum(v*h[i] for i,v in enumerate(COEFF))
        hist[k,n] = h
    differences = {}
    for j in range(max(max(h) for h in hist.values())+1):
        entries = mixed({key:h[j] for key,h in hist.items()})
        nonzero = [e for e in entries if e[-1]]
        if nonzero:
            differences[str(j)] = nonzero
    return dict(B=[[B[k,n] for n in SIZES] for k in CODES], gemischt=mixed(B),
                histogramme={f"{k}/N{n}":dict(sorted(hist[k,n].items())) for k,n in hist},
                gemischte_intervalle=differences)


def dust(motifs, orders, states, native):
    out = {}
    for k, n in product(CODES,SIZES):
        old = orders[n]
        hs = sizes(join(motifs[k],old,n),n+6)
        assert all(hs[pair]==v for pair,v in sizes(old,n).items())
        active = [(a-n,b,COEFF[h]) for (a,b),h in sorted(hs.items()) if a>=n and b<n and h<4]
        targets = {b for _,b,_ in active}
        good = []
        for name, st in states.items():
            if len(st['w'])!=n:
                continue
            added_receivers = set(range(23,n-1))
            free_w = set(native.POS)|added_receivers
            free_T = set(native.FREE)|added_receivers
            assert not free_w & targets
            assert all(list(map(Q,st['w'][b]))==[0,0] for b in targets & free_T)
            good.append(name)
        # Preserve past cardinalities for all new density rows, including root and first tier.
        first = [i for i in range(6) if {a for a,b in motifs[k] if b==i}=={0}]
        assert len(first)==k and not any(b==0 for a,b in motifs[k])
        out[f"{k}/N{n}"]=dict(zustandszahl=len(good),zustaende=sorted(good),kreuzgewichte=active,
                               betroffene_alte_orte=sorted(targets),fruehe_direkte_nachfolger=first)
    return out


def scalar_geometry(p, entry, old):
    data, records = entry
    n, _, _, rel, a0, b0, c = data
    prefix = join(p,rel,n)
    newn = n+6
    L = old.laplace(old.weights(prefix,newn),newn)
    full = {}
    for r in (11,13):
        relation = set(map(tuple,records[r]['ordnung']))
        assert {(a,b) for a,b in relation if n not in (a,b)}==rel
        # Every new event precedes the old receiver through old vertex 0.
        assert (0,n) in relation
        extended = prefix | {(a,newn) for a,b in relation if b==n} | {(a,newn) for a in range(n,newn)}
        full[r] = old.laplace(old.weights(extended,newn+1),newn+1)
    a,b = [[-full[r][i,newn] for i in range(newn)] for r in (11,13)]
    for vec,orig,r in [(a,a0,11),(b,b0,13)]:
        assert vec==list(orig)+[0]*6
        assert full[r][:newn,:newn]==L+sp.diag(*vec)
    assert (sum(a),sum(b))==(7,32)
    return (newn,full,L,prefix,a,b,c), {}


def run():
    verify_manifest(ROOT,"VORAB.sha256")
    with inputs() as (motifs, (geos,states,solver,sites,ts,previous,old,native)):
        from steuerung import LocalControl
        from registerorte import FastControl
        from mindestzahl import minimum
        sites = sorted(sites)
        orders = {n:{(a,b) for a,b in geos[n+3][0][3] if max(a,b)<n} for n in SIZES}
        assert all(set(map(tuple,st['order']))==orders[len(st['w'])] for st in states.values())
        out = dict(reihenfolge_ideale=list(CODES),reihenfolge_ordnungen=list(SIZES),
                   geometrie=action(motifs,orders),staub=dust(motifs,orders,states,native),
                   parameter=list(map(str,ts)),einzelfaelle={},gemeinsamer_code={})
        print("B",out['geometrie']['B'],"first mixed",list(out['geometrie']['gemischte_intervalle'])[:1],flush=True)
        enlarged = {(k,n):scalar_geometry(motifs[k],geos[n+3],old) for k,n in product(CODES,SIZES)}
        masks = {key:sites for key in enlarged}
        for k in CODES:
            keys = [(k,n) for n in SIZES]
            roles = {(key,i):f"Ort_{i}_Code_{k%3}" for key in keys for i in sites}
            for t in ts:
                for key in keys:
                    trial = LocalControl(enlarged,solver,[key],masks,t).run(roles)
                    out['einzelfaelle'][f"{k}/N{key[1]}/{t}"] = trial
                trial = LocalControl(enlarged,solver,keys,masks,t).run(roles)
                out['gemeinsamer_code'][f"{k}/{t}"] = trial
            print("Ideal",k,"einzeln",sum(z['moeglich'] for id,z in out['einzelfaelle'].items() if id.startswith(f'{k}/')),
                  "gemeinsam",sum(z['moeglich'] for id,z in out['gemeinsamer_code'].items() if id.startswith(f'{k}/')),flush=True)
        diagonal = list(zip(CODES,SIZES))
        if all(out['einzelfaelle'][f"{k}/N{n}/{t}"]['moeglich'] for (k,n),t in product(diagonal,ts)):
            models = {t:FastControl(LocalControl(enlarged,solver,diagonal,masks,t),sites) for t in ts}
            out['fest_zugeordnet'] = {}
            for label,src_only in [('quelle_und_last',False),('nur_quelle',True)]:
                result=minimum(models,sites,ts,only_sources=src_only)
                out['fest_zugeordnet'][label]=result
                print(label,result['minimum'],len(result['alle_minimalen']),flush=True)
            out['fest_zugeordnet']['nur_last']={str(t):models[t].evidence(frozenset(),frozenset(sites)) for t in ts}
        else:
            out['fest_zugeordnet']=dict(status="Die volle Maske scheitert bei mindestens einem Einzelproblem.")
        return out


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Python ohne -O starten.")
    parser=argparse.ArgumentParser()
    parser.add_argument("--erzeugen",action="store_true")
    generate=parser.parse_args().erzeugen
    if not generate:
        verify_manifest(ROOT,"SHA256SUMS")
    payload=json.dumps(run(),sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
    target=ROOT/"Pruefregister.json.gz"
    if generate:
        target.write_bytes(gzip.compress(payload,mtime=0))
    else:
        assert gzip.decompress(target.read_bytes())==payload
    print("Register vollständig geprüft.",flush=True)
