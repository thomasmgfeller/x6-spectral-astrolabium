# SPDX-License-Identifier: Apache-2.0
"""Ergebnissatz der Flugstudie. Nur Standardbibliothek und eingebettete Projektquellen."""
import json
import fenster, folge, vorstufe, ladung, leser

def kodieren(x):
    return (json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()

def L_kontakt(channel):
    rays=[(1.,0.,0.,1.),(31/32,-1/64,1/64,127/128),(33/32,1/64,-1/64,129/128)]
    daten=['Last;c;epsilon;delta;v;w;eta;d;nu;u_Eintritt;u_Austritt;u_Leser;b_Leser;p_b;Einlauf;Arbeit;Speicherenergie_aus;Auslauf']
    maximal={}
    for name in folge.kontakt.LASTEN:
        start,arbeit,C=folge.durchgang.belastung(name,channel,folge.N)
        for args in rays:
            r=leser.fall(True,*args)
            w,eta,nu,d=r[4:8]
            fehler,lokal,werte=folge.transport(start,arbeit,C,('L',w,eta,d,nu),name.startswith('W'),2.)
            assert abs(werte[5]-r[13]) < 1e-13
            assert abs(werte[8]-r[13]-arbeit)<1e-8
            u,b,p=werte[2:5]
            vv=(p*p/16+31/32)**.5
            dd=vv*((-4-b+p*u/4+63/64)/(-p/4)+leser.zeit(vv,False))-1
            assert abs(dd-args[2])<1e-11 and abs(vv-args[3])<1e-11
            for k,x in fehler.items():
                maximal[k]=max(x,maximal.get(k,0.))
            daten.append(name+';'+folge.text(args+(w,eta,d,nu)+werte))
    return dict(Einzelkontakte=len(daten)-1,Fehler_unter={k:folge.grenze(x) for k,x in maximal.items()}),folge.csv(daten)

def compute(old,channel):
    import fehlkontakt,lastflug
    f,raster=fenster.run()
    v=vorstufe.run()
    l=ladung.run()
    a,b=leser.run()
    h,p,q=folge.run(old,channel)
    h['L'],s=L_kontakt(channel)
    assert v['EL_Zeilen']+l['EL_Zeilen']==5384
    return {'Fenster.json':kodieren(f),'Raster.csv':raster,'Vorstufe.json':kodieren(v),
            'Ladung.json':kodieren(l),'Leser.json':kodieren(a),'Leser.csv':b,
            'Kontakt.json':kodieren(h),'R_Kontakt.csv':p,'Kette.csv':q,'L_Kontakt.csv':s,
            'Fehlkontakt.json':kodieren(fehlkontakt.run()),'L_Bahnen.json':kodieren(lastflug.run())}

