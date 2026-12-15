# SPDX-License-Identifier: Apache-2.0
"""Prüft die Eingabekette und übersetzt alle Lean-Dateien in einem leeren Verzeichnis."""
import argparse, hashlib, os, re, shutil, subprocess, sys
from pathlib import Path
from tempfile import TemporaryDirectory
from concurrent.futures import ThreadPoolExecutor

ROOT = Path(__file__).resolve().parent
PRE = ROOT / 'X6_Uhrenkontrast_Pruefpaket.zip'
SHA = '0a3aa87ecf495b7c0e850a639821ffe31db8459a36a8512d129836ec72c0521c'
VERSION = '797c613eb9b6d4ec95db23e3e00af9ac6657f24b'
MATHLIB = 'f897ebcf72cd16f89ab4577d0c826cd14afaafc7'
DEPENDENCIES = 'd1208145605d20579ecc91977126e7647e0216a3f7b7d2b9a55d33d040bcd0b8'
ALLOWED = {'propext', 'Classical.choice', 'Quot.sound'}
FLAGS = ['-DwarningAsError=true']
PYTHON = [sys.executable, '-I', '-B', '-S']

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def sealed():
    assert sha(PRE) == SHA
    table = {}
    for line in (ROOT / 'SHA256SUMS').read_text(encoding='utf8').splitlines():
        h, name = line.split('  ',1)
        assert not Path(name).is_absolute() and '..' not in Path(name).parts
        assert name not in table and sha(ROOT/name)==h, name
        table[name] = h
    for pattern in ['*.lean', 'X6Kausal/*.lean','X6Rand/*.lean','*.py','lakefile.toml','lean-toolchain','*.zip']:
        for path in ROOT.glob(pattern):
            assert path.relative_to(ROOT).as_posix() in table
    print('PASS SHA-256',len(table),'Dateien',flush=True)

def run(command, cwd, env=None):
    p = subprocess.run(command, env=env, cwd=cwd, stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT, encoding='utf8')
    if p.returncode:
        raise RuntimeError(' '.join(command)+'\n'+p.stdout)
    return p.stdout

def data(full):
    sys.path.insert(0,str(ROOT))
    import json,versuch,daten,wechsel,basis,zertifikat
    assert sha(ROOT/'leser.py')=='03c9b2893816921da393073c4f5f9460d956563efd8fd0629351fa4e020ff922'
    assert sha(ROOT/'Raster.json')=='da709ffd3709d791bbcb1689fd6e0d78a977412000f96123ab57bf00513be005'
    with basis.basis() as (home,ta,r,masks):
        order=(ROOT/'X6Kausal/Ordnung.lean').read_text()
        for n in (25,26):
            assert ('def masks'+str(n)+' : List ℕ := '+str(masks[n-25]))in order
        qs={n:r.Case(n)for n in (25,26)}
        extra=daten.generate(qs,ta,r)
        transfer,bad=wechsel.changed(home,r,qs)
        print('PASS 24 neue Lösungen, 24 veränderte Präparationen, 6 Kontrollen, ein unzulässiger Zusatzversuch',flush=True)
        result=versuch.run(home,qs,extra,r,masks,transfer)
        result.update(Neu=extra,Transferdaten=dict(states=transfer,rejected=bad))
        for k,v in result.items():
            assert versuch.enc(v)==(ROOT/(k+'.json')).read_bytes(),k
            print('PASS',k+'.json','bytegleich',flush=True)
        assert zertifikat.certificate(result['Ergebnis']['changes'])==(ROOT/'X6Kausal/Zertifikat.lean').read_text()
        print('PASS 97 verschiedene Messpakete, 88 Zeitvergleiche, ganzzahlige Zertifikate und Fehlerschranken',flush=True)
        if full:
            print(run(PYTHON+['verify.py','--full','--data-only'],home).strip(),flush=True)

def expected():
    names = []
    for path in sorted((ROOT / 'X6Kausal').glob('*.lean')):
        raw = path.read_text(encoding='utf8')
        src = re.sub(r'/-.*?-/', '', raw, flags=re.S)
        src = re.sub(r'--[^\n]*', '', src)
        assert not re.search(r'\b(sorry|admit|sorryAx|axiom|unsafe|native_decide|extern|implemented_by)\b',src),path
        ns = []
        for line in src.splitlines():
            if line.startswith('namespace '):
                ns.append(line.split()[1])
            if line.startswith('end ') and not line.startswith('end Blocks'):
                assert ns.pop()==line.split()[1]
            if line.startswith(('theorem ','lemma ')):
                names.append('.'.join(ns+[re.split(r'[\s(:{]',line.split()[1])[0]]))
        assert not ns
    assert names == re.findall(r'^#print axioms (.+)$',(ROOT/'Audit.lean').read_text(),re.M)
    assert len(set(names))==len(names) and 'X6Kausal.Schluss.early' in names and 'X6Kausal.Zertifikat.all_tests' in names
    return names

