# SPDX-License-Identifier: Apache-2.0
"""N25. Local observations, output symmetries and conservative probe transport."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, permutations
from math import lcm
from pathlib import Path

if not __debug__:
    raise SystemExit("Run without -O")


def grow(m, d):
    """Every edge produces one child. Two children are adjacent iff they share a parent."""
    n = m - d
    edges = {frozenset((v, (v+1) % n)) for v in range(n)}
    edges.update(frozenset((v, v+1)) for v in range(n-1, m-1))
    parents = {v: frozenset() for v in range(m)}
    levels = [list(parents)]
    for _ in range(5):
        siblings = defaultdict(list)
        level = []
        for pair in sorted(edges, key=sorted):
            x = len(parents)
            parents[x] = pair
            level.append(x)
            for p in pair:
                siblings[p].append(x)
        levels.append(level)
        edges = {frozenset(e) for s in siblings.values() for e in combinations(s, 2)}
    return parents, levels


def reconstruct(parents, levels):
    """Rebuild undirected adjacency, next-child index and parent-sharing groups."""
    graphs = []
    ports = {}
    born = {}
    for i, level in enumerate(levels):
        g = {x: set() for x in level}
        if i == 0:
            pairs = [parents[x] for x in levels[1]]
        else:
            families = defaultdict(list)
            for x in level:
                for p in parents[x]:
                    families[p].append(x)
            pairs = [pair for family in families.values() for pair in combinations(family, 2)]
        for x, z in pairs:
            g[x].add(z)
            g[z].add(x)
        graphs.append(g)
        if i:
            for x in level:
                assert parents[x] not in born
                born[parents[x]] = x
                ports[x] = {p: set() for p in parents[x]}
                for z in g[x]:
                    p, = parents[x] & parents[z]
                    ports[x][p].add(z)
                assert all(len(ports[x][p]) == len(graphs[i-1][p])-1 for p in parents[x])
            assert len(level)*2 == sum(map(len, graphs[i-1].values()))
    return graphs, ports, born


def cone(x, u, v, parents, initial):
    """Canonical code. Root first, then marked and other parent.
    For every other vertex both unseen parents may exchange their numbers.
    A previously seen parent has a prescribed number. Traverse every unresolved tie.
    """
    def encode(order, ids, j):
        rows = []
        while j < len(order):
            y = order[j]
            if not parents[y]:
                rows.append((initial[y],))
            else:
                new = [p for p in parents[y] if p not in ids]
                if len(new) == 2:
                    a, b = new
                    n = len(order)
                    rows.append((n, n+1))
                    return tuple(rows) + min(encode(order+[c, d], {**ids, c:n, d:n+1}, j+1)
                                             for c, d in ((a,b), (b,a)))
                for p in new:
                    ids[p] = len(order)
                    order.append(p)
                rows.append(tuple(sorted(ids[p] for p in parents[y])))
            j += 1
        return tuple(rows)
    return encode([x,u,v], {x:0,u:1,v:2}, 0)


def kernels(x, g, ports):
    """A partner z specifies the future child {x,z}. Current layer suffices."""
    ns = g[x]
    assert ns
    unit = {z:F(1,len(ns)) for z in ns}
    den = sum(len(g[z]) for z in ns)
    weighted = {z:F(len(g[z]),den) for z in ns}
    singles = [z for block in ports[x].values() if len(block)==1 for z in block]
    select = {singles[0]:F(1)} if len(singles)==1 else unit
    assert all(sum(row.values()) == 1 and min(row.values()) > 0 for row in (unit,weighted,select))
    return unit, weighted, select


def evaluate(parents, levels, k, structure):
    gs, ports, born = structure
    initial = {x:(len(ns)-2)**2 for x, ns in gs[0].items()}  # twice N19 charge
    edges, origin = [], {}
    for i,g in enumerate(gs):
        inside = {x for x,ns in g.items() if (len(ns)>2 if k else len(ns)!=2)}
        cut = {frozenset((u,v)) for u in inside for v in g[u] if v not in inside}
        edges.append(cut)
        if i < 5:
            for e in cut:
                u, = e & inside
                v, = e - inside
                origin[born[e]] = (u,v)
    maps, local, rows = [], {}, {}
    for j in range(1,6):
        old = [born[e] for e in edges[j-1]]
        options = {x:{z for z in gs[j][x] if frozenset((x,z)) in edges[j]} for x in old}
        matches = []
        if len(old) == len(edges[j]):
            matches = [dict(zip(old,order)) for order in permutations(edges[j])
                       if all(x in f for x,f in zip(old,order))]
        assert len(matches) <= 1
        if matches:
            assert all(len(a)==1 for a in options.values())
        maps.append(int(bool(matches)))
        if j == 5:
            break
        for x in old:
            u,v = origin[x]
            a,b = ports[x][u], ports[x][v]
            good = options[x]
            context = cone(x,u,v,parents,initial)
            local[x] = (context, len(a), len(b), len(good & a), len(good & b))
            rows[x] = kernels(x,gs[j],ports)
            if matches:
                f = matches[0][x]
                z, = f-{x}
                y = born[f]
                assert y in origin
                if all(maps):
                    assert b == {z} and origin[y][0] == x
                    assert rows[x][2] == {z:F(1)}
    return gs, ports, born, edges, origin, tuple(maps), local, rows


def transport(start, r, gs, ports, born):
    """Trace one tag even beyond its first departure. Only positive entries stored."""
    supply = {start:F(1)}
    account = dict(supply)
    flows = {}
    for g in gs[1:5]:
        for x in g.keys() & account.keys():
            for z,p in kernels(x,g,ports)[r].items():
                y = born[frozenset((x,z))]
                f = account[x]*p
                flows[x,y] = f
                account[y] = account.get(y,F())+f
    return supply, account, flows


def balanced(supply, account, flows, terminal):
    inc, out = Counter(supply), Counter({x:account[x] for x in account.keys() & terminal})
    for (x,y),f in flows.items():
        if f <= 0:
            return False
        inc[y] += f
        out[x] += f
    return inc == account == out


def cutcheck(supply, account, flows, terminal, order):
    # DFS postorder is topological. Skip nodes with no change of a positive frontier.
    inc, out = defaultdict(list), defaultdict(list)
    for (x,y),f in flows.items():
        assert order[x] < order[y]
        inc[y].append((x,y))
        out[x].append((x,y))
    frontier = {}
    scale = lcm(*(f.denominator for f in flows.values()))
    def integral(f):
        assert scale % f.denominator == 0
        return f.numerator*(scale // f.denominator)
    amount = 0
    for x in sorted(account,key=order.get):
        amount += scale*supply.get(x,0)
        for edge in inc[x]:
            del frontier[edge]
        for edge in out[x]:
            frontier[edge] = integral(flows[edge])
        if x in terminal:
            frontier[x,None] = integral(account[x])
        assert sum(frontier.values()) == amount
    assert amount == sum(frontier.values()) == scale
    return len(account)


def topo(parents):
    order = {}
    def visit(x):
        if x not in order:
            for y in sorted(parents[x],reverse=True):
                visit(y)
            order[x] = len(order)
    for x in reversed(parents):
        visit(x)
    return order


def report_classes(obs,k,mode):
    """Permutations within each observed block are independent automorphisms."""
    result = Counter()
    for signature, records in obs.items():
        sizes = signature[1:]
        safe = [i for i,n in enumerate(sizes) if n and all(rec[0][i]==n for rec in records)]
        det = sum(sizes[i]==1 for i in safe)
        fixed = sizes.count(1)
        result['classes'] += 1
        result['observations'] += len(records)
        result['with_fixed_output'] += int(fixed > 0)
        result['unique_safe_det'] += int(det==1)
        result['multiple_safe_det'] += int(det>1)
        result['safe_stochastic'] += int(bool(safe))
        result['unique_safe_stochastic'] += int(len(safe)==1)
        result['empty_target_somewhere'] += int(any(not sum(rec[0]) for rec in records))
        result['only_partial_targets'] += int(not safe and all(sum(rec[0]) for rec in records))
        result['all_full5_observations_safe'] += sum(rec[1] for rec in records) if safe else 0
        result['full5_observations_unsafe'] += sum(rec[1] for rec in records) if not safe else 0
        # Enumerate the union of all transports of an observation to canonical ports.
        common = {(i,j) for i,n in enumerate(sizes) for j in range(n)}
        for counts, *_ in records:
            for i, n in enumerate(sizes):
                for p in permutations(range(n)):
                    good = set(p[:counts[i]])
                    common.difference_update((i,j) for j in range(n) if j not in good)
        assert common == {(i,j) for i in safe for j in range(sizes[i])}
    print('classes', k, mode, sorted(result.items()))
    for signature, records in sorted(obs.items()):
        pattern = Counter((hits, full) for hits,full,*_ in records)
        print('class',k,mode,signature, sorted(pattern.items()))


def main():
    assert sha256(Path(__file__).with_name('Plan.md').read_bytes()).hexdigest() == '456af311b6024e3cd98013f2d6d2f288ecd5c15eaadc11b43fc65f3f84221e58'
    stats = [Counter(),Counter()]
    obs = [[defaultdict(list),defaultdict(list)] for _ in range(2)]
    print('m d k | five matches | cut sizes | probes | kept on four-step bijections U H S | checks')
    for m in (12,24,48,96):
        for d in range(m-3):
            parents,levels = grow(m,d)
            order = topo(parents)
            rename = {x:-13*x-7 for x in parents}
            alt = {rename[x]:frozenset(rename[p] for p in parents[x]) for x in reversed(parents)}
            ll = [[rename[x] for x in reversed(L)] for L in levels]
            base = reconstruct(parents,levels)
            renamed = reconstruct(alt,ll)
            for k in (0,1):
                gs,ports,born,edges,origin,maps,local,rows = evaluate(parents,levels,k,base)
                other = evaluate(alt,ll,k,renamed)
                assert other[5] == maps
                assert other[6] == {rename[x]:data for x,data in local.items()}
                assert other[7] == {rename[x]:tuple({rename[z]:f for z,f in row.items()} for row in rules)
                                    for x,rules in rows.items()}
                st = stats[k]
                starts = {born[e] for e in edges[0]}
                assert bool(starts) == bool(d)
                if not d:
                    assert all(maps) and not any(edges) and not local
                    st['empty'] += 1
                else:
                    st['defect'] += 1
                    st['full5'] += int(all(maps))
                    st['full4'] += int(all(maps[:4]))
                    st['prefix_'+''.join(map(str,maps))] += 1
                layer = {x:j for j,g in enumerate(gs) for x in g}
                for x,(context,a,b,ha,hb) in local.items():
                    obs[k][0][context,a+b].append(((ha+hb,),bool(all(maps)),m,d))
                    obs[k][1][context,a,b].append(((ha,hb),bool(all(maps)),m,d))
                    st['sizes_'+str((a,b,ha,hb))] += 1
                    st['other_parent_unique'] += int(b==1)
                    st['other_parent_none'] += int(b==0)
                    st['other_parent_many'] += int(b>1)
                    st['other_parent_succeeds'] += int(b==hb==1)
                    st['local_select_succeeds'] += int(all(frozenset((x,z)) in edges[layer[x]] for z in rows[x][2]))
                losses = [[],[],[]]
                checks = 0
                for start in starts:
                    st['probes'] += 1
                    for r in range(3):
                        supply,account,flow = transport(start,r,gs,ports,born)
                        assert balanced(supply,account,flow,gs[-1].keys())
                        checks += cutcheck(supply,account,flow,gs[-1].keys(),order)
                        broken = flow.copy()
                        broken.pop(next(iter(broken)))
                        assert not balanced(supply,account,broken,gs[-1].keys())
                        st['rejected'] += 1
                        if all(maps[:4]):
                            x,keep = start,F(1)
                            for j in range(1,5):
                                e, = [f for f in edges[j] if x in f]
                                z, = e-{x}
                                y = born[e]
                                assert x == origin[y][0]
                                keep *= rows[x][r].get(z,F())
                                assert account.get(y,F()) >= keep
                                x = y
                            losses[r].append(keep)
                            if all(maps):
                                st['full5_'+str(r)+'_'+str(keep)] += 1
                            if r==2:
                                assert keep==1
                st['checks'] += checks
                def show(group):
                    return ','.join(f'{q}x{n}' for q,n in sorted(Counter(group).items())) or '-'
                print(m,d,k,'|',''.join(map(str,maps)),'|',*map(len,edges),'|',len(starts),'|',*map(show,losses),'|',checks)
    assert [s['full5'] for s in stats] == [129,132]
    assert stats[1]['full5_0_1/81'] == 396
    for k,st in enumerate(stats):
        print('summary',k,sorted(st.items()))
        for mode,groups in enumerate(obs[k]):
            report_classes(groups,k,mode)
    print('PASS N25 | finite local observations | conditional rule only | P3 HOLD')


if __name__ == '__main__':
    main()
