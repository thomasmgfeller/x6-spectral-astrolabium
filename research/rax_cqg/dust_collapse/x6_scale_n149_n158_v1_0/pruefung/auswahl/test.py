# SPDX-License-Identifier: Apache-2.0
"""Rückschluss aus den 18 alten Armlasten, ganzzahlig und ohne Symmetrievorgabe."""
from itertools import product
from math import factorial, prod
from collections import Counter

if not __debug__:
    raise SystemExit("Ohne -O starten.")
# Ränge 5..9. Gewichte in Einheiten z/8192.
I = ((0,0,1,0,1),(0,0,2,2,0),(1,2,0,2,1),(0,2,2,0,0),(1,0,1,0,0))
II = ((0,0,0,2,0),(0,2,0,0,2),(0,0,6,0,0),(2,0,0,2,0),(0,2,0,0,0))
def gew(i,j):
    return 29+4*(i+j)

def zeilen(m):
    return tuple(sum(gew(i,j)*x for j,x in enumerate(row)) for i,row in enumerate(m))

def last(m):
    c = (1,-9,16,-8)
    return [(10-k)*sum(c[5+i-k]*v for i,v in enumerate(zeilen(m))
                        if 0 <= 5+i-k < 4) for k in range(1,10)]

def moeglich(i, j, rest):
    if j == 5:
        if rest == 0:
            yield ()
        return
    w = gew(i,j)
    for n in range(rest//w+1):
        for end in moeglich(i, j+1, rest-n*w):
            yield (n,)+end

def spitzen(m):
    return sorted(gew(i,j) for i,row in enumerate(m) for j,x in enumerate(row)
                  for _ in range(x))

ziel = zeilen(I)
auswahl = [list(moeglich(i,0,v)) for i,v in enumerate(ziel)]
loesungen = [m for m in product(*auswahl) if zeilen(zip(*m)) == ziel]
print('Zeilensummen', ziel, 'Optionen', [len(a) for a in auswahl],
      'Produkte', prod(map(len,auswahl)), 'Treffer', len(loesungen))
print('mit gleicher Gewichtsliste', sum(spitzen(m) == spitzen(I) for m in loesungen))
III = ((0,0,1,0,1),(0,1,0,3,0),(1,0,4,0,1),(0,3,0,1,0),(1,0,1,0,0))
assert len(loesungen)==3 and set(loesungen)=={I,II,III}
assert spitzen(I)==spitzen(II)!=spitzen(III)

from fractions import Fraction as Q
z = Q(1062,137)
def delta(m, a, b, nach):
    """Zuwachs bei den Verschiebungen a,b der achten Uhren. Alte Terme fallen weg."""
    S = 0
    for i,row in enumerate(m,5):
        for j,n in enumerate(row,5):
            D = sum(c*(10-k+h-(x if k-h==8 else 0))**2
                    for k,x in ((i,a),(j,b)) for h,c in enumerate((1,-9,16,-8)))
            w0 = z*gew(i-5,j-5)/8192
            w = Q(1,8)+(19+z*D)/4096 if nach else w0
            assert 0 < w < 1
            if a==b==0: assert w == w0
            S += n*(1024*(w-Q(1,8))**2-w*(19+z*D)/2)
    return S

for label,m,aut,antwort in [('I',I,128,0),('II',II,92160,-8),('III',III,1728,-4)]:
    assert last(m)==last(I)==last(tuple(zip(*m)))
    assert m == tuple(zip(*m))
    assert 2*prod(factorial(x) for row in m for x in row) == aut
    assert len(spitzen(m)) == 18 and sum(v*v for v in spitzen(m)) == 36834
    S = delta(m,0,0,True)
    assert S == Q(39088750887,153755648)
    print("Matrix",label,"/".join("".join(map(str,row)) for row in m))
    print(label,'Gewichte', sorted(Counter(spitzen(m)).items()),'Aut',aut,'S',S)
    for h,nach in product((Q(1,64),Q(1,256),Q(1,1024)),(False,True)):
        mixed = sum(i*j*delta(m,i*h,j*h,nach) for i,j in product((-1,1),repeat=2))/(4*h*h)
        assert mixed * 2048/z**2 == (antwort if nach else 0)
    print(label,'A8 B8 normiert',0,antwort)
print('PASS N154 | 3528 Produkte | 3 Matrizen | 2 mit identischer Gewichtsliste')

# Worst-case additive noise on each of the four action readings.
for h in (Q(1,64),Q(1,256),Q(1,1024)):
    grenze = h*h*z*z/1024
    print('h',h,'Grenze je Ablesung',grenze,'ca.',format(float(grenze),'.6g'))