def audit(log, names):
    rows = re.findall(r"'([^']+)' (?:does not depend on any axioms|depends on axioms:\s*\[([^\]]*)\])",log)
    assert [n for n,s in rows]==names, 'Unvollständiges Axiomenprotokoll'
    result = {}
    for n,s in rows:
        used = set(re.findall(r'[\w.]+',s))
        assert used <= ALLOWED, (n,used)
        result[n] = sorted(used)
    return result

def formal(jobs):
    names = expected()
    version = run(['lean','--version'], ROOT).strip()
    assert 'version 4.24.0,' in version and VERSION in version, version
    print(version,flush=True)
    paths = [Path(x).resolve() for x in os.getenv('LEAN_PATH','').split(os.pathsep) if x]
    path = next((p for p in paths if (p/'Mathlib/Data/Real/Basic.olean').exists()), None)
    assert path is not None, 'Mathlib fehlt im LEAN_PATH. Unter Lake bitte lake env verwenden.'
    mr = path.parents[3]
    assert sha(mr/'lake-manifest.json') == DEPENDENCIES
    if (mr/'.git').exists():
        assert run(['git','rev-parse','HEAD'],mr).strip()==MATHLIB
        print('Mathlib Git',MATHLIB,flush=True)
    else:
        print('Mathlib ohne .git, geprüftes Abhängigkeitsmanifest',DEPENDENCIES,flush=True)
    paths = [p for p in paths if p!=ROOT and not (p/'X6Kausal.olean').exists() and not (p/'X6Kausal').is_dir() and not (p/'X6Rand').is_dir()]
    with TemporaryDirectory() as tmp:
        d = Path(tmp)
        (d/'X6Kausal').mkdir()
        (d/'X6Rand').mkdir()
        env = dict(os.environ, LEAN_PATH=os.pathsep.join(map(str,[d]+paths)),LEAN_NUM_THREADS='2')
        src = [ROOT/'X6Rand/Variation.lean']+sorted((ROOT/'X6Kausal').glob('*.lean'))+[ROOT/'X6Kausal.lean']
        dep = {}
        for p in src+[ROOT/'Audit.lean']:
            name = p.relative_to(ROOT)
            shutil.copyfile(p,d/name)
            if p.name!='Audit.lean':
                dep[name]=set(Path(x.replace('.','/')+'.lean') for x in
                    re.findall(r'^import (X6(?:Kausal|Rand)\.\w+)$',p.read_text(),re.M))
        assert dep[Path('X6Kausal.lean')]==set(dep)-{Path('X6Kausal.lean'),Path('X6Rand/Variation.lean')}
        def compile_one(k):
            out = run(['lean']+FLAGS+['-o',str(k.with_suffix('.olean')),str(k)],d,env)
            assert not out.strip(),out
            return k
        done = set()
        with ThreadPoolExecutor(jobs) as pool:
            while len(done)<len(dep):
                ready = sorted(k for k,v in dep.items() if k not in done and v<=done)
                assert ready
                for k in pool.map(compile_one,ready):
                    done.add(k)
                    print('PASS',k.as_posix(),flush=True)
        out = run(['lean']+FLAGS+['Audit.lean'], d, env)
        result = audit(out,names)
        assert result == audit((ROOT/'Axiome.txt').read_text(encoding='utf8'),names)
        print('PASS Audit.lean',len(result),'Sätze, verwendete Axiome',', '.join(sorted(set().union(*result.values()))),flush=True)

if __name__=='__main__':
    if not __debug__:
        raise ValueError('Ohne -O starten')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full',action='store_true',help='Zusätzlich die numerischen Tests aus #534 und dessen Vorstudien wiederholen')
    parser.add_argument('--data-only',action='store_true',help='Nur Datenprüfung, ohne Lean')
    parser.add_argument('--jobs',type=int,choices=[1,2,3,4],default=2)
    args=parser.parse_args()
    sealed()
    data(args.full)
    if not args.data_only:
        formal(args.jobs)
    print('PASS · Prüfung abgeschlossen · P3 HOLD' if not args.data_only else 'PASS · Datenprüfung ohne Lean · P3 HOLD')
