"""Compute root-link residues, intrinsic layers and exact coverage for a finite poset."""
import argparse
from collections import Counter, deque
from fractions import Fraction
from math import comb
import json
from pathlib import Path


def prepare(doc):
    nodes = doc['nodes']
    if not isinstance(nodes, list) or not nodes or any(type(v) not in (str,int) for v in nodes) or len(set(nodes)) != len(nodes):
        raise ValueError('nodes must be a nonempty list of distinct integer or string labels')
    index = {v:i for i,v in enumerate(nodes)}
    if ('edges' in doc) == ('matrix' in doc):
        raise ValueError('supply exactly one of edges and matrix')
    if 'matrix' in doc:
        matrix=doc['matrix']
        if len(matrix)!=len(nodes) or any(len(row)!=len(nodes) or any(type(x) not in (bool,int) or x not in (0,1) for x in row) for row in matrix):
            raise ValueError('matrix must be square and binary, in nodes order')
        edges=[(i,j) for i,row in enumerate(matrix) for j,x in enumerate(row) if x]
    else:
        edges=[(index[x],index[y]) for x,y in doc['edges']]
    if not isinstance(doc.get('sites'),list):raise ValueError('supply sites as a list (possibly empty)')
    sites=[index[v] for v in doc['sites']]
    if len(set(sites))!=len(sites):raise ValueError('duplicate site')
    size=len(nodes)
    direct=[set() for _ in nodes]
    for i,j in edges:direct[i].add(j)
    incoming=[0]*size
    for row in direct:
        for j in row:incoming[j]+=1
    queue=deque(i for i,v in enumerate(incoming) if not v)
    order=[]
    while queue:
        i=queue.popleft();order.append(i)
        for j in sorted(direct[i]):
            incoming[j]-=1
            if not incoming[j]:queue.append(j)
    if len(order)!=size:raise ValueError('order contains a cycle or self-loop')
    future=[set() for _ in nodes];past=[set() for _ in nodes]
    for i in reversed(order):
        for j in direct[i]:
            future[i].add(j);future[i].update(future[j])
        for j in future[i]:past[j].add(i)
    covers=[{j for j in row if not (row & past[j])} for row in future]
    return nodes,sites,order,past,future,covers


def width_certificate(vertices,future):
    """Bipartite maximum matching with alternating-path antichain and chain cover."""
    vertices=set(vertices)
    edges={v:sorted(future[v]&vertices) for v in vertices}
    left={};right={}
    # Each augmenting path increases matching cardinality by one.
    for root in sorted(vertices):
        if root in left:continue
        queue=deque([root]);seen={root};parent={};end=None
        while queue and end is None:
            v=queue.popleft()
            for w in edges[v]:
                if w in parent:continue
                parent[w]=v
                if w not in right:end=w;break
                other=right[w]
                if other not in seen:seen.add(other);queue.append(other)
        while end is not None:
            v=parent[end];prev=left.get(v)
            left[v]=end;right[end]=v;end=prev
    reach_l=vertices-set(left);reach_r=set();queue=deque(sorted(reach_l))
    while queue:
        v=queue.popleft()
        for w in edges[v]:
            if left.get(v)==w or w in reach_r:continue
            reach_r.add(w)
            if w in right and right[w] not in reach_l:
                reach_l.add(right[w]);queue.append(right[w])
    antichain=sorted(reach_l-reach_r);chains=[]
    for v in sorted(vertices-set(right)):
        row=[v]
        while row[-1] in left:row.append(left[row[-1]])
        chains.append(row)
    assert set(x for c in chains for x in c)==vertices and sum(map(len,chains))==len(vertices)
    assert all(b in future[a] for c in chains for a,b in zip(c,c[1:]))
    assert all(not(future[v]&set(antichain)) for v in antichain)
    assert len(antichain)==len(chains)==len(vertices)-len(left)
    return antichain,chains


def coverage(site_masks,target_size,fraction):
    """Count each k-subset once, merging equal (size, union) states."""
    states={(0,0):1}
    for mask in site_masks:
        extra=Counter()
        for (size,covered),number in states.items():
            extra[size+1,covered|mask]+=number
        for key,n in extra.items():states[key]=states.get(key,0)+n
    good=Counter();total=Counter()
    for (k,m),n in states.items():
        total[k]+=n
        if m.bit_count()*fraction.denominator>=target_size*fraction.numerator:good[k]+=n
    out=[]
    for k in range(len(site_masks)+1):
        assert total[k]==comb(len(site_masks),k)
        out.append(dict(k=k,guenstig=good[k],gesamt=total[k],wahrscheinlichkeit=str(Fraction(good[k],total[k]))))
    return out


def analyze(doc,layer_count=5,fraction=Fraction(1)):
    if layer_count<1 or not 0<=fraction<=1:raise ValueError('invalid layer count or coverage threshold')
    nodes,sites,order,past,future,links=prepare(doc)
    names=lambda items:[nodes[i] for i in sorted(items)]
    roots={i for i in order if not past[i]}
    rootlinks=sorted((r,v) for r in roots for v in links[r])
    # An edge counts as seen only if both endpoints are visible in the ideal.
    root_order=sorted(roots);root_masks=[];link_masks=[];local=[]
    for i in sites:
        strict=past[i];ideal=strict|{i}
        def view(visible):
            seen=visible&roots
            if not seen:return dict(wurzeln=[],K_global=None,K_lokal=None,sichtbare_wurzellinks=0)
            h=sum(len(links[r]&visible) for r in seen)
            return dict(wurzeln=names(seen),K_global=sum(len(links[r]) for r in seen)%3,K_lokal=h%3,sichtbare_wurzellinks=h)
        local.append(dict(ort=nodes[i],inklusive=view(ideal),strikt=view(strict)))
        root_masks.append(sum(1<<j for j,r in enumerate(root_order) if r in ideal))
        link_masks.append(sum(1<<j for j,(r,v) in enumerate(rootlinks) if r in ideal and v in ideal))
    depth=[0]*len(nodes)
    for i in order:depth[i]=1+max((depth[j] for j in past[i]),default=0)
    layers=[{i for i in order if depth[i]==j} for j in range(1,max(depth)+1)]
    early=set().union(*layers[:layer_count])
    antichain,chains=width_certificate(early,future)
    return dict(n=len(nodes),relationen=sum(map(len,future)),hasse_links=sum(map(len,links)),
                wurzeln=names(roots),ausgehende_wurzellinks=[[nodes[a],nodes[b]] for a,b in rootlinks],
                valenzsumme=len(rootlinks),phi=len(rootlinks)%3,lokale_lesung=local,
                schichten=[names(row) for row in layers],erste_schichten=layer_count,umfang_frueh=len(early),
                groesste_schicht_frueh=max(len(row) for row in layers[:layer_count]),breite=len(antichain),
                breite_modulo_3=len(antichain)%3,antikettenzeuge=names(antichain),
                kettenzerlegung=[[nodes[v] for v in chain] for chain in chains],
                mindestanteil=str(fraction),ueberdeckung_wurzeln=coverage(root_masks,len(roots),fraction),
                ueberdeckung_wurzellinks=coverage(link_masks,len(rootlinks),fraction))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path,help='JSON with nodes, sites and either edges or a binary matrix')
    parser.add_argument('--layers',type=int,default=5)
    parser.add_argument('--coverage',type=Fraction,default=Fraction(1),help='minimum fraction to cover, e.g. 1 or 2/3')
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input.read_bytes()),args.layers,args.coverage),ensure_ascii=False,indent=2))
