"""Verifikation des kausalen Vorlaufs, der zurückgehaltenen Ziele und der separaten Kettenuhr."""
from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from shutil import copyfile
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import json,subprocess,sys
from arithmetik import STAR,pack
from auslesen import encode
from lesen import predict
from referenz import MASSES,OFFSETS,RATES,build,clock_check,flight,k_bounds
from dichte import benchmark
from marken import bare_order

ROOT=Path(__file__).resolve().parent
PINS={'Pruefvertrag.md':'935c56bf7ce97bdd5ffbcb785413b67e7e216d2438a4a9e6990f7f1cf013c253',
      'Ergaenzung.md':'4ebd4e34af63204eb01a312e6f34d755bc3a098593c4df81a7c52e63cefca967',
      'Kettenvorhersage.md':'13cac806a3c09f06cdbb462a84cd42258fc43955e5db4fd591c7931cc01a2eb5',
      'eingaben/N23.zip':'e704461fb352c1dbd1735010945e408b0af5faae5424d4430174242616ae527a',
      'eingaben/Klassische_Stuetze.md':'61069cb42e18774494d054bc9836ceda3d14b1271128053ef11f1bad23657b9c',
      'eingaben/P3_Referenz.json':'d9f6ee644dbcf4f06c36f2eef82c14cbfbb38a8a8834df70751a5dd41669211b'}

def n23_replay():
    for name,pin in PINS.items():assert sha256((ROOT/name).read_bytes()).hexdigest()==pin
    with TemporaryDirectory() as tmp:
        with ZipFile(ROOT/'eingaben/N23.zip') as z:
            verified={'SHA256SUMS'}
            for ln in z.read('SHA256SUMS').decode().splitlines():
                h,n=ln.split('  ',1)
                assert sha256(z.read(n)).hexdigest()==h
                verified.add(n)
            assert verified==set(z.namelist())
            z.extractall(tmp)
        subprocess.run([sys.executable,'-B','pruefen.py'],cwd=tmp,check=True)
        r=json.loads((Path(tmp)/'Ergebnisse.json').read_bytes())
    assert r['Vergangenheit_17']==[0] and r['Hoehe_in_Links_und_Anzahl_laengster_Ketten']['0-17']==[1,1]
    return {'Vorgaenger_17':[0],'abgeschlossene_fruehe_Echotransaktionen':0,
            'physische_Pilotradien':r['physische_Pilotradien'],'physische_P3_Punkte':r['physische_P3_Punkte']}

def name(*parts):
    return sha256(('|'.join(map(str,parts))).encode()).hexdigest()[:12]

def controls(packet,pred):
    for key,val in [('Eingang','2'),('Reflektor','andere_Marke'),('Antwortkennung','fremder_Puls')]:
        alt=deepcopy(packet)
        alt['Posteingang'][-1][key]=val
        assert predict(alt)['Status']=='FRUEHE_DATEN_FEHLEN'
    alt=deepcopy(packet)
    alt['Posteingang'].pop()
    assert predict(alt)['Status']=='FRUEHE_DATEN_FEHLEN'
    alt=deepcopy(packet)
    alt['Posteingang'].reverse()
    alt['Station']='S';alt['Oberflaeche']='G'
    for shot in alt['Posteingang']:
        shot.update(Absender='S',Empfangsort='S',Reflektor='G')
    assert predict(alt)==pred
    vac,record=build(F(0),F(1,10),packet['Takte_je_Einheit'],'S','G')
    assert not vac['Posteingang'] and predict(vac)['Status']=='FRUEHE_DATEN_FEHLEN'
    return ['verspaetet','anderer_Reflektor','falscher_Puls','fehlender_Puls','Umbenennung_und_Permutation','Vakuum']

def material(m,d):
    # u bezeichnet die materielle Weltlinie, die Raumposition entwickelt sich mit a(T).
    u=1-d/10
    inside=lambda label:m*min(label,1)**3
    assert 0<u<1 and 0<inside(u)<inside(1)
    assert inside(1)>inside(F(999,1000)) and inside(1)==inside(F(1001,1000))
    return {'Station_u':str(u),'Reflektor_u':'1','Masse_innerhalb_Station':str(inside(u)),
            'Masse_innerhalb_Stuetze':str(inside(1))}

