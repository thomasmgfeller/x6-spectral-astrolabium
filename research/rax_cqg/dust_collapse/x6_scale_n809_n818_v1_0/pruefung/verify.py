# SPDX-License-Identifier: Apache-2.0
"""Validate and replay N809–812 static and causal checks, offline and without dependencies."""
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
    assert hashes['Fachpruefung.md']=='38301275a0aaa9aadee27850e7cc8d2fab77758a29f4c27664a569866c5b934a'
    assert hashes['Kontrolle.md']=='f7c9c76a655ccf0ae9e44cf67f0c9bd84b55482d2591ac5390640099f7f2f98e'
    assert hashes['LICENSE']=='cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30'
    assert hashes['N813.md']=='f478680014b5c778a8435349f734bf0388934004788803acd265fd6a9c044e3a'
    assert hashes['NOTICE']=='1699e29d2ca9ce0518f79446a7714fa41c2b8ce66451729eafe9657c589e760d'
    assert hashes['Pruefplan.md']=='27d3e23e82e445835f8dd4c124139476d2c5032ea05e71a19cbe4ab3e8b8ac13'
    assert hashes['Referenzen.md']=='fe49883c0d148d5f506abba47bea07238b6dad271c713e0ad7a856fe53a5296e'
    assert hashes['abgleich.json']=='4b1d953878e379d096d66f1711bdc21591fe01c69888e5f64ca807a099288081'
    assert hashes['abgleich.py']=='f476e06a355a79aebf47bbfb20e849368b652639b0d98906c3c862a68f117bdd'
    assert hashes['antwort.json']=='ea553e69973d0a1c49d6bbd500d40dab3391def627c336e804a058b83f9e37ff'
    assert hashes['antwort.py']=='fab609184aaf3a5477abe5db4d7426e7ca658c3f282335936948afb3a7683baa'
    assert hashes['gruppen.py']=='837f7f4ec724497dd508ed9cedef33b55a7e914265ae42134643b18b4985dca6'
    assert hashes['kern.py']=='a656777168dd235df423f585f568bbaaddc5784ebd7603f4a845a5b6ee23dade'
    assert hashes['kontrolle.json']=='c7f15a747befc28e50310108a7787c1196bcf3dfe90dd50f098efa39649f3afa'
    assert hashes['kontrolle.py']=='8420cda09dcc0d86a30107472e24c57e4310c083b0146264b22a3303dd6068fa'
    m = json.loads((root/'lauf.json').read_bytes())
    assert m['files']=={k:v for k,v in hashes.items() if k not in ('lauf.json','Entscheidung.md')}
    assert hashes['lauf.json'] in (root/'Entscheidung.md').read_text('utf8')
    assert m['revision']=='87adc26bfa1afb09fddef7db44f7f525d3ca4805'
    assert m['gate']=='N813 STOP' and m['dependent']=={f'N{i}':'NOT_RUN' for i in range(814,818)}
    assert m['P3']=='HOLD' and m['physical_loop']=='NOT_RUN'
    assert re.findall(r'^## N(\d+)\b',(root/'Herleitung.md').read_text('utf8'),re.M)==list(map(str,range(809,819)))
    assert m['Lambda']==0 and m['prior']=='N773 STOP, N774–777 NOT_RUN, N803 STOP, N804–807 NOT_RUN'
    def replay(stem):
        out = subprocess.check_output([sys.executable,'-IBS',stem+'.py'],cwd=root,timeout=600)
        result = json.loads(out)
        assert result==json.loads((root/(stem+'.json')).read_bytes()),stem
        return result
    from fractions import Fraction as Q
    a,b,c = map(replay,('antwort','kontrolle','abgleich'))
    assert a['matrices']==b['matrices']==55
    assert a['kernels']==2*b['probes']==1870
    assert a['transports']==2*b['transported']==134640
    assert c['local_pairs']==9*a['kernels']
    assert a['sum_norm2']==b['sum_squares']==927
    assert a['double_hits']==b['bilateral_double']
    assert a['inclusive_X'][2]==b['shared_receivers']==0
    assert a['driven_readout']=='UNDEFINED' and a['delta']==m['delta']=='1/10000'
    assert sum(a['histogram'])==4282
    for key,other in [('held','fixed'),('stationary','stationary')]:
        data = b['response'][other]
        assert abs(Q(data['gamma'])-Q(a[key]['gamma']))<=Q(1,2*10**12)
        assert list(map(Q,data['shift'][2]))==[Q(a[key]['change_time']),Q(a[key]['change_weight'])]
    assert Q(a['stationary']['change_time'])==Q(1,80000)
    assert subprocess.check_output([sys.executable,'-IBS','gruppen.py'],cwd=root,timeout=600).split()==[b'55',b'141',b'1']
    status = (root/'Entscheidung.md').read_text('utf8')
    assert all(f'| N{i} | NOT_RUN |' in status for i in range(814,818))
    assert '| N813 | STOP |' in status
    print('PASS N809–N818 | N813 STOP | N814–817 NOT_RUN | P3 HOLD')


if __name__=='__main__':
    main()
