"""N79: transitive tables, partial derivative from exact action difference."""
from fractions import Fraction as Q
from collections import Counter

t = (Q(-5,4), 0, 1, 2, 3, 4, 5, 6, 7, 4, 5, 6, 7)
z = Q(1062,137)
arms = (range(5,9),range(9,13))
edges = [(i,j) for a in arms for i in a for b in arms if a != b
         for j in b if t[i]<t[j]]
assert len(edges)==12
catalog = Counter()
zeros, residuals = [], []
def scan(m):
    future = [set(range(i+1,13)) if i < 5 else
              set(range(i+1,9 if i<9 else 13)) for i in range(13)]
    for k,(i,j) in enumerate(edges):
        if m & (1<<k):
            future[i].add(j)
    if any(not future[j].issubset(row) for row in future for j in row):
        return
    catalog['transitive'] += 1
    weight = {}
    terms = {}
    for j in range(4,13):
        past = {i for i in range(13) if j in future[i]}
        terms[j] = {i:(1,-9,16,-8)[n] for i in past
                    if (n:=len(future[i] & past))<4}
        d = sum(c*(t[j]-t[i])**2 for i,c in terms[j].items())
        weight[j] = (531+z*d)/4096
    def action(h):
        u = list(t)
        u[4] += h
        return -sum(weight[j]*sum(c*(u[j]-u[i])**2
                    for i,c in row.items()) for j,row in terms.items())/2
    r = action(Q(1,2))-action(-Q(1,2))
    if not r:
        catalog['formal zero'] += 1
    if not all(0<w<1 for w in weight.values()):
        return
    catalog['admissible'] += 1
    if r:
        residuals.append(abs(r))
        catalog['positive' if r>0 else 'negative'] += 1
    else:
        zeros.append(m)

for m in range(1<<len(edges)):
    scan(m)
print(sorted(catalog.items()))
print('zero masks',zeros,'min positive magnitude',min(residuals))
assert zeros==[0]
assert catalog==Counter(transitive=196,admissible=37,positive=36,**{"formal zero":1})
assert min(residuals)==Q(694017,280576)
assert Q(1,2)/(1+Q(1,4)) > 3*Q(1,8)
print('PASS N79 | 4096 masks | chi(1/2) >= 2/5 > 3/8 >= 3 chi(1/8)')
