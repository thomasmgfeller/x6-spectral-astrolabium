# SPDX-License-Identifier: Apache-2.0
"""Validate and replay N819–822 joint stationarity checks, offline and without dependencies."""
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
    assert hashes['Fachpruefung.md']=='b7613d2f0649a9a5a49c440c85d65ac447a432d553da16e4f44affa9bb57b8e8'
    assert hashes['Kontrolle.md']=='1c5054a2973481c3ef496d1f92a7e3d9a809800554c87c13d5b62f59d6167702'
    assert hashes['LICENSE']=='cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30'
    assert hashes['N823.md']=='9d8cb78732bb794b053e2cf86e666527ff65611345fc69d4de8290983938f96a'
    assert hashes['NOTICE']=='1699e29d2ca9ce0518f79446a7714fa41c2b8ce66451729eafe9657c589e760d'
    assert hashes['Pruefplan.md']=='20f58bb4924ba5cea98f4d7dd7b3e186482c112a2ff2a38aeec6a1327b16022a'
    assert hashes['Referenzen.md']=='0fefeee957b144c795ecdad15421c9181c89140e5e174336d163f66b37c42f1f'
    assert hashes['abgleich.py']=='1f85da1c4374d53ff6aeae89488a2050fffc9bb231315e55c405463f272176d0'
    assert hashes['kern.py']=='a656777168dd235df423f585f568bbaaddc5784ebd7603f4a845a5b6ee23dade'
    assert hashes['kontrolle.json']=='3c8792b95937cb475dc61ed1be64dd33af33982cbaa9cb961a5d738477d29366'
    assert hashes['kontrolle.py']=='487171cc62fba1cbf9ebd9a3acf772696bc586f6465d2c3d28191d8d3198bfc9'
    assert hashes['leser.json']=='0d7f2e4ee352cff9cdc0b99d323b54acdab3c963f9b935dc42260dccabd0fcc9'
    assert hashes['leser.py']=='22f81829d6ad25f699ed1a473b771a4a82c8abc12cecd14c695468eca6b65e7e'
    assert hashes['transport.json']=='34e690984691ec710f94d7b6c76207dcda5ac5fc31b1f527756ec68215cfd08c'
    assert hashes['transport.py']=='7cb783f3ec20f41b757844f25d8815e15bc8787ae7a7240082b40400cb3148e6'
    m = json.loads((root/'lauf.json').read_bytes())
    assert m['files']=={k:v for k,v in hashes.items() if k not in ('lauf.json','Entscheidung.md')}
    assert hashes['lauf.json'] in (root/'Entscheidung.md').read_text('utf8')
    assert m['revision']=='5d84f3d4e78586d73f55d7e0b99ae9ec0eae989f'
    assert m['gate']=='N823 STOP' and m['dependent']=={f'N{i}':'NOT_RUN' for i in range(824,828)}
    assert m['P3']=='HOLD' and m['physical_loop']=='NOT_RUN'
    assert re.findall(r'^## N(\d+)\b',(root/'Herleitung.md').read_text('utf8'),re.M)==list(map(str,range(819,829)))
    assert m['Lambda']==0 and m['prior']=='N773 STOP, N774–777 NOT_RUN, N803 STOP, N804–807 NOT_RUN, N813 STOP, N814–817 NOT_RUN'
    def replay(stem):
        out = subprocess.check_output([sys.executable,'-IBS',stem+'.py'],cwd=root,timeout=600)
        result = json.loads(out)
        assert result==json.loads((root/(stem+'.json')).read_bytes()),stem
        return result

    sys.path.insert(0,str(root))
    from abgleich import compare
    a,b,c = map(replay,('leser','kontrolle','transport'))
    compare(a,b,c)
    assert sum(v['count'] for k,v in a['types'].items() if k[1:]=='00')==1980
    assert a['solves']=={'held':3438,'joint':3438}
    status = (root/'Entscheidung.md').read_text('utf8')
    assert all(f'| N{i} | NOT_RUN |' in status for i in range(824,828))
    assert '| N823 | STOP |' in status
    print('PASS N819–N828 | N823 STOP | N824–827 NOT_RUN | P3 HOLD')


if __name__=='__main__':
    main()
