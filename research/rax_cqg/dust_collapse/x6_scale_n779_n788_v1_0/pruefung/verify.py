# SPDX-License-Identifier: Apache-2.0
"""Validate and replay four calculations, offline and without dependencies."""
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
    assert hashes['N783.md']=='2a829ac931102717033c09a55c1eb98ee3d7c3af89fc49228d4f64d55f4f4e07'
    assert hashes['Pruefplan.md']=='a804b0c1f91b0f69b7617362b46efadce70450a49f0af531a92ee0af95e0064e'
    assert hashes['vergleich.py']=='ff6e45681c76bcd61a06bd131fc1eeeae55e5e0fa0659c40574d8dac4dd95f85'
    assert hashes['vergleich.json']=='bc5e3055ca9710d492a9781c943e9dd3906eecad86d2e138b26cd1f1db3beee3'
    assert hashes['kontrolle.py']=='55eaefa5c2ee9c66d7ddb7b8e7c763f84b29e77de0df927785fb31964f9aa7e3'
    assert hashes['kontrolle.json']=='364aed2947a52f4666a0e8f860b1e0a63682697e2572dc3fb6614692393e0edb'
    assert hashes['Fachpruefung.md']=='b480be10afec7cd34e0a9ec4e74732380f4d1bbc9e3dbea261aa6d78d325d018'
    assert hashes['Kontrolle.md']=='7e58ee56640297894f36ef05a0ccf1fb98ab30b55a81aa31a43c2b4835e6bbe8'
    assert hashes['Referenzen.md']=='5884fbc1b460329a08b02c116f119243afe7193b4bded770ec4667ac370f8cfb'
    m = json.loads((root/'lauf.json').read_bytes())
    assert m['files']=={k:v for k,v in hashes.items() if k not in ('lauf.json','Entscheidung.md')}
    assert hashes['lauf.json'] in (root/'Entscheidung.md').read_text('utf8')
    assert m['revision']=='86f6638b43e9e4c2306277b1280b9bc206317405'
    assert m['gate']=='N783 PASS' and m['dependent']=={f'N{i}':'RUN' for i in range(784,788)}
    assert m['P3']=='HOLD' and m['physical_loop']=='NOT_RUN'
    assert re.findall(r'^## N(\d+)\b',(root/'Herleitung.md').read_text('utf8'),re.M)==list(map(str,range(779,789)))
    def replay(stem):
        output = subprocess.check_output([sys.executable,'-IBS',stem+'.py'],cwd=root)
        assert json.loads(output)==json.loads((root/(stem+'.json')).read_bytes())
        return json.loads(output)
    from fractions import Fraction as F
    assert hashes['kern.py']=='a656777168dd235df423f585f568bbaaddc5784ebd7603f4a845a5b6ee23dade'
    assert m['Lambda']==0 and m['prior']=='N773 STOP, N774–777 NOT_RUN'
    a,b = replay('vergleich'), replay('kontrolle')
    assert F(*a['x6'])==F(b['J_rounds'])==F(1,18)
    assert F(*a['csg'])==F(b['J_sockets'])==F(4,45)
    assert F(*a['csg'])-F(*a['x6'])==F(a['delta'])==F(1,30)
    e,c = replay('enden'), replay('klassencheck')
    main_case = e['scan'][1]
    assert main_case['free_law']==[[s,str(F(p,36)),str(F(q,720))] for s,p,q in c]
    assert [len(main_case[k+'_law']) for k in ('named','marked','free')]==[21,8,5]
    assert main_case['tv_free']=='1/10' and main_case['mean_D']==['3','13/5']
    assert len(e['preparations'])==11 and len(e['scan'])==8
    assert [r['free'] for r in e['scan']]==[3,5,9,13,21,29,42,56]
    print('PASS N779–N788 | N783 PASS | N773 STOP | N774–777 NOT_RUN | P3 HOLD')


if __name__=='__main__':
    main()
