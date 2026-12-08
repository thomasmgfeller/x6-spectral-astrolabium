"""Exact archived scalar kernel functions; provenance in Stationaritaet_Provenienz.json."""
import sympy as sp

def weights(rel,n):
    k={}
    for i,j in rel:
        size=sum((i,m) in rel and (m,j) in rel for m in range(n))
        k[i,j]=(1,-9,16,-8)[size] if size<4 else 0
    return k


def laplace(k,n):
    a=sp.zeros(n)
    for (i,j),v in k.items():
        a[i,i]+=v
        a[j,j]+=v
        a[i,j]-=v
        a[j,i]-=v
    return a
