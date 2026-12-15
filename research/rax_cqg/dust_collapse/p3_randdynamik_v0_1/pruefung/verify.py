# SPDX-License-Identifier: Apache-2.0
"""Prüft die Eingabekette und übersetzt alle Lean-Dateien in einem leeren Verzeichnis."""
import argparse, hashlib, os, re, shutil, subprocess, sys
from pathlib import Path
from tempfile import TemporaryDirectory
from concurrent.futures import ThreadPoolExecutor

ROOT = Path(__file__).resolve().parent
PRE = ROOT / 'X6_Randmessung_Pruefpaket.zip'
SHA = '19cfeb78fddf510cf9360e78a47b1743f03460cd1124ecd4d9eaa7a4a7094af6'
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
    for pattern in ['*.lean', 'X6Dynamik/*.lean','X6Rand/*.lean','*.py','lakefile.toml','lean-toolchain','*.zip']:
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
    import studie,start,kernel
    with start.bundle() as (home,r,masks,leser,box):
        result=studie.run(r,masks,leser,box)
        for k,v in result.items():
            assert studie.enc(v)==(ROOT/(k+'.json')).read_bytes(),k
            print('PASS',k+'.json','bytegleich',flush=True)
        assert kernel.source(result['Zustaende'],r)==(ROOT/'X6Dynamik/Zertifikat.lean').read_text()
        print('PASS 18 lokale Einschliessungen, darunter 8 verworfene Kontrollen',flush=True)
        print('PASS alle Ableitungen, 2 stetige Transferintervalle, 14 Uhren und Rekonstruktion der Trägheit',flush=True)
        print('PASS Quellvergleich der 41 + 43 Gleichungsreste',flush=True)
        if full:
            print(run(PYTHON+['verify.py','--full','--data-only'],home).strip(),flush=True)

def expected():
    names = []
    for path in sorted((ROOT / 'X6Dynamik').glob('*.lean')):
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
    assert len(set(names))==len(names) and 'X6Dynamik.Einschluss.certificate' in names and 'X6Dynamik.Zertifikat.residual26' in names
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
    paths = [p for p in paths if p!=ROOT and not (p/'X6Dynamik.olean').exists() and not (p/'X6Dynamik').is_dir() and not (p/'X6Rand').is_dir()]
    with TemporaryDirectory() as tmp:
        d = Path(tmp)
        (d/'X6Dynamik').mkdir()
        (d/'X6Rand').mkdir()
        env = dict(os.environ, LEAN_PATH=os.pathsep.join(map(str,[d]+paths)),LEAN_NUM_THREADS='2')
        src = [ROOT/'X6Rand/Variation.lean']+sorted((ROOT/'X6Dynamik').glob('*.lean'))+[ROOT/'X6Dynamik.lean']
        dep = {}
        for p in src+[ROOT/'Audit.lean']:
            name = p.relative_to(ROOT)
            shutil.copyfile(p,d/name)
            if p.name!='Audit.lean':
                dep[name]=set(Path(x.replace('.','/')+'.lean') for x in
                    re.findall(r'^import (X6(?:Dynamik|Rand)\.\w+)$',p.read_text(),re.M))
        assert dep[Path('X6Dynamik.lean')]==set(dep)-{Path('X6Dynamik.lean'),Path('X6Rand/Variation.lean')}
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
    parser.add_argument('--full',action='store_true',help='Zusätzlich die numerischen Tests aus #535 und dessen Vorstudien wiederholen')
    parser.add_argument('--data-only',action='store_true',help='Nur Datenprüfung, ohne Lean')
    parser.add_argument('--jobs',type=int,choices=[1,2,3,4],default=2)
    args=parser.parse_args()
    sealed()
    data(args.full)
    if not args.data_only:
        formal(args.jobs)
    print('PASS · Prüfung abgeschlossen · P3 HOLD' if not args.data_only else 'PASS · Datenprüfung ohne Lean · P3 HOLD')
