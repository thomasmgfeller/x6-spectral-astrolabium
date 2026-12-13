"""Classical sequential growth with exact rational transition and stopping weights."""
from collections import Counter,defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from math import comb
from ordnung import bits,future,ideals,induce,isomorphisms,join,maxima,shape

MODELS=('p=1/2','p=1/3','harmonisch')
SIZES=(23,25,26)

@lru_cache(maxsize=None)
def lam(r,m,model):
    def coupling(i):
        if model=='harmonisch':
            return Q(1,i+1)
        p=Q(model[2:])
        return (p/(1-p))**i
    return sum(comb(r-m,i-m)*coupling(i) for i in range(m,r+1))


@lru_cache(maxsize=None)
def step(n,r,m,model):
    answer=lam(r,m,model)/lam(n,0,model)
    if model.startswith('p='):
        p=Q(model[2:])
        assert answer==p**m*(1-p)**(n-r)
    return answer


def signature(order,past):
    return len(order),past.bit_count(),len(maxima(order,past))


@lru_cache(maxsize=1024)
def normalization(order):
    counts=Counter(signature(order,s) for s in ideals(order))
    n=len(order)
    # Compare every coefficient of t_i, independently of any numerical choice.
    for i in range(n+1):
        numerator=sum(mult*comb(r-m,i-m) for (_,r,m),mult in counts.items() if m<=i<=r)
        assert numerator==comb(n,i)
    for model in MODELS:
        assert sum(mult*step(*row,model) for row,mult in counts.items())==1
    return counts


def reverse_paths(seed,target,marked):
    fixed=len(seed) if marked else 0
    def paths(state):
        if len(state)==len(seed):
            return Counter({():1}) if isomorphisms(seed,state,fixed) else Counter()
        result=Counter()
        for v,above in enumerate(future(state)):
            if above or v<fixed:
                continue
            small=induce(state,[j for j in range(len(state)) if j!=v])
            sig=(len(small),state[v].bit_count(),len(maxima(state,state[v])))
            for prefix,count in paths(small).items():
                result[prefix+(sig,)]+=count
        return result
    raw=paths(target)
    aut_start=isomorphisms(seed,seed,fixed)
    aut_end=isomorphisms(target,target,fixed)
    paths_count={}
    for sig,mult in raw.items():
        count=Q(mult*aut_start,aut_end)
        assert count.denominator==1
        paths_count[sig]=int(count)
    return paths_count,dict(aut_start=aut_start,aut_ende=aut_end,loeschfolgen=sum(raw.values()))


def backward_classes(seed,target):
    """Candidate unlabeled stage classes, before checking reachability from the seed."""
    classes={len(target):[target]}
    for n in range(len(target),len(seed),-1):
        small=[]
        for obj in classes[n]:
            for i,above in enumerate(future(obj)):
                if above:
                    continue
                parent=induce(obj,[j for j in range(n) if j!=i])
                if not any(isomorphisms(parent,existing) for existing in small):
                    small.append(parent)
        classes[n-1]=small
    assert any(isomorphisms(seed,obj) for obj in classes[len(seed)])
    return classes


def forward_paths(seed,target):
    stages=backward_classes(seed,target)
    layer={seed:Counter({():1})}
    for n in range(len(seed),len(target)):
        candidates=defaultdict(list)
        for obj in stages[n+1]:
            candidates[shape(obj)].append(obj)
        next_layer=defaultdict(Counter)
        for src,prefixes in layer.items():
            normalization(src)
            for past in ideals(src):
                new=src+(past,)
                for obj in candidates.get(shape(new),()):
                    if isomorphisms(new,obj):
                        sig=signature(src,past)
                        for history,count in prefixes.items():
                            next_layer[obj][history+(sig,)]+=count
                        break
        layer=next_layer
    return layer[target]


def project(old,large):
    assert induce(large,list(range(len(old))))==old
    extra=set(range(len(old),len(large)))
    end,=[v for v in extra if not future(large)[v]]
    mates=sorted(extra-{end})
    assert len(mates)==2
    a,b=mates
    assert large[a]==large[b] and large[end]==(large[a]|(1<<a)|(1<<b))
    pair=[induce(large,[i for i in range(len(large)) if i!=x]) for x in mates]
    assert isomorphisms(*pair,fixed=len(old))
    return pair[0],mates,end


def weights(counts,h):
    result={}
    for model in MODELS:
        value=Q()
        for path,mult in counts.items():
            term=Q(mult)
            for row in path:
                term*=step(*row,model)
            value+=term
        result[model]={'bei_festem_H':str(value),'mit_Stopp':str(value/4)}
    return result


def study(prefixes,old,medium,large,independent=True):
    out={}
    for k,prefix in prefixes.items():
        seed=join(prefix,old)
        hist=normalization(seed)
        control=hist[len(seed),2,1]
        assert all(mask < (1<<len(prefix)) for mask in ideals(seed) if signature(seed,mask)[1:]==(2,1))
        row={'kontroll_ideale':control,'kontrolle_bedingt_auf_geburt':{
            m:str(control*step(len(seed),2,1,m)) for m in MODELS},'faelle':{}}
        conditional=[]
        for n,end in zip(SIZES,(old,medium,large),strict=True):
            target=join(prefix,end)
            cases={}
            for marked,name in ((True,'markiert'),(False,'unmarkiert')):
                counts,aut=reverse_paths(seed,target,marked)
                assert counts
                if independent and not marked:
                    assert forward_paths(seed,target)==counts
                    # Reverse every ordering of the input vertex list, including the seed.
                    s=induce(seed,list(reversed(range(len(seed)))))
                    t=induce(target,list(reversed(range(len(target)))))
                    assert reverse_paths(s,t,False)[0]==counts
                cases[name]=dict(**aut,pfade=[dict(schritte=path,vielfachheit=mult) for path,mult in sorted(counts.items())],
                                 gewichte=weights(counts,n-23))
            row['faelle'][str(n)]=cases
        for marking in ('markiert','unmarkiert'):
            distribution={}
            for model in MODELS:
                selected=[Q(row['faelle'][str(n)][marking]['gewichte'][model]['mit_Stopp']) for n in SIZES]
                total=sum(selected)
                assert 0<total<=1
                distribution[model]=dict(rest=str(1-total),bedingt_auf_drei=[str(v/total) for v in selected])
            row['bilanz_'+marking]=distribution
        out[str(k%3)]=row
    return out
