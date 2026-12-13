"""Independent forecast under a common rescaling of the future collar weights."""
from fractions import Fraction as Q
from hashlib import sha256
from rand import HERE,I,archive,edges,fields,current,rel
S=Q(1,4)
EARLY=(0,1,2,3)
LATE=(7,8,9,10)
def forecast():
    rec=archive['Randpraeparationen']['heavy']['Zwei_Links_Nennpunkt']
    y=[I(*a) for a in rec['rohe_Uhren']];w=[I(*a) for a in rec['Gewichte']]
    assert not any(a not in EARLY and b in EARLY for a,b in rel)
    for j in LATE:
        assert (fields('light')[1][j]*16).data()==fields('heavy')[1][j].data()
    early={e:k for e,k in edges.items() if e[1] in EARLY}
    scalable={e:k for e,k in edges.items() if e[1] not in EARLY}
    fixed=current(y,w,early,2,I()); part=current(y,w,scalable,2,I())
    return {'s':str(S),'Vertrag_SHA256':sha256((HERE/'Gewichtsvertrag.md').read_bytes()).hexdigest(),
            'G2_fruehe_Ziele':fixed.data(),'G2_skalierbarer_Anteil':part.data(),'Vorhersage':(fixed+S*part).data()}
