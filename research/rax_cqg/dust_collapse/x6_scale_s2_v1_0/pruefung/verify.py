# SPDX-License-Identifier: Apache-2.0
"""Vollständige Offlineprüfung. Die Option --kurz überspringt allein die S1/A7-Gesamtläufe."""
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from hashlib import sha256
from fractions import Fraction as Q
import json,sys,subprocess
if not __debug__:raise RuntimeError('Bitte ohne -O prüfen.')
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
import versuch, fortsetzung, inverse, lokal
from versuch import EPS, WIDTH, D0, K, GAMMA, LAMBDA
def unpack(archive,target,name,n):
    with ZipFile(archive) as z:
        assert z.testzip() is None and len(z.namelist())==len(set(z.namelist()))==n
        assert all(k==name+'/'+Path(k).name for k in z.namelist())
        z.extractall(target)
    return target/name
def sums():
    found=set()
    for line in (ROOT/'SHA256SUMS').read_text().splitlines():
        dig,k=line.split('  ',1)
        assert k==Path(k).name and k not in found
        assert not (ROOT/k).is_symlink() and sha256((ROOT/k).read_bytes()).hexdigest()==dig,k
        found.add(k)
    assert found=={f.name for f in ROOT.iterdir() if f.is_file() and f.name!='SHA256SUMS' and not f.name.startswith('.')}
    print('PASS | SHA-256',len(found),'Dateien.',flush=True)
def exclusion(src,a7):
    sys.path.extend([str(src),str(a7)])
    import grenzen
    certified=[]
    for row in json.loads((a7/'Streifen.json').read_bytes()):
        if row['W']!=[2048,2049] or row['a']!=-10**18 or row['b']!=0:continue
        low,free,slope=grenzen.test(row)
        assert low==row['L'] and free>0 and slope>0 and row['m']>0
        threshold=Q(low,row['m'])
        # H, k=32. Die alte Grenze gilt für ALLE zulässigen w16 > 0.
        assert D0/2 < Q('0.0016596') < threshold < D0
        certified.append(dict(N=row['n'],L_scaled=low,m_scaled=row['m'],
                    strict_lower_abs_d=str(threshold),w16_positive=True))
    assert {r['N'] for r in certified}=={25,26}
    assert EPS*D0/2==Q('9.505e-15') and K*WIDTH==EPS*D0
    return certified
def compute(tmp,full):
    archive=ROOT/'X6_SCALE_S1_Pruefpaket.zip'
    assert sha256(archive.read_bytes()).hexdigest()=='3518c2ac8af60a24ff6b7ab437f92137a4d7d844bc946514a6b03b30d2883206'
    ref=unpack(archive,tmp,'X6_SCALE_S1',20)
    if full:
        subprocess.run([sys.executable,'-IBS',ref/'verify.py','--mit-a7'],cwd=tmp,check=True)
    a7=unpack(ref/'X6_Autonomie_7_Pruefpaket.zip',tmp,'X6_Autonomie_7',29)
    src=unpack(a7/'X6_Anfangsreaktionen_Pruefpaket.zip',tmp,'X6_Anfangsreaktionen',20)
    model=src/'Modell.json';data=a7/'Zeugen.json'
    models,tab=json.loads(model.read_bytes())
    rows=json.loads(data.read_bytes())
    result=inverse.main(model,data)
    for n in (25,26):
        a=result[str(n)]['without_source_reactions']
        print('PASS | Inversion N%d, Rang %d/%d, einzeln bestimmt %d.'%(n,a['rank'],a['links'],a['individually_identified']))
        found=a['identified_nonzero_centers']
        for method in ('without_source_reactions','with_source_reactions'):
            assert Q(result[str(n)][method]['center_residual_test_upper']) < Q('1e-66')
        assert {k:Q(v) for k,v in found.items()}=={'15->16':-EPS,'16->18':-EPS,'17->18':-EPS,
            '18->7':-EPS,'22->7':-GAMMA,'22->21':LAMBDA}
        assert all(k not in a['unidentified_cycle_entries'] for k in ('21->23','21->24','19->21','16->19'))
    structure=versuch.checks(models,tab,rows)
    prefix=lokal.test(models)
    print('PASS | 22 Archivfälle, 976 abgeschlossene Teilmengen in zwei Orientierungen, 208 Geräteableitungen.')
    proof=fortsetzung.check(models,tab,rows)
    for x in proof:
        assert Q(x['newton_upper'])<=Q('6.231e-31') and Q(x['q_upper'])<=Q('1.418e-11')
    no=exclusion(src,a7)
    print('PASS | Scharfe Wahl ausgeschlossen für 0 < |d| <= 0,0016596. Endliche Breite erlaubt |d| <= 0,001901.')
    return dict(inversion=result,roles=prefix,controls=structure,finite_width=proof,sharp_exclusion=no,
          test=dict(d=str(D0/2),delta_p=str(EPS*D0/2),sigma='1/2',weights=['3/4','1/4']))
def output(full):
    with TemporaryDirectory() as here:
        result=compute(Path(here),full)
    return (json.dumps(result,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode()
if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--kurz',action='store_true')
    args=parser.parse_args()
    sums()
    expected=(ROOT/'Ergebnisse.json').read_bytes()
    assert output(not args.kurz)==expected
    print('PASS | S2, Ergebnisse.json bytegleich. P3 HOLD.',flush=True)