def main(write):
    original=n23_replay()
    reference=json.loads((ROOT/'eingaben/P3_Referenz.json').read_bytes())['p3_reference_check']['reference']
    packets,truths,shapes={}, {}, {}
    for m in MASSES:
        for d in OFFSETS:
            shape=name('Welt',m,d)
            shapes[shape]=material(m,d)
            for rate in RATES:
                packet,truth=build(m,d,rate,'Uhr-1','Stuetze-b')
                key=name('fruehe_aufnahme',m,d,rate)
                packets[key]=packet
                truths[key]={**truth,'Rate':rate,'Kontrollwelt':shape}
            lo,hi=map(F,truth['Dauer'])
            clock_check(k_bounds(m),STAR,2*d,(lo,hi))
            for s in (F(0),F(1,2),F(1)):
                clock_check(k_bounds(m),(s,s),2*d,flight((s,s),k_bounds(m),d))
            rl,rh=map(F,truth['Radius'])
            # Unabhängige exakte P3-Referenz bei x=1/2, Eingabemassen sind Quadrate.
            sqrt_m={F(1,4):F(1,2),F(1):F(1),F(4):F(2)}[m]
            assert rl**3<=1000*(1-sqrt_m/8)**2<=rh**3
            if str(m) in reference:
                a,b=map(F,reference[str(m)]['radius_bounds_exact'])
                assert rl<=a<=b<=rh
            # Beide Fortsetzungen sind bis nach dem letzten Frühtelegramm exakt identisch.
            # Gleiches radiales Gesetz + geänderte Winkelmetrik: gleiche Laufzeit und R_neu=4R/5.
            changed=flight(STAR,k_bounds(m),F(4,5)*d)
            assert changed[1]<lo and F(11,8)<F(7,4)<STAR[0]
            shapes[shape].update({
                'nur_Winkel_Radiusfehler_mindestens':'1/9',
                'auch_radial_Dauer_veraendert':pack(changed),
                'auch_radial_Zeitfehler_mindestens':str((lo-changed[1])/(lo+changed[1]))})
    # Vollständig selbständiger Leserprozess ohne Referenzdatei, Falltabelle oder Massen.
    with TemporaryDirectory() as tmp:
        path=Path(tmp)
        for file in ('lesen.py','arithmetik.py','auslesen.py'):copyfile(ROOT/file,path/file)
        (path/'vorlauf.json').write_bytes(encode(packets))
        subprocess.run([sys.executable,'-E','-B','auslesen.py','vorlauf.json','vorhersagen.json'],cwd=tmp,check=True)
        forecasts=json.loads((path/'vorhersagen.json').read_bytes())
    assert set(forecasts)==set(truths)
    prediction_digest=sha256(encode(forecasts)).hexdigest()
    summary={}
    for rate in RATES:
        stats={k:{'Fehler_hoechstens':'0','Faelle_innerhalb_5_Prozent':0} for k in ('Laufzeit','Arealradius')}
        for key,truth in truths.items():
            if truth['Rate']!=rate:continue
            row=forecasts[key]
            assert row['Anzahl_Meldungen']==27
            for observable,col in [('Laufzeit','Dauer'),('Arealradius','Radius')]:
                a,b=map(F,truth[col])
                lo,hi=map(F,row['nominal'][observable]['Intervall'])
                assert lo<=a<=b<=hi
                common_lo,common_hi=map(F,row['gemeinsamer_Einschluss'][observable])
                assert common_lo<=a<=b<=common_hi
                worst=F(row['alle_27'][observable])
                stat=stats[observable]
                stat['Fehler_hoechstens']=str(max(F(stat['Fehler_hoechstens']),worst))
                stat['Faelle_innerhalb_5_Prozent']+=int(worst<=F(1,20))
        summary[str(rate)]=stats
    some=next(iter(sorted(packets)))
    diagnostics=controls(packets[some],forecasts[some]['nominal'])
    result={'N23':original,'Pruefplan_SHA256':PINS['Pruefvertrag.md'],'Vorhersagen_SHA256':prediction_digest,
            'Markierte_Ordnung_ohne_Uhrtakte':bare_order(MASSES,OFFSETS),'Zeit_und_Radius':summary,'Negative_und_Umbenennung':diagnostics,'Material_und_Gegenmodelle':shapes,
            'Dichte_Kettenuhr':benchmark(),'Zielregister':truths}
    for file,data in [('Fruehe_Meldungen.json',packets),('Vorhersagen.json',forecasts),('Ergebnisse.json',result)]:
        if write:(ROOT/file).write_bytes(encode(data))
        else:assert (ROOT/file).read_bytes()==encode(data)
    print('PASS · N23 und markierte Stauboberfläche, 729 Meldesätze, neun Zielpaare und radiale Poisson-Kettenuhr.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Ohne -O ausführen.')
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--erzeugen',action='store_true')
    main(parser.parse_args().erzeugen)
