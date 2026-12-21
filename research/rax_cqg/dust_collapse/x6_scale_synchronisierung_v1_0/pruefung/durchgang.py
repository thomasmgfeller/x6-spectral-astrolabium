# SPDX-License-Identifier: Apache-2.0
"""Numerische Gegenrechnung, Python-Standardbibliothek.
Vorzone auf der invarianten Impulsfamilie, dann der volle 14D-Kontakt aus #588.
Andere Laborkomponenten folgen der konstruierten Bahn. Die Vorzone wird
nicht am Sollwert nachjustiert. In B/C läuft die Speicherachse frei weiter.
"""
from math import isfinite
from itertools import product
import json
import flug as vor

def maske(z):
    return vor.g(16*(z+.75))-vor.g(32*(z+.0625))

def feld(modus,q):
    # Variablen u, z, Zeiger r und Hilfslage y oder b.
    u,z,r,b=q
    if modus=='A*':
        x=(z+4*(r-4.125))/5
        t=4*x+2
        h=vor.g(t)
        dh=4*vor.gp(t)
        f,p=1-5*h,4*h*(1-h)
        df,dp=-5*dh,4*dh*(1-2*h)
        a=(df*f+dp*p)/(f*f+p*p)
        w=(dp*f-df*p)/(f*f+p*p)
        y=r-4.125-z
        dy=maske(z)*(a*y-w*b)
        return 1.,1-.8*dy,1+.2*dy,maske(z)*(w*y+a*b)
    dh=4*vor.gp(4*u+1)*maske(z)
    if modus=='A':
        a=dh*(z+.125-u+4*(r-4-u))
        return 1.,1+a,1-a/4,0.
    if modus not in ['B','C']:raise ValueError(modus)
    beta=b if modus=='B' else b*(1-vor.g(32*abs(b)-1))
    db=4*vor.gp(4*u+2)*maske(z)*(r-4-u)
    return 1.,1.,1-dh*beta,db

