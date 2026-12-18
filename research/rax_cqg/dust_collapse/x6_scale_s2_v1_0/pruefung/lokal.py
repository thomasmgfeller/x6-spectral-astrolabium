# SPDX-License-Identifier: Apache-2.0
"""Quellen und Anschlüsse aus dem bis zum Ziel verfügbaren Ordnungspräfix."""
from versuch import EPS, GAMMA, LAMBDA, A, P, only, rule
from fractions import Fraction as Q
from random import Random

def receive(vertices,edges,tags,time):
    # Die Tags beschreiben allein die drei Anfangsorte und die beiden Steller.
    # Zeitabfrage ausschliesslich für das an einem Empfänger zusammentreffende Paar.
    past={i:set() for i in vertices}
    for u,v in edges:past[v].add(u)
    loc={};delta={};sample=[]
    for j in sorted(vertices,key=lambda i:len(past[i])):
        par=past[j].difference(*(past[i] for i in past[j]))
        typ=sorted(loc[i] for i in par)
        label=tags.get(j,'frei')
        if label=='frei':
            if typ==['Start']:label='Zwilling'
            elif typ==['A2']:label='U'
            elif typ==['A1','Zwilling','Zwilling']:label='Q'
            elif typ==['U']:
                label='Träger'
                delta[only(par),j]=-EPS
            elif typ==['Träger','Zwilling','Zwilling']:
                label='Leser'
                carrier=only(i for i in par if loc[i]=='Träger')
                twins=par-{carrier}
                delta[carrier,j]=-EPS
                sample.append((frozenset(twins),j))
                if time is not None:
                    if len({time[i] for i in twins})<2:raise ValueError("Zeitgleichheit")
                    delta[min(twins,key=time.__getitem__),j]=-EPS
        for i in par:
            if loc[i]=='Leser' and label=='Steller2':delta[i,j]=-EPS
            if loc[i]=='Q':delta[i,j]=-GAMMA if label=='Steller2' else LAMBDA
        loc[j]=label
    return loc,delta,set(sample)

def test(models):
    log={}
    for n in (25,26):
        E=set(map(tuple,models[str(n)]['E']))
        V=set(range(n))
        tags=dict(zip((*A,*P),('Start','A1','A2','Steller1','Steller2')))
        t={17:Q(-1),20:Q(1)}
        past={j:{i for i,k in E if k==j} for j in V}
        assert past[3]==past[15]=={0,1,2}
        ideals={frozenset()}
        for j in sorted(V,key=lambda i:len(past[i])):
            ideals|={X|{j} for X in ideals if past[j]<=X}
        assert len(ideals)=={25:470,26:506}[n]
        for sign in [1,-1]:
            times={i:sign*t[i] for i in t}
            loc,c,pair=receive(V,E,tags,times)
            assert c==rule(E,A,P,times)
            assert pair=={(frozenset(t),18)}
            assert {i for i in V if loc[i] in ('U','Zwilling','Q')}=={15,17,20,22}
            assert receive(V,E,tags,None)[2]==pair
            for X in ideals:
                assert all(past[i]<=X for i in X)
                restrict=lambda d:{i:v for i,v in d.items() if i in X}
                res=receive(X,{e for e in E if e[1] in X},restrict(tags),restrict(times))
                assert res==(restrict(loc),{e:v for e,v in c.items() if e[1] in X},
                             {i for i in pair if i[1] in X})
            rng=Random(n+sign)
            for _ in range(20):
                labels=list(range(60,60+n));rng.shuffle(labels)
                rename=lambda d:{labels[i]:v for i,v in d.items()}
                loc2,c2,p2=receive(set(labels),{(labels[i],labels[j]) for i,j in E},rename(tags),rename(times))
                assert loc2==rename(loc) and c2=={(labels[i],labels[j]):v for (i,j),v in c.items()}
                assert p2=={(frozenset([labels[17],labels[20]]),labels[18])}
        log[n]={'past_closed_sets':len(ideals),'prefix_tests':2*len(ideals),'permutations':40}
    return log
