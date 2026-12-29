# SPDX-License-Identifier: Apache-2.0
"""Validate the archive, reproduce all outputs offline and compare independent calculations."""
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
    assert meta['revision']=='ac9fe30212316cf1902d7f158b263ac28e0cf9bf'
    assert re.findall(r'^## N(\d+)\b',(root/'Herleitung.md').read_text('utf8'),re.M)==list(map(str,range(759,769)))
    with tempfile.TemporaryDirectory() as tmp:
        for p in root.glob('*.py'):
            shutil.copyfile(p,Path(tmp)/p.name)
        for prog in ['kegel','wirkung','polynom','kontrolle']:
            subprocess.run([sys.executable,'-IBS',prog+'.py'],cwd=tmp,check=True)
            name=prog+'.json'
            assert digest(Path(tmp)/name)==hashes[name],name
            print('PASS',prog,flush=True)
        def read(name):
            return json.loads((Path(tmp)/name).read_text('utf-8'))
        from fractions import Fraction
        k,w,p,c=map(read,('kegel.json','wirkung.json','polynom.json','kontrolle.json'))
        assert hashes['Pruefplan.md']=='8516b06445ad6ae0d70d4a8284e000e82562a50db3eacfc2fc7e00b6a16f5721'
        assert (k['events'],k['relations'])==(210,4474)
        assert k['cone_histogram_new']==dict(strict={'0':210},inclusive={'0':201,'1':9})
        assert k['times']['possible_new_counts']==[0,9]
        assert [w[x] for x in ('static_subsets','reaction_profiles','action_values')]==[512,328,10]
        assert round(Fraction(p['free']),12)==Fraction(w['gamma'])==Fraction(w['gamma_midpoint_check'])
        assert Fraction(p['fixed'])<0
        for i,t in enumerate(w['cuts']):
            assert i==t['k']
            assert p['rank_det'][str(i)]=={'+':t['plus'],'-':t['minus']}
            assert t['reaction_profiles']==c['single'][i][2]
        assert c['kinds']==dict(identical=30,partial=12,separate=3)
        assert c['transport_checks']==7776
        assert sum(not m['all_times'][2] for m in c['channel_masks'])==16
        assert meta['gate']=='N763 STOP' and meta['dependent']=={f'N{i}':'NOT_RUN' for i in (764,765,766)}
    print('PASS N759–N768 | N763 STOP | N764–766 NOT_RUN | P3 HOLD')

if __name__=='__main__':
    main()