def vorzone(modus,delta,eps,n):
    q=(-.5,-.625+eps,3.5+delta,0.)
    f=lambda q:feld(modus,q)
    for _ in range(n//2):
        q=vor.schritt(f,q,1/n)
    u,z,r,b=q
    assert abs(u)<1e-12 and abs(f(q)[2]-1)<1e-11
    return z+.125,r-4,b

def belastung(name,old,n):
    # Dieselben Anfangsdaten, aber erneute Integration der Stösse in #588.
    with (old/'daten'/'Flug.json').open() as f:
        impulses=json.load(f)['Beispiele'][name]['Impulse']
    with (old/'basis'/'X6_SCALE_Rueckstellung_Pruefpaket.zip').open('rb') as f:
        from zipfile import ZipFile
        with ZipFile(f) as archive:
            cfg=json.loads(archive.read('X6_SCALE_Rueckstellung/daten/Belastung.json'))
    is_a=name.startswith('A')
    begin=1 if is_a else 5
    q=(cfg['c1' if is_a else 'C'],0.,float(begin),0.,0.,4.)
    work=0.
    impulses={round(s*n):p for s,p in impulses}
    for j in range(begin*n,(begin+4)*n):
        if j in impulses:
            q,w=vor.last(q,impulses[j],is_a)
            work+=w
        q=vor.schritt(vor.frei,q,1/n)
    if is_a:
        q=tuple(-v for v in q)
    return q,work,cfg['C']

def weiter(start,werk,c,modus,delta,eps,anflug,n):
    eta,fehl,b=anflug
    soll=4*delta if modus.startswith('A') else eps
    pre=max(abs(eta-soll),abs(fehl),abs(b-(0. if modus.startswith('A') else delta)))
    y=b if modus=='A*' else 0.
    w=(-.125+eta,1.)+start+(y,0.,4.+fehl,0.,0.,4.)
    stop=round((.75-soll)*n)
    assert abs(stop/n-(.75-soll))<1e-12
    # Freier Nachlauf der abgegebenen Spur bis zur nominellen Lesefläche.
    # Bei u >= 3/4 setzt für den lokalen Block die Kopie ein.
    # Deshalb lokalen Zustand bei u=3/4 sichern und für spätere Leser
    # nur den bereits entkoppelten Träger weiter entwickeln.
    energy=0.
    k=n*3//4
    for j in range(k+1):
        U,V,Q,B,_,_,_,_,_,v=vor.gemischt(w)
        if j%8==0:
            energy=max(energy,abs(.5*v*v+vor.energie(Q)+vor.energie(B)-4.5-werk))
        if j==stop:
            reader=w[0],v,V
        if j<k:
            w=vor.schritt(vor.feld,w,1/n)
    # Bei u=3/4 sind alle Träger hinter dem Kontakt und gleichförmig.
    actual=w[0]-.625
    recovered=actual/4 if modus.startswith('A') else b
    phase=max(abs(recovered-delta),abs(actual-soll))
    if stop>k:
        v=w[1]
        z=w[0]+(stop-k)*v/n
        for _ in range(stop-k):
            V=vor.schritt(vor.frei,V,1/n)
        reader=z,v,V
    z,v,V=reader
    lage=max(abs(z-.625),abs(v-1))
    out=vor.energie(V)+.5*v*v
    # Rückweg nur aus dem Leserwert und der zugehörigen Zeit.
    rech=tuple(-v for v in V)
    for _ in range(stop):
        rech=vor.schritt(vor.frei,rech,-1/n)
    loc=vor.abstand(U,(0.,0.,4.75,0.,0.,4.))
    bereit=vor.abstand(vor.weiterschreiben(U,c),(c,0.,5.,0.,0.,4.))
    vals=(pre,phase,lage,energy,abs(out-2.5-werk),vor.abstand(rech,start),loc,bereit)
    assert all(isfinite(x) for x in vals)
    return vals,out

def run(old):
    names=('A0','A+','A-','W0','W+','W-','W4')
    # 28 Kombinationen, je Pulsfolge alle vier Kopplungen.
    labels=['Vorzone','Versatzlesen','Leseflaeche','Kontaktenergie_Stichprobe',
            'Ausgangsbilanz','Ruecklesen','lokaler_Block','Wiederbereit_W']
    n=5120
    vorgaenge=[('A*',1/64,0.),('A',-1/64,0.),('B',-2.,1/16),('C',1/32,-1/16)]
    main={v:vorzone(v,d,e,n) for v,d,e in vorgaenge}
    lines=['Last;Modell;delta;epsilon;u_Leser;Arbeit;Auslauf']
    maxi=[0.]*len(labels)
    for name in names:
        basis=belastung(name,old,n)
        for v,d,e in vorgaenge:
            vals,energy=weiter(*basis,v,d,e,main[v],n)
            if name.startswith('A'):vals=vals[:-1]+(0.,)
            maxi=[max(x,y) for x,y in zip(maxi,vals)]
            lines.append(f'{name};{v};{d};{e};{.75-(4*d if v.startswith("A") else e)};{basis[1]:.8f};{energy:.8f}')
    assert max(maxi)<1e-6,maxi
    def grenze(x):
        return next('1e'+str(i) for i in range(-13,0) if x<10.**i)
    # Unvorbereitete Ankunft und gesättigte C-Achse als Gegenversuche.
    e=1/128
    zwei=[vorzone(m,0.,e,n) for m in ('A*','A')]
    assert vor.abstand(zwei[0],(-3*e,e,0.))<1e-9
    assert vor.abstand(zwei[1],(2*e,-e/4,0.))<1e-9
    assert abs(vorzone('C',1/8,0.,n)[1]-.125)<1e-9
    # Unabhängiger Schrittweitenvergleich der gesamten Vorzone.
    diff=0.
    for v,d,e in vorgaenge:
        diff=max(diff,vor.abstand(main[v],vorzone(v,d,e,n//2)))
    assert diff<1e-7
    return dict(Durchgaenge=len(lines)-1,Schritte_pro_Einheit=n,
                Maximalfehler_unter={k:grenze(a) for k,a in zip(labels,maxi)},
                Vorzone_Schrittweitenvergleich_unter=grenze(diff),
                Gegenversuche=['A* mit epsilon=1/128','A mit epsilon=1/128','C mit delta=1/8'],
                Numerik='RK4. Vorzone auf der invarianten Impulsfamilie. Hauptkontakt in 14 kanonischen Variablen.'), ('\n'.join(lines)+'\n').encode()
