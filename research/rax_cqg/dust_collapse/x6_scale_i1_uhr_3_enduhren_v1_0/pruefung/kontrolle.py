# SPDX-License-Identifier: Apache-2.0
"""Frühe Regel gegen den Boxbeweis und zehn Fälle aus I1.16."""
from pathlib import Path
import sys
if not __debug__: raise SystemExit('Ohne -O ausführen.')
root=Path(__file__).resolve().parent
sys.path[:0]=[str(root),str(root/'lokal19')]
from geburt import uhr
from lokal import schalte,interpolation,Q

for s in (-1,1):
    for i in range(1001):
        D=1941+Q(7*i,4000)
        j=schalte('L',D,s,0)[2]
        d,z,t=uhr(s,j)
        assert d==D and z==interpolation(s,D) and t==Q(19,6)+z/2**21
        if i in (0,500,1000):print('s,D,j2,Z,t3',s,D,j,z,t)
    for D in (Q('1939.25'),Q('1944.5')):
        try:uhr(s,schalte('L',D,s,0)[2])
        except ValueError:pass
        else:raise AssertionError('Sperre ausserhalb der geprüften Domäne')
print('PASS | 2002 Abgleiche der isolierten Regel, vier Bereichsprüfungen.')
p=root/'ref'/'ref'/'ref'/'X6_SCALE_I1_16.html'
raw=p.read_text(encoding='utf-8').split('<script id="data" type="text/plain">')[1].split('</script>')[0]
pairs={a:(int(b[4]),int(b[6])) for a,*b in map(str.split,raw.strip().splitlines())}
order=sorted(pairs,key=lambda k:pairs[k][1])
assert order=='22 23 12 02 33 13 03 11 01 00'.split()
assert all(pairs[x][1]+1<pairs[y][1] for x,y in zip(order,order[1:]))
assert max(t[1]+1 for t in pairs.values())<8411*10**15
assert min(abs(a[0]-b[0])-1 for a in pairs.values()for b in pairs.values() if a!=b)>3841*10**4
assert (max(t[0] for t in pairs.values())-min(t[0] for t in pairs.values())-1)>2*47636*10**4
print('PASS | T aufsteigend',*order,'| maximale Enduhr < 8.411 | Minimaxfehler > 4.7636e-10')
