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
    assert meta['revision']=='f5dd61689c4d89b02dd0c7d5e39f49d9b8ccd6ad'
    assert re.findall(r'^## N(\d+)\b',(root/'Herleitung.md').read_text('utf8'),re.M)==list(map(str,range(749,759)))
    with tempfile.TemporaryDirectory() as tmp:
        for p in root.glob('*.py'):
            shutil.copyfile(p,Path(tmp)/p.name)
        for prog in ['ordnung','symmetrie','runden','kontrolle','schnitt']:
            subprocess.run([sys.executable,'-IBS',prog+'.py'],cwd=tmp,check=True)
            name=prog+'.json'
            assert digest(Path(tmp)/name)==hashes[name],name
            print('PASS',prog,flush=True)
        def read(name):
            return json.loads((Path(tmp)/name).read_text('utf-8'))
        r,c,o,s,f=map(read,('runden.json','kontrolle.json','ordnung.json','symmetrie.json','schnitt.json'))
        assert r['successful_batches']['9']==c['admissible']==2592
        assert r['protocol_count']==26364
        assert r['ordered_partitions']['ICD']['sign']==1 and r['ordered_partitions']['TSR']['sign']==-1
        assert sorted(r['ordered_partitions'])==sorted(x['words'][0] for x in c['adjacent_components'])
        assert o['crossings']==[[1]*3]*3 and o['map_plus_to_minus'][:201]==list(range(201))
        assert [len(s['final']['ideals'][i]) for i in ('3','1','0')]==[8,6,2]
        for a,b,d in zip(r['cuts'],c['artificial_cuts'],f,strict=True):
            assert a['n']==b['new_contacts']==d['k']
            assert a['positive']+a['negative']-a['common']==b['subsets']
            assert a['common']==b['ambiguous_subsets']
            assert a['distinct_counts']==b['counter_vectors']==b['ambiguous_counters']
            assert bool(d['common'])==bool(a['common'])
        assert meta['gate']=='N753 STOP' and meta['dependent']=={f'N{i}':'NOT_RUN' for i in (754,755,756)}
    print('PASS N749–N758 | N753 STOP | N754–756 NOT_RUN | P3 HOLD')

if __name__=='__main__':
    main()
