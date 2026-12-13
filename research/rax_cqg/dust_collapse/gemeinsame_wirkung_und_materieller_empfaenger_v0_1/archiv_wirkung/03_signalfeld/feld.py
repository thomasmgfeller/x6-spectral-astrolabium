"""Exact finite retarded scalar response. The order is transitively closed."""
from fractions import Fraction as F

def operator(relation,n,regel):
    prior=[{i for i,jj in relation if jj==j} for j in range(n)]
    future=[{j for ii,j in relation if ii==i} for i in range(n)]
    sortiert=sorted(range(n), key=lambda i:(len(prior[i]),i))
    zeilen=[]
    for j,past in enumerate(prior):
        schichten={i:len(future[i]&past) for i in past}
        links=[i for i,k in schichten.items() if k==0]
        if regel=="linkmittel":
            zeilen.append({i:F(1,len(links)) for i in links})
        elif regel=="vier_schichten":
            zeilen.append({i:F((1,-9,16,-8)[k]) for i,k in schichten.items() if k<4})
        else:
            raise ValueError(regel)
    return sortiert,zeilen


def vorwaerts(folge,zeilen,quelle):
    phi=[F(0)]*len(folge)
    for j in folge:
        phi[j]=quelle[j]+sum(w*phi[i] for i,w in zeilen[j].items())
    return phi


def antwort(folge,zeilen,r):
    g=[F(0)]*len(folge);g[r]=F(1)
    for j in reversed(folge):
        for i,w in zeilen[j].items():
            g[i]+=g[j]*w
    for i in range(len(g)):
        quelle=[F(0)]*len(g);quelle[i]=F(1)
        assert vorwaerts(folge,zeilen,quelle)[r]==g[i]
    return g
