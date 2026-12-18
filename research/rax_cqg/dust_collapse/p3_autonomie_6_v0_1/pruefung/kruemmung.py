# SPDX-License-Identifier: Apache-2.0
"""Variante A. Mindestabweichung der Zusatzreaktion an 1 vom linearen Verlauf.
Neben modell.py, intervalle.py und Modell.json legen oder deren Ordner angeben.
Python ohne -O und ohne Drittbibliotheken starten.
"""
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Bitte ohne -O starten.")
if __name__=='__main__':
    sys.path.insert(0,str(Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent))
from modell import graph, boxes, grid, Z, S, R, SCALE, w7, Q, I
# Numerisch vorgeschlagene Multiplikatoren in Millionsteln. Nur die rationale
# Nachprüfung zählt. Die ersten drei Einträge werden unten exakt eingesetzt.
CERT = \
[['H', 25, -32, 32, [-1000000, 2000000, -1000000, 0, -119484493, -91981972, -119484493, 0, 0, 0, 0, -32893099, -32264449, 30291222, 6295133, -11258513, -134701453, 164756086, 30303964, 44170150, 0, -81755235, -81755235, -1000000000, 0]],
['G', 25, -6, 6, [-1000000, 2000000, -1000000, 0, -119503306, -93024962, -119503306, 0, 0, 0, 0, -33074545, -32182863, 30381960, 4216543, -11197497, -134786866, 165270661, 26257496, 45263133, 0, -76636999, -76636999, -1000000000, 0]],
['G', 26, -6, -1, [-1000000, 2000000, -1000000, 0, -119503306, -93030295, -119503306, 0, 0, 0, 0, -33075488, -32162596, 30382448, 4196066, -11202624, -134782152, 165296724, 26069104, 45164417, 0, 322291342, -76319036, -46648950, -46648950, 0]],
['G', 26, 1, 6, [-1000000, 2000000, -1000000, 0, -119508372, -93030491, -119508372, 0, 0, 0, 0, -33074744, -32162297, 30381195, 4204568, -11204464, -134786063, 165298520, 26025136, 45113875, 0, 322320428, -76233505, -46659058, -46659058, 0]],
['H', 26, -32, -17, [-1000000, 2000000, -1000000, 0, -119484493, -91988062, -119484493, 0, 0, 0, 0, -32894175, -32116511, 30291780, 6211526, -11272382, -134690474, 164959645, 29789385, 43897668, 0, 318143136, -80810319, -45134307, -45134307, 0]],
['H', 26, -16, -1, [-1000000, 2000000, -1000000, 0, -119496070, -91977335, -119496070, 0, 0, 0, 0, -32890520, -32115070, 30287908, 6252666, -11270967, -134705018, 164967040, 29842925, 43889423, 0, 318100390, -80897970, -45076509, -45076509, 0]],
['H', 26, 1, 16, [-1000000, 2000000, -1000000, 0, -119508372, -91979322, -119508372, 0, 0, 0, 0, -32889000, -32114374, 30285020, 6270240, -11275139, -134714799, 164972149, 29746129, 43772826, 0, 318168564, -80703248, -45096664, -45096664, 0]],
['H', 26, 17, 32, [-1000000, 2000000, -1000000, 0, -119519953, -91978874, -119519953, 0, 0, 0, 0, -32887160, -32113574, 30282088, 6291310, -11278043, -134725028, 164977473, 29682909, 43682575, 0, 318212293, -80571912, -45100451, -45100451, 0]]]
def test(g,n,k,v):
    b=2+Q(k,S)
    assert b>1
    y=[Q(x,10**6) for x in v]
    y[:3]=[1-b,b,-1]
    assert len(y)==n and all(y[j]==0 for j in (3,7,8,9,10,n-1))
    src,c,out=graph(n)
    assert src[0]==set() and src[1]=={0} and src[2]=={0,1}
    assert c[1]=={0:1} and c[2]=={0:-9,1:1}
    t=[I(Q(a,SCALE),Q(z,SCALE)) for a,z in boxes(g,k,n,[0,4096])]
    # Die ersten drei Zielspalten wurden mit der internen Anfangsreaktion
    # abgezogen. Negativster Beitrag der vier Markenterme.
    fixed={3:Q(1,8),7:w7,n-1:Q(1,2**20)}
    lower=-R*sum(abs(y[j]) for j in Z)
    free=[]
    slopes=[]
    tail=(8,9,10,n-1)
    assert all(j in tail for i in tail for j in out[i])
    for j in range(3,n):
        if j in Z:continue
        a={i:q*(y[i]-y[j]) for i,q in c[j].items()}
        slope=sum(a.values())
        lower_D=(slope*t[j]-sum(v*t[i] for i,v in a.items())).l
        if j in tail:slopes.append(slope)
        if j in fixed:lower+=lower_D*fixed[j]
        else:free.append(lower_D)
    assert len(slopes)==4 and min(slopes)>0 and min(free)>0
    return lower/b,min(free),min(slopes)
def check():
    keys={(g,n,k) for g,k in grid() for n in (25,26)}
    found=[]
    for g,n,k0,k1,v in CERT:
        for k in range(k0,k1+1):
            if k==0:continue
            keys.remove((g,n,k))
            found.append(test(g,n,k,v))
    assert not keys and len(found)==152
    gap,free,slope=map(min,zip(*found))
    assert gap>Q('0.155424') and free>=Q('0.008827') and slope>=Q('0.009984')
    print('PASS | 152 Kombinationen H und G, volle W-, K- und Impulsbereiche')
    print('Untere Grenzen in Millionsteln:',*[x*10**6//1 for x in (gap,free,slope)])
if __name__=="__main__":check()
