# SPDX-License-Identifier: Apache-2.0
"""Bedingter Leser. Die Auswertung setzt eine zulässige Lösung in Variante A
voraus. Messwerte und absolute Fehler als rationale Zahlen oder Dezimaltexte.
Kein Lösbarkeitstest. Die Modellordnung ist nur AUSGABE.
"""
from fractions import Fraction as Q

def lesen(reihe,w16,w19,*,p17=None,p20=None,e16=0,e19=0,e17=0,e20=0):
    def num(z):
        if type(z) not in (str,int,Q): raise TypeError('Dezimaltext oder rationale Zahl erwartet.')
        return Q(z)
    if reihe not in ('H','G'):return 'offen'
    w16,w19,e16,e19,e17,e20=map(num,(w16,w19,e16,e19,e17,e20))
    if min(e16,e19,e17,e20)<0:raise ValueError('Negativer Fehlerradius')
    if w16+e16<=0 or w16-e16>=1 or w19+e19<=0 or w19-e19>=1:return 'offen'
    if reihe=='H':
        a,h,m,d,ed,margin=Q('0.0252'),Q('-0.005476'),0,0,0,Q('0.00000299')
    else:
        if p17 is None or p20 is None:return 'offen'
        a,h,m,margin=Q('0.0368'),Q('-0.009059'),Q('-1.91'),Q('0.00000192')
        p17,p20=map(num,(p17,p20))
        if abs(p17)>Q('1e-7')+e17 or abs(p20)>Q('1e-7')+e20:return 'offen'
        d=(p20-p17)*10**11
        ed=(e17+e20)*10**11
        if d+ed<=0 or d-ed>=Q(1,5):return 'offen'
    diff=a*w16-w19+m*d-h
    err=a*e16+e19+abs(m)*ed
    # Konservativ. Bei ungenügender Auflösung, Gleichheit oder Widerspruch
    # mit den garantierten Abständen bleibt die Zuordnung offen.
    if err>=margin or abs(diff)<=err or abs(diff)+err<=margin:return 'offen'
    return 'N25' if diff>0 else 'N26'

def test(path):
    import json
    for record in json.loads((path/'Anker.json').read_bytes()):
        n=record['N']
        w16,w19=[Q(record['center72'][record['variables'].index(n+j)],10**72)for j in (16,19)]
        assert lesen('H',w16,w19,e16='1e-28',e19='1e-28')=='N'+str(n)
        assert lesen('H',w16,w19,e19='0.0001')=='offen'
        assert lesen('G',w16,w19)=='offen'
        print('H, 32',float(w16),float(w19),float(Q('0.0252')*w16-w19))
    # Nur Funktionstests, keine Existenzbehauptung für die synthetischen Werte.
    for g,a,h,term in [('H',Q('0.0252'),Q('-0.005476'),0),('G',Q('0.0368'),Q('-0.009059'),Q('-1.91')/500)]:
        w=Q(1,20)
        for displacement,label in [(-1,'N26'),(0,'offen'),(1,'N25')]:
            x=a*w+term-h-Q(displacement,10**5)
            assert lesen(g,w,x,p17='-1e-14',p20='1e-14')==label
            assert lesen(g,w,x,p17='-1e-14',p20='1e-14',e19='1e-5')=='offen'
    print('PASS | Leser an beiden H-Ankern und synthetische Grenztests.')
if __name__=='__main__':
    import sys
    from pathlib import Path
    if not __debug__:raise RuntimeError('Prüfbedingungen aktivieren.')
    test(Path(sys.argv[1]))
