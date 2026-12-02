"""Expand the archived necessary-condition classes back to labelled insertions."""
from system_n25 import ROOT, LAYERS, json


def labelled_cases(graph,side,archive):
    data=json.loads((ROOT/'quellen'/archive).read_bytes())
    rows=data['Zweige'][side]['Offene_Klassen']
    pre=[{i for i,j in graph if j==k} for k in range(23)]
    ideals=[frozenset()]
    for k in sorted(range(23),key=lambda j:len(pre[j])):
        ideals += [p|{k} for p in ideals if pre[k]<=p]
    filters=[set(range(23))-p for p in ideals]
    cases=[]
    for pm,qm,k,mult in rows:
        p={j for j in range(23) if pm>>j&1};q={j for j in range(23) if qm>>j&1}
        assert p<=q and p in ideals and q in ideals and 21 not in p and 21 in q
        selected=[]
        for u in filters:
            if 21 in u or p&u or any(not p<=pre[j] for j in u):
                continue
            d=len(u&q)
            if (LAYERS[d] if d<len(LAYERS) else 0)==k:
                selected.append(dict(P=sorted(p),Q=sorted(q),U=sorted(u)))
        assert len(selected)==mult
        cases.extend(selected)
    assert len(cases)==data['Zweige'][side]['Offen']
    return cases
