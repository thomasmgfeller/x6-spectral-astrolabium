# SPDX-License-Identifier: Apache-2.0
"""Validate and replay the exact integral and independent bound, offline and without dependencies."""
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
    assert hashes['Fachpruefung.md']=='ae7995b3eb48f1d0d069d45a4c055fd7ce5a4b10fe2b01ebc01aec23bd3d883a'
    assert hashes['Kontrolle.md']=='620fc55fe3d92b9ba2108c4721126e7248b38724f40fea238ad830102123821e'
    assert hashes['LICENSE']=='cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30'
    assert hashes['N793.md']=='809c7ba8a1bff9952d3d73e05620e9e79e62725b0658a9ac310222c360a7fc71'
    assert hashes['NOTICE']=='1699e29d2ca9ce0518f79446a7714fa41c2b8ce66451729eafe9657c589e760d'
    assert hashes['Pruefplan.md']=='00b701ef815025c360a47f91882418573b674b7090c126ad5077ddead842fab4'
    assert hashes['Referenzen.md']=='456a620fe29c74dc2db8d4c5d97e08eac532dc459518c4d068c28a6369ced5c1'
    assert hashes['kern.py']=='a656777168dd235df423f585f568bbaaddc5784ebd7603f4a845a5b6ee23dade'
    assert hashes['kontrolle.json']=='32a8abefebc5ed753b5a6841377ab5033a16954ee24b6d00a90b16b140e105d7'
    assert hashes['kontrolle.py']=='13f050a7a41348f46f0b202234d86d888694385a6e898df5b6bd1d091cb2c109'
    assert hashes['volumen.json']=='d0e53508d2bb2b98205576875594a15e57397d0453aea193c83af8f1971111ed'
    assert hashes['volumen.py']=='1d7806461f4b6ef361b69ea624f23888e1a5e3da93a68db68f5327216e1647a0'
    m = json.loads((root/'lauf.json').read_bytes())
    assert m['files']=={k:v for k,v in hashes.items() if k not in ('lauf.json','Entscheidung.md')}
    assert hashes['lauf.json'] in (root/'Entscheidung.md').read_text('utf8')
    assert m['revision']=='341b635d119176716de68a1f8ae834395d69bd62'
    assert m['gate']=='N793 PASS' and m['dependent']=={f'N{i}':'RUN' for i in range(794,798)}
    assert m['P3']=='HOLD' and m['physical_loop']=='NOT_RUN'
    assert re.findall(r'^## N(\d+)\b',(root/'Herleitung.md').read_text('utf8'),re.M)==list(map(str,range(789,799)))
    assert m['Lambda']==0 and m['prior']=='N773 STOP, N774–777 NOT_RUN'
    from fractions import Fraction as F
    from contextlib import redirect_stdout
    from functools import lru_cache
    from io import StringIO
    sys.path.insert(0,str(root))
    import volumen, vergleich
    volumen.counts = lru_cache(maxsize=1)(volumen.counts)
    with redirect_stdout(StringIO()) as buf:
        volumen.main()
    a = json.loads(buf.getvalue())
    b = json.loads(subprocess.check_output([sys.executable,'-IBS','kontrolle.py'],cwd=root))
    c = json.loads(json.dumps(vergleich.compare(volumen.counts()[1]),default=str))
    for name,data in [('volumen',a),('kontrolle',b),('vergleich',c)]:
        assert data==json.loads((root/(name+'.json')).read_bytes())
    assert a['percolation_half_exponent']==17311 and a['J_hits']==12
    assert a['J_x6']==b['x6']==c['laws']['X6']['111111111']=='1/18'
    assert a['J_csg']==c['laws']['CSG0']['111111111']
    assert F(a['J_csg'])==F(a['J_extensions'],a['J_aut']*a['labelled_total'])
    assert F(a['J_csg'])>F(b['lower_bound'])>F(8,125)>F(1,18)
    assert c['TV_control']=='0' and c['TV']['X6_CSG201']=='1/10'
    assert c['laws']['CSG198']['111111111']=='9/70'
    assert c['laws']['CSG201']['111111111']=='4/45'
    assert len(c['extensions'])==5 and list(sorted(c['extensions']))==a['classes']
    print('PASS N789–N798 | N793 PASS | N773 STOP | N774–777 NOT_RUN | P3 HOLD')


if __name__=='__main__':
    main()
