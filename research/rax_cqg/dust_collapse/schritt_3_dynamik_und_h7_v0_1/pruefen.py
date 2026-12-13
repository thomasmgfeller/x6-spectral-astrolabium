"""Reproduziert Vorhersage, Zielrechnung, Stichprobe, endlichen Gewichtszeugen und H7."""
from decimal import Decimal as D
from fractions import Fraction as F
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'dynamik'))
from transport import struktur, stichproben


def run(folder,*args):
    return subprocess.check_output([sys.executable,'-B',*map(str,args)],cwd=folder,
                                   env={**os.environ,'OPENBLAS_NUM_THREADS':'1'})


def hashdatei(name,digest):
    assert sha256((ROOT/name).read_bytes()).hexdigest()==digest,name


def physik():
    d=ROOT/'dynamik'
    hashdatei('dynamik/Vertrag.json','ae218bf4008c2300cb0cf2a724af0bef138d2369966c3b7452a9c201c87bddea')
    hashdatei('dynamik/vorhersage.py','826291bf79584752fc08af750367fc54bf459a50b84b1e22b8f968bf8daee218')
    hashdatei('dynamik/Vorhersage.json','4b8ba6d8f281927d468f94f50df9a57d471722e1d8f9d9ce2884ce0e26809b15')
    assert run(d,'vorhersage.py')==(d/'Vorhersage.json').read_bytes()
    run(ROOT/'referenz','rand_referenz.py')
    v=json.loads((d/'Vorhersage.json').read_bytes())
    cfg=json.loads((d/'Vertrag.json').read_bytes())
    ref=json.loads((ROOT/'referenz/Randreferenz.json').read_bytes())['Massen']
    diffs={}
    for k,k2 in [('1/4','0.25'),('1','1.0'),('4','4.0')]:
        fein=ref[k2]['Aufloesungen']['fein']
        diffs[k]={}
        for pred,gemessen in [('R','Radius'),('P','Record_Wahrscheinlichkeit')]:
            fehler=abs(D(v[k][pred])-D(str(fein[gemessen])))
            assert fehler<D(str(cfg['Ziel']['absolute_Toleranz_'+pred]))
            diffs[k][pred]=str(fehler)
        assert D(v[k]['P_alternativ'])>D(v[k]['P'])
    csv,mc=stichproben()
    assert csv==(d/'Monte-Carlo.csv').read_bytes()
    kontrollen=json.loads((d/'Transportkontrolle.json').read_bytes())
    assert kontrollen['Struktur']==struktur()
    for k in mc:
        # Binomial- und Beta-Auswertungen dürfen letzte Gleitkommastellen verlieren.
        row=kontrollen['Monte_Carlo'][k]
        for field in ('Realisationen','Marker','Marker_im_Kegel','Mit_Record','Quote','Test_001_durch_drei'):
            assert row[field]==mc[k][field]
        assert abs(row['p_exakt']-mc[k]['p_exakt'])<1e-11
        assert max(abs(a-b) for a,b in zip(row['MC95'],mc[k]['MC95'],strict=True))<1e-11
    return diffs


def gewichte():
    hashdatei('quellen/Klassische_Referenz.md','bed6b230000b008d8ce62ee15d55db233de3b210142d62b0dcab89388b2c4726')
    hashdatei('quellen/Praefix1564.zip','72c671b458f2d2d0681cfe84b21faf1fbdb1f13fd7b0fdba4e50d7088f2a90f3')
    with TemporaryDirectory() as tmp, ZipFile(ROOT/'quellen/Praefix1564.zip') as z:
        assert z.testzip() is None
        for line in z.read('SHA256SUMS').decode().splitlines():
            h,n=line.split('  ',1)
            assert sha256(z.read(n)).hexdigest()==h
        z.extractall(tmp)
        daten=run(tmp,'verify.py')
        assert daten==z.read('result.json')
    src=json.loads(daten)
    assert src['forward_reverse_columns_equal'] and src['distinct_N15_projection_columns']==928
    anteile=[]
    for key in ('0','1/1764'):
        w=src['witnesses'][key]
        assert w['fixed_N13_and_ten_local_N14_weights']=='EXACT_POSITIVE_EXTENSION'
        a,b=map(F,[w['local_conditional_weights'][j] for j in ('1790','5374')])
        assert a+b==F(1,9)
        anteile.append(a/(a+b))
    assert anteile==[F(1,2),F(1,4)]
    return dict(Bedingte_A_Anteile=list(map(str,anteile)),Minimax_Absolutfehler_Untergrenze=str(abs(anteile[0]-anteile[1])/2))


def main():
    if not __debug__: raise RuntimeError('Ohne Python-Optimierung ausführen')
    bericht={'Abweichung_zur_archivierten_gerundeten_Referenz':physik(),'Praefix_1564':gewichte()}
    run(ROOT/'h7','pruefen.py')
    encoded=(json.dumps(bericht,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
    if sys.argv[1:]==['--erstbericht']:
        (ROOT/'Abgleich.json').write_bytes(encoded)
    else:
        assert not sys.argv[1:] and encoded==(ROOT/'Abgleich.json').read_bytes()
    print('PASS · Vorhersage, klassischer Transport, Referenz, Stichprobe, Präfix 1564 und H7')


if __name__=='__main__':main()
