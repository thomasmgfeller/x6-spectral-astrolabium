# SPDX-License-Identifier: Apache-2.0
"""N679–688. Independent finite graph and sensor test. Python 3.12, stdlib."""
from fractions import Fraction as F
from itertools import combinations, permutations
from json import dumps
from pathlib import Path

if not __debug__:
    raise SystemExit("Assertions required")

A, L = F(137, 2), F(280576, 531)
r, q = F(9, 5), F(17, 10)
ell = F('1.65467793842674027029298210556638')
v = F('1.13025358156932349256429537023698')
C = (1, -9, 16, -8)
x = (r - 9*q + 32*ell - 16*v)/8
def mass(t):
    return A+2*((t-r)**2-9*(t-q)**2+32*(t-ell)**2-16*(t-v)**2)
M = mass(x)
d = M*(x-r)
assert 0 < M < L and F('37.60') < d < F('37.61')
# N619 kernel rectangle. Absolute errors at fixed x are bounded via
# |a²−b²| <= 4|a−b| when both time differences have magnitude <2.
de, dv = F('4e-23'), F('1e-23')
dx = (32*de+16*dv)/8
assert max(abs(x-z) for z in (r,q,ell,v)) + dx + de < 2
dm = 2*4*(58*dx+32*de+16*dv)
dd = dm*abs(x-r)+(M+dm)*dx
assert dd < F('1e-17')
for value in (d,d/2):
    assert round(value-dd,9) == round(value+dd,9)

def graph(extra=False, shift=F(0), delay=F('0.281865597')):
    """Truncate at h. Only differences in reactions from appended columns."""
    times, parents, past, weights, loads = {}, {}, {}, {}, {}
    def add(j,t,ps=()):
        assert j not in times and all(times[p] < t for p in ps)
        times[j], parents[j] = t, tuple(ps)
        past[j] = set(ps).union(*(past[p] for p in ps))
        # Direct sum over ordered pairs in the open interval.
        n = {i:sum(i in past[k] for k in past[j]) for i in past[j]}
        factors = {i:C[k] for i,k in n.items() if k < 4}
        m = A+sum(c*(t-times[i])**2 for i,c in factors.items())
        if j.endswith(('r','q')) or j.startswith(('X','Z')):
            weights[j] = m/L
            assert 0 < m < L
        loads[j] = F(0)
        if j.startswith(('X','Z')):
            for i,c in factors.items():
                f = m*c*(t-times[i])
                loads[i] += f
                loads[j] -= f
        return m
    for side in 'LR':
        for branch in 'ABC':
            prefix = side + branch
            add(prefix+'h',F(1,4))
            for k in '01':
                add(prefix+'k'+k,v,[prefix+'h'])
                add(prefix+'l'+k,ell,[prefix+'k'+k])
            add(prefix+'q',q,[prefix+'l0',prefix+'l1'])
            add(prefix+'r',r,[prefix+'q'])
    use = 'ABCAB' if extra else 'ABCA'
    seen = ['X1','X2','X4']
    for k,b in enumerate(use,1):
        name = 'X'+str(k)
        t = x + (shift if name in seen else 0)
        assert add(name,t,[s+b+'r' for s in 'LR']) == mass(t)
    counts = tuple(use.count(b) for b in 'ABC')
    if not shift:
        assert all(f == 0 for i,f in loads.items() if i.startswith('X'))
        for s in 'LR':
            for b,n in zip('ABC',counts):
                assert loads[s+b+'r'] == d*n
                assert loads[s+b+'q'] == -9*M*(x-q)*n
    old_b = loads['LBr']
    mz = add('Z',x+delay,seen+['LCr','RCr'])
    assert sum(loads.values()) == 0
    view = {i:(times[i],parents[i],weights.get(i)) for i in past['Z']|{'Z'}}
    return view, counts, old_b, loads, mz

def witness(h,D):
    a,b = graph(False,h,D),graph(True,h,D)
    assert a[0] == b[0] and a[1] == (2,1,1) and b[1] == (2,2,1)
    assert a[1][1] == min(a[1]) and b[1][1] != min(b[1])
    assert b[2]-a[2] == b[3]['LBr']-a[3]['LBr'] == d
    assert a[3]['LBr']-a[2] == -9*a[4]*(x+D-r) < -350
    assert a[4] == b[4] and abs(a[3]['Z']) < F('0.00001')
    assert abs(a[3]['X1']) < F('0.00001') if h else 9 < a[3]['X1'] < 10
    return dict(visible_predecessors_in_fragment=len(a[0])-1,
                reader_shift_r_B=fmt(a[3]['LBr']-a[2]),
                mass_Z=fmt(a[4]), RX1=fmt(a[3]['X1']), RZ=fmt(a[3]['Z']),
                delta_R_B_between_histories=fmt(d), views_identical=True)

def fmt(x):
    z = round(x*10**9)
    return ('-' if z < 0 else '') + str(abs(z)//10**9)+'.'+str(abs(z)%10**9).zfill(9)

def profiles(t):
    a,b = divmod(t,3)
    return sorted(set(permutations([a+1]*b+[a]*(3-b))))

states = [l+rgt for t in range(112) for l in profiles(t) for rgt in profiles(t)]
assert len(states) == len(set(states)) == 704
def restore(left, right):
    n,b,c = left
    full = (n, n+(b-n+1)%3-1, n+(c-n+1)%3-1)
    m = sum(full)//3
    p,q0 = (m+(residue-m)%2 for residue in right)
    return full+(p,q0,sum(full)-p-q0)
messages = set()
for s in states:
    msg = (s[0],s[1]%3,s[2]%3,s[3]%2,s[4]%2)
    assert restore(msg[:3], msg[3:]) == s
    messages.add(msg)
    for n in s:
        for eps in (-1,1):
            assert round((n*d+eps*F('18.8'))/d) == n
assert len(messages) == 704
projections = {}
for size in range(7):
    for idx in combinations(range(6),size):
        code = {tuple(s[k] for k in idx) for s in states}
        projections[''.join('ABCabc'[k] for k in idx) or '-'] = len(code)
        assert len(code) == [1,38,112,260,482,704,704][size]
assert len(projections) == 64
result = dict(states=len(states), compressed_messages=len(messages),
              unordered_profiles=len({(tuple(sorted(s[:3])),tuple(sorted(s[3:]))) for s in states}),
              projection_sizes=projections, step_r=fmt(d), step_q=fmt(-9*M*(x-q)),
              sharp_radius_open=fmt(d/2), original=witness(F(0), F('0.281865597')),
              shifted=witness(F('0.013505178'), F('2.954953454')-x))
assert result['unordered_profiles'] == 112
Path('speicher.json').write_text(dumps(result,sort_keys=True,indent=2)+'\n',encoding='utf8')
