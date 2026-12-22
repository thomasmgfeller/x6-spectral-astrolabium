# SPDX-License-Identifier: Apache-2.0
"""Präzision der Quellenablesung bei Rundung auf feste Dezimalstellen."""
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ruecklesen import D_MAX,A_GRENZEN,W_GRENZEN
from wachstum import FENSTER,TAU,S,A
K=2*S
def pruefe():
    assert K==4194304 and TAU[17]==TAU[20]==Q(39,8)
    d0,d1=FENSTER['U']
    # a=0. Symmetrische Rundung zur nächsten ganzen Zahl, bei Gleichstand zur geraden.
    for p in range(30):
        if p<4:
            assert (d1-d0)*10**p/(2*K*10**17)<1
            continue  # Maximal zwei Werte pro Uhr.
        assert 10**p*TAU[17]%2==0
        count=1+round(d1*10**p/(2*K*10**17))-round(d0*10**p/(2*K*10**17))
        assert count<=299
    assert count==299 and count<519<=523
    q=Q(1,10**30)
    a_err=K*q
    d_err=10**17*K*q
    assert d_err==Q('4.194304e-7') and a_err==Q('4.194304e-24')
    for i in (0,1):
        e=D_MAX[i]*d_err+A_GRENZEN[i][1]*a_err+(Q('2.1e-23'),Q('4.6e-25'))[i]
        assert e<(Q('3.79e-10'),Q('9.32e-12'))[i]
        assert e/W_GRENZEN[i][0]<Q('.000131')
        assert e+(Q('1.04e-9'),Q('2.56e-11'))[i]<(Q('2.2e-9'),Q('5.3e-11'))[i]
    assert d1/(K*10**17)<Q(1,2**51)
    assert abs(TAU[17]-5)<1 and 4<TAU[17]<8
    for d in (d0,d1):
        assert all(float(TAU[17]+sign*d/(2*K*10**17))==4.875 for sign in (-1,1))
    print('PASS U, nur Uhren als Quelle für D und a, bekanntes W und s. 29 Stellen höchstens 299 Paare bei a=0. 30 reichen.')
    print('PASS Uhrenfehler bei 30 Nachkommastellen. D <= 4.194304e-7, a <= 4.194304e-24. Inverser W-Fehler < 0.000131.')
if __name__=='__main__':pruefe()
