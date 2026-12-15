# SPDX-License-Identifier: Apache-2.0
"""Leser für markierte X6-Ordnungen. Keine Daten der Ziele w8,w9,w10 oder F nötig."""
from fractions import Fraction as Q

def layout(n):
    assert n in (25,26)
    inner=[16,18,19,21,*range(23,n-1)]
    return inner+[7,15,17,20,22],inner+[8,9,10,7,n-1]

def matrix(t,c,*,ref=None,anchor=None):
    """Referenzpaar oder bewegliche Bezugsuhren. Optional die kalibrierte
    Alternative w7/wT mit drei ausgeglichenen Reaktionen."""
    n=len(t)
    ii,jj=layout(n)
    d=[[Q(0)]*n for _ in t]
    for (i,j),a in c.items():
        v=a*(t[j]-t[i])
        d[i][j]+=v
        d[j][j]-=v
    A=[[d[i][j] for j in jj]for i in ii]
    if anchor is not None:
        assert ref is None
        # J15=0, (J17+J20)/2=0, J22=0. Unbekannte geteilt durch wT.
        M=A[:-5]+[A[-4],[(x+y)/2 for x,y in zip(A[-3],A[-2])],A[-1]]
        return [row[:-2]for row in M],[-row[-1]-anchor*row[-2] for row in M],jj[:-2]
    if ref is None:
        # J17+J20=0, gleiche Sollzeiten, J15=J22=0 und gleicher K an 7 und Z.
        h=(t[20]-t[17])/2
        rhs=[Q(0),-h,h,Q(0)]
    else:
        z=[t[i]-u for i,u in zip([15,17,20,22],ref,strict=True)]
        rhs=[r-sum(z)/5 for r in z]
    b=[Q(0)]*(len(ii)-5)+[t[7]-t[0]-7*(t[1]-t[0])]+rhs
    # Invertible Zeilenoperation. Die Determinantenverhältnisse bleiben gleich.
    A[-2]=[(x-y)*10**11 for x,y in zip(A[-2],A[-3])]
    b[-2]=(b[-2]-b[-3])*10**11
    return A,b,jj

def solve(A,b):
    """Exakte Elimination und Determinante für die orientierten Volumina."""
    M=[row[:]+[v] for row,v in zip(A,b,strict=True)]
    det=Q(1)
    for i in range(len(M)):
        k=next(k for k in range(i,len(M)) if M[k][i])
        if k!=i:
            M[k],M[i]=M[i],M[k]
            det=-det
        p=M[i][i]
        det*=p
        M[i]=[x/p for x in M[i]]
        for k in range(len(M)):
            if i!=k and M[k][i]:
                q=M[k][i]
                M[k]=[a-q*z for a,z in zip(M[k],M[i])]
    return [m[-1]for m in M],det

def read(t,c,*,ref=None,anchor=None):
    A,b,j=matrix(t,c,ref=ref,anchor=anchor)
    x,D=solve(A,b)
    U,V=(D*x[j.index(k)] for k in (8,9))
    if U+V==0 or min(x[j.index(8)],x[j.index(9)])<=0:
        raise ValueError('Kein positives Paar')
    return (U-V)/(U+V)

def short(t):
    assert t[7]<t[8]<t[9]
    return (t[9]-t[8])/(t[9]-t[7])

def active(samples):
    """Nur acht Auslesewerte. Pro Link die Reihenfolge ++, −+, +−, −−."""
    def rect(values):
        a,b,c,d=values
        return a-b-c+d
    A,B=map(rect,samples)
    assert A>0 and B>0
    return (A-B)/(A+B)
