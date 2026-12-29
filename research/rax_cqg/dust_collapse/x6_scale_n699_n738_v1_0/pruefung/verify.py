# SPDX-License-Identifier: Apache-2.0
"""Validate the archive, reproduce all outputs offline and compare two counts."""
from hashlib import sha256
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parent

def digest(path):
    return sha256(path.read_bytes()).hexdigest()

def main():
    if not __debug__:
        raise SystemExit('Run without -O')
    hashes = {}
    for line in (root/'SHA256SUMS').read_text('utf8').splitlines():
        value, name = line.split('  ',1)
        p = root/name
        assert p.name==name and name not in hashes and not p.is_symlink() and p.is_file(), name
        assert digest(p)==value, name
        hashes[name]=value
    assert set(hashes)=={p.name for p in root.iterdir() if p.name not in ('SHA256SUMS','__pycache__')}
    assert hashes['kern.py']=='a656777168dd235df423f585f568bbaaddc5784ebd7603f4a845a5b6ee23dade'
    meta=json.loads((root/'lauf.json').read_bytes())
    assert hashes['lauf.json'] in (root/'Entscheidung.md').read_text('utf8')
    assert meta['files']=={k:v for k,v in hashes.items() if k not in ('lauf.json','Entscheidung.md')}
    assert meta['revision']=='62caf7e677c0c6de0625d9dd94f18875406a1429'
    assert re.findall(r'^## N(\d+)\b',(root/'Herleitung.md').read_text('utf8'),re.M)==list(map(str,range(699,739)))
    with tempfile.TemporaryDirectory() as tmp:
        for p in root.glob('*.py'):
            shutil.copyfile(p,Path(tmp)/p.name)
        for prog in ['sensor','partner','wirkung','folge','kontrolle']:
            subprocess.run([sys.executable,'-IBS',prog+'.py'],cwd=tmp,check=True)
            if prog!='kontrolle':
                name=prog+'.json'
                assert digest(Path(tmp)/name)==hashes[name],name
            print('PASS',prog,flush=True)
    print('PASS N699–N738 | closed physical growth NOT_RUN | P3 HOLD')

if __name__=='__main__':
    main()
