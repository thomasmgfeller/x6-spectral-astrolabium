# SPDX-License-Identifier: Apache-2.0
"""Globale Lösung, lokal ausgewertete Näherung bei zwei festen Zweigversätzen."""
from fractions import Fraction as Q

# Basis 1, x, alpha, x², x alpha, alpha². Keine Dateien, Löser oder Downloads.
C={-1:(214793847895883,-7573099961860,4849870087,25989267,-96646,2),
    1:(133376137586001,-7668187450488,5105531094,26839280,4786,0)}
R=Q('1.5e-9')
S=2**21
def regel(s,j2,a=None):
    """Frühe Daten in L bei W=2049. a nur bei separat übermittelter Quelle."""
    if type(s)!=int or s not in (-1,1):raise ValueError('s = -1 oder +1')
    if any(type(y) not in (int,Q,str) for y in (j2,a) if y is not None):
        raise TypeError('Rationale Eingaben oder exakte Dezimalzeichenfolgen nötig.')
    D=1941+(Q(j2)-Q('.3585245')-s*Q('.0298695'))/(Q('.00635995')+s*Q('.00004045'))
    x=(D-Q('1941.875'))/Q('.875')
    u=Q(0) if a is None else Q(a)/R
    if max(abs(x),abs(u))>1:raise ValueError('Ausserhalb des Versuchsbereichs.')
    A=sum(k*y for k,y in zip(C[s],(Q(1),x,u,x*x,x*u,u*u),strict=True))/10**15
    E=Q('1e-11')+(Q(0) if a is not None else Q('4.84999e-6' if s<0 else '5.10556e-6'))
    t=Q(19,6)+(A+1-Q(19,6)-(9-2-Q(32,S))/8)/(S+1)
    return A,E,t,E/(S+1)

if __name__=='__main__':
    import sys
    if len(sys.argv) not in (3,4):raise SystemExit('frueh.py s j2 [a]')
    A,E,t,e=regel(int(sys.argv[1]),*sys.argv[2:])
    for name,value,bound in (('A3',A,E),('t3',t,e)):
        print(name,'Näherung',value,'≈',format(float(value),'.15f'),'| Fehler <',bound)
