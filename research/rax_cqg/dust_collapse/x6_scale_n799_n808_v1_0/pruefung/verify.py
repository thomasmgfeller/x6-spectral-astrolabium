# SPDX-License-Identifier: Apache-2.0
"""Validate and replay the endpoint and protocol checks, offline and without dependencies."""
import json
import re
import subprocess
import sys
from hashlib import sha256
from pathlib import Path

root = Path(__file__).resolve().parent


def main():
    if not __debug__:
        raise SystemExit('Run without -O')
    hashes = {}
    for line in (root/'SHA256SUMS').read_text('utf8').splitlines():
        value, name = line.split('  ',1)
        p = root/name
        assert p.name == name and name not in hashes and not p.is_symlink() and p.is_file(), name
        assert sha256(p.read_bytes()).hexdigest() == value, name
        hashes[name] = value
    assert set(hashes) == {p.name for p in root.iterdir() if p.name not in ('SHA256SUMS','__pycache__')}
    assert hashes['Fachpruefung.md']=='677fff734868eebb94d638db7e128ebe1e547e196ce45f5eb4915002677446d2'
    assert hashes['Kontrolle.md']=='f5a7a871da81d21e0f6628a737aef13bf26d739ea53ded3091860a0d3e4d6397'
    assert hashes['LICENSE']=='cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30'
    assert hashes['N803.md']=='71b8c5f4af865e005cb20911691ddd79a888b32618031e8e097b6e387bb50d46'
    assert hashes['NOTICE']=='1699e29d2ca9ce0518f79446a7714fa41c2b8ce66451729eafe9657c589e760d'
    assert hashes['Pruefplan.md']=='722791504757835b504ab5c0b3712128296ef386c1d951ce050cd122f53a75a9'
    assert hashes['Referenzen.md']=='ea8db8bbaa95170ef86db5ffdf96c079f2f44839790f9d6364215154ad8a6fe4'
    assert hashes['dynamik.py']=='002e7d5ccc32d3671a2bf6240afbaf6d31075749d30c0a6fd7c9a0c452888084'
    assert hashes['kern.py']=='a656777168dd235df423f585f568bbaaddc5784ebd7603f4a845a5b6ee23dade'
    assert hashes['kontrolle.json']=='3211f036a7945f1f75eb50e8f33f42ee165c7b755f7dd0ec8ee37b0f80a4a129'
    assert hashes['kontrolle.py']=='3577fea576e0d891e04d6383c4bacfdc743ccfee480340fbf029ddc017e02f16'
    assert hashes['testfeld.json']=='1c0149d3738332adcf9ca06860e589269297208c8edd7dae7f9984d1858ef1f7'
    assert hashes['testfeld.py']=='2e5602966e44d4f670652a88cea5179d54ac0dbd56ed0593abf1c7a3f214b07b'
    m = json.loads((root/'lauf.json').read_bytes())
    assert m['files']=={k:v for k,v in hashes.items() if k not in ('lauf.json','Entscheidung.md')}
    assert hashes['lauf.json'] in (root/'Entscheidung.md').read_text('utf8')
    assert m['revision']=='d17671c759d31d4f32640ee73908f8ce943aa566'
    assert m['gate']=='N803 STOP' and m['dependent']=={f'N{i}':'NOT_RUN' for i in range(804,808)}
    assert m['P3']=='HOLD' and m['physical_loop']=='NOT_RUN'
    assert re.findall(r'^## N(\d+)\b',(root/'Herleitung.md').read_text('utf8'),re.M)==list(map(str,range(799,809)))
    assert m['Lambda']==0 and m['prior']=='N773 STOP, N774–777 NOT_RUN'
    def replay(stem):
        out = subprocess.check_output([sys.executable,'-IBS',stem+'.py'],cwd=root,timeout=600)
        result = json.loads(out)
        assert result==json.loads((root/(stem+'.json')).read_bytes()),stem
        return result
    a,b,c = map(replay,('testfeld','kontrolle','abgleich'))
    assert a['counts']==b and b['cases']==c['cases']==704*512
    assert b['accepted']==b['equality']==3552 and b['downhill_fp']==335516
    assert b['accepted_by_k'][1:4]==[1998,1332,222]
    assert a['witnesses']['static_nonempty']==511 and a['witnesses']['allowed_first']==33
    assert a['physical_decider']=='UNDEFINED'
    status = (root/'Entscheidung.md').read_text('utf8')
    assert all(f'| N{i} | NOT_RUN |' in status for i in range(804,808))
    assert '| N803 | STOP |' in status
    assert hashes['n794.json']=='2054c9270e45c0b6f7c3eb3957d7f16b319c80127690303912954ed851e0ed66'
    geo,check=map(replay,('bdg_dimension','intervallcheck'))
    assert geo['exact']==check and len(check['classes'])==5
    print('PASS N799–N808 | N803 STOP | N804–807 NOT_RUN | P3 HOLD')


if __name__=='__main__':
    main()
