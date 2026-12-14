"""Independent local rebuild from sources with installed Lean 4.24 and Mathlib."""
import concurrent.futures as cf
import hashlib, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

base = Path(__file__).resolve().parent
os.chdir(base)
if not __debug__:
    sys.exit('Use Python without -O.')
def need(ok, msg):
    if not ok:
        sys.exit(msg)

manifest = Path('SHA256SUMS')
if manifest.exists():
    for line in manifest.read_text(encoding='utf8').splitlines():
        h, f = line.split('  ', 1)
        need(hashlib.sha256(Path(f).read_bytes()).hexdigest() == h, 'Hash mismatch ' + f)
    print('PASS SHA256SUMS', flush=True)

version = subprocess.check_output(['lean', '--version'], text=True).strip()
print(version, flush=True)
need('version 4.24.0,' in version, 'Expected Lean 4.24.0')
need('f897ebcf72cd16f89ab4577d0c826cd14afaafc7' in Path('lakefile.toml').read_text(),
     'Wrong Mathlib pin')
sources = sorted(Path('X6').glob('*.lean')) + sorted(Path('PPP').glob('*.lean'))
names = []
for f in sources:
    src = f.read_text(encoding='utf8')
    need(not re.search(r'\b(sorry|admit|axiom|unsafe|native_decide)\b', src), 'Forbidden token ' + str(f))
    ns = re.search(r'^namespace (.+)$', src, re.M)[1]
    names.extend(ns+'.'+n for n in re.findall(r'^theorem (\w+)', src, re.M))
need(Path('Audit.lean').read_text() == 'import PPP\n\n' +
     ''.join('#print axioms '+n+'\n' for n in names), 'Incomplete axiom list')
with tempfile.TemporaryDirectory(prefix='x6_lean_') as t:
    root = Path(t)
    (root/'X6').mkdir()
    (root/'PPP').mkdir()
    for p in sources + [Path('X6.lean'), Path('PPP.lean'), Path('Audit.lean')]:
        shutil.copyfile(p, root/p)
    env = os.environ.copy()
    path = [str(Path(d).resolve()) for d in env.get('LEAN_PATH','').split(os.pathsep) if d]
    env['LEAN_PATH'] = os.pathsep.join([t] + [d for d in path if d != str(base)])
    def lean(*args):
        job = subprocess.run(['lean','-j2','-s65536',*args],cwd=t,env=env,text=True,
                             encoding='utf8',stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        need(job.returncode == 0 and 'warning:' not in job.stdout, job.stdout or str(job.returncode))
        return job.stdout
    def build(mod):
        p = mod
        out = lean('-o',p+'.olean',p+'.lean')
        need(not out.strip(),out)
        print('PASS '+p,flush=True)
    def chain(*mods):
        for m in mods:
            build(m)
    with cf.ThreadPoolExecutor(max_workers=3) as pool:
        chain('X6/Kernel','X6/Majorant')
        geom = pool.submit(chain,'X6/Geometry','X6/Flat')
        chain('X6/Limit','X6/Boundary','X6/Gauss','X6/Primitive','X6/Uncut')
        geom.result()
        chain('X6/Radial','X6','PPP/Weights','PPP/Draws','PPP/Source','PPP/Mecke','PPP/Process')
        pgfl = pool.submit(build,'PPP/Functional')
        chain('PPP/Readout','PPP/Operator')
        glue = pool.submit(build,'PPP/Glue')
        cone = pool.submit(build,'PPP/Cone')
        chain('PPP/Square','PPP/Reduction','PPP/Mass','PPP/Wedge')
        for job in [pgfl,glue,cone]:
            job.result()
    build('PPP')
    need(all((root/p.with_suffix('.olean')).exists() for p in sources),'Missing module')
    dump = lean('Audit.lean')
    lines = dump.strip().splitlines()
    need(len(lines) == len(names), 'Incomplete output\n'+dump)
    free = 0
    for name,line in zip(names,lines):
        if line == "'"+name+"' does not depend on any axioms":
            free += 1
            continue
        match = re.fullmatch("'"+re.escape(name)+r"' depends on axioms: \[([^\]]+)\]",line)
        need(match and set(match[1].split(', ')) <= {'Classical.choice','Quot.sound','propext'},line)
    if Path('Axiome.txt').exists():
        need(dump == Path('Axiome.txt').read_text(), 'Axiom log differs')
    else:
        Path('Axiome.txt').write_text(dump,encoding='utf8')
    print('PASS',len(names),'public theorems,',free,'axiom-free, no additional axioms.')
