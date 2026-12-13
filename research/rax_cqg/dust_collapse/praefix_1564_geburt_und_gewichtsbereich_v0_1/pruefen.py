"""Offline-Prüfung mit exakten Zeugen und Wiederholung der drei Quellpakete."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import argparse,json,os,subprocess,sys

from gewicht import pruefe as pruefe_gewichte
from radius import pruefe as pruefe_radius
from transport import kerntest

ROOT=Path(__file__).resolve().parent
HASHES={'Vier_Marken':'72c671b458f2d2d0681cfe84b21faf1fbdb1f13fd7b0fdba4e50d7088f2a90f3',
        'Zwei_Ereignisse':'844980b2e1095fbe58526f916a106dcad4d4b5b31b719167c918f56a9d18ca5f',
        'Radiuspilot':'c2e3540182fe4919849833b1f21356d4859383bacad459bc5a1dc606fa14abc2'}


def lesen(p):return json.loads(p.read_bytes())


def lauf(p,*args):
    return subprocess.check_output([sys.executable,'-B',*map(str,args)],cwd=p,
                                   env={**os.environ,'OPENBLAS_NUM_THREADS':'1'})


def pfade(vier,daten):
    import extension as ex
    d,res,w,cat=ex.load_inputs()
    reps,by_code,parents,_=ex.marked_three(d,res,w)
    assert parents[1564]==F(1,147)
    alt=lesen(vier/'local_proof.json')
    columns=ex.build_columns(reps,by_code,cat)
    admissibel={}
    for row in daten['paths']:
        code=row['code']
        folge=[j for i,j in ex.relations(code,6) if i==5]
        admissibel[code]=dict(Endtyp=row['end'],alte_Nachfolger=folge,Vorwaertsgeburt=not folge)
    assert len(admissibel)==16 and sum(row['Vorwaertsgeburt'] for row in admissibel.values())==8
    assert admissibel[25769807420]['alte_Nachfolger']==[3,4]
    assert admissibel[545263164]['alte_Nachfolger']==[]
    retained={}
    for t,cert in alt.items():
        floor=F(cert['common_floor_per_column'])
        plus={tuple(map(int,k.split(','))):F(v) for k,v in cert['residual_column_weights'].items()}
        rawmass=Counter()
        for col in columns:
            weight=floor+plus.get(col,0)
            for rep in col:
                _,orbit=reps[rep]
                for raw in orbit:
                    if raw & ex.MASK==1564:rawmass[raw]+=weight/(4*len(orbit))
        assert set(rawmass)==set(admissibel) and sum(rawmass.values())==parents[1564]
        retained[t]=str(sum(v for raw,v in rawmass.items() if admissibel[raw]['Vorwaertsgeburt'])/parents[1564])
    return {'Pfade':admissibel,'Anteil_der_Vorwaertspfade_im_jeweiligen_globalen_Zeugen':retained}


def diagnose(vier,daten):
    prior=lesen(vier/'result.json')['witnesses']['0']['local_conditional_weights']
    f=daten['F4_parent_and_daughters']
    rest=sum(F(q)*f['14_'+k] for k,q in prior.items() if k not in ('1790','5374'))
    lo=rest+F(f['14_5374'],9);hi=rest+F(f['14_1790'],9)
    assert hi-lo==F(28,3)
    return dict(F4_linear_Infimum=str(lo),F4_linear_Supremum=str(hi),halbe_Spannweite=str((hi-lo)/2),
                Anteil_A_Infimum='0',Anteil_A_Supremum='1',Minimax_Anteil_A='1/2',
                q_A_B_Summe='1/9',streng_positive_Familie='0 < s < 1')


def haupt():
    if not __debug__:raise RuntimeError('Prüfer ohne -O starten')
    assert sha256((ROOT/'Pruefvertrag.md').read_bytes()).hexdigest()=='d8eb87493758ca12f9bd5e7eb79f550ed41ca80c7cfbadc452eba433eacba386'
    with TemporaryDirectory() as tmp:
        base=Path(tmp)
        for name,h in HASHES.items():
            p=ROOT/'quellen'/(name+'.zip')
            assert sha256(p.read_bytes()).hexdigest()==h
            with ZipFile(p) as z:
                assert z.testzip() is None
                for line in z.read('SHA256SUMS').decode().splitlines():
                    digest,n=line.split(None,1);assert sha256(z.read(n.strip())).hexdigest()==digest,n
                z.extractall(base/name)
        vier=base/'Vier_Marken';zwei=base/'Zwei_Ereignisse';pilot=base/'Radiuspilot'
        assert lauf(vier,'verify.py')==(vier/'result.json').read_bytes()
        (zwei/'replay.json').write_bytes(lauf(zwei,'two_event.py'))
        lauf(zwei,'compare.py','result.json','replay.json')
        lauf(pilot,'run.py','--out','replay.json')
        assert (pilot/'replay.json').read_bytes()==(pilot/'results.json').read_bytes()
        with ZipFile(next(vier.glob('*.zip'))) as z:
            daten=json.loads(z.read('prefix_1564_selection_v0_1/result.json'))
        bez=pruefe_gewichte(vier,lesen(ROOT/'Randzeugen.json'))
        feld=lesen(zwei/'result.json')
        reduz={name:{'Endtyp':r['N15_type'],'Uebereinstimmung':r['scalar']['raw_two_orders_and_direct_match'],
                    'Jacobi':r['scalar']['chart_delta_inverse_abs_jacobian']} for name,r in feld['cases'].items() if r}
        return dict(Randzertifikate=bez,Linearer_Bereich=diagnose(vier,daten),
                    Geburtstest=pfade(vier,daten),Testentwicklung=kerntest(vier,daten['paths']),
                    Archiv_Feldintegration=reduz, Gemeinsame_Wirkungsprobe=json.loads(lauf(zwei,ROOT/'wirkungsprobe.py',vier)),
                    Radius=pruefe_radius(lesen(pilot/'results.json')),
                    P3={'Status':'HOLD','Pilotradien_NOT_RUN':8,'Pruefpunkte_NOT_RUN':60})


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--erstlauf',action='store_true')
    erstellen=parser.parse_args().erstlauf
    ausgabe=(json.dumps(haupt(),ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
    ziel=ROOT/'Ergebnisse.json'
    if erstellen:ziel.write_bytes(ausgabe)
    elif ziel.read_bytes()!=ausgabe:raise SystemExit('Abweichende Ergebnisse.json')
    print('PASS · Gewichtsbereich, natürliche Geburt, Materietransport, Wirkungsintegration und Radiusentscheidung')
