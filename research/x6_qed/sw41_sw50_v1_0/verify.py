"""SW50. Run python3 -IBS verify.py in the repository or the extracted ZIP."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

P=Path(__file__).resolve().parent
ROOT=P/'reference' if (P/'reference').is_dir() else P.parents[2]
OLD=ROOT/'research/x6_qed/sw21_sw30_v1_0'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def replay(directory,name):
    f=directory/(name+'.py')
    out=subprocess.check_output([sys.executable,'-IBS',str(f)],cwd=directory)
    assert out.replace(b'\r\n',b'\n')==(directory/(name+'.json')).read_bytes(),f
    return json.loads(out)


def main():
    if not __debug__:
        raise SystemExit('Run without -O')
    files={p.name:sha(p) for p in P.iterdir() if p.is_file() and p.name!='SHA256SUMS'}
    lines=(P/'SHA256SUMS').read_text('ascii').splitlines()
    assert sorted(lines)==sorted(h+'  '+f for f,h in files.items())
    for f,h in FROZEN.items():
        assert files[f]==h,f
    for f,h in json.loads((P/'reference.json').read_bytes()).items():
        assert sha(ROOT/f)==h,f
    prev=replay(OLD,'abgleich')
    assert prev['boundary']['same_records'] and prev['boundary']['oracle']['L']==4144
    assert prev['boundary']['reconstructed']['L']==4145
    assert prev['local']['single']==prev['local']['pulse_pair']==prev['local']['start_pair']
    sw34=replay(ROOT/'research/x6_qed/sw31_sw40_v1_0','integration')
    assert sw34['boundary']['start_pair_same_record'] and sw34['boundary']['physical_STARTs']==36001
    a=replay(P,'analog')
    first,hidden,load=a['cases'][:3]
    assert first['alarm'][-1]==21 and hidden['alarm'] is None
    assert len(hidden['edges_ns'])==2 and hidden['Z']==[1,1]
    assert len(load['edges_ns'])==1 and len(load['Z_old_node_rises_ns'])==2
    cert=replay(P,'beweis')
    assert cert['gap_ps']==[190,210] and cert['shared']['analog_conflict'] is False
    replay(P,'suche')
    d=replay(P,'serien')
    b,c=d['boundary'],d['controls']
    assert b['physical_STARTs']==36001 and b['starts']==36000 and b['start_pair_same_record']
    assert b['data_pair_same_record'] and b['id']==25824 and b['flags']==[None]*5
    assert len(b['old_cases'])==3 and all(any(v['flags']) for v in b['old_cases'].values())
    assert b['accepted']==prev['boundary']['reconstructed'] and b['if_double']==prev['boundary']['oracle']
    assert c['positive']['positive'] and not c['negative']['positive']
    assert c['SW09_edits']==2013 and c['SW19_after']==c['SW09_block']=='multiplicity'
    s=json.loads((P/'status.json').read_bytes())
    assert s['SW45']=='STOP' and s['SW50']=='HOLD' and s['synthetic_only']
    assert all(s['SW'+str(i)]=='NOT_RUN' for i in range(46,50))
    print('REPLAY OK | SW25 and SW35 reproduced | SW45 STOP in A | SW46-49 NOT_RUN | SW50 HOLD')


FROZEN = {
    "Pruefplan.md": "cd834d30caeff5dc2eac5aefeb18bd7ab7491bdd70f49a1fc195d4f79a5ba8a7",
    "SW42.md": "5ec65eb746b7cae20875e5d279c5f013b16a79ef2457ad46e98cc7a19501d49a",
    "SW43.md": "c6e6d8368b6f23b1bd2d876b6977f78b9378925d156417bc9c607c14a7933308",
    "SW44.md": "e711ac3a2d069846cbfd39d723c45cb54ff436deca08566cabda2b4e9a9d5f9f",
    "SW44_Kritik.md": "f75bb210914822017dc1e784d835d333991423140ec80783be813b3acb9a49db",
    "SW45.md": "d4aa44b745a89d9a824211916079c11badb69ae3b85ef626400de1df8dc6e58e",
    "analog.json": "ea8e74f90e027f7d85cbf0d9366af72c5f0ab3f3c6b4aab05f3e32efe5a3f725",
    "analog.py": "a7e9cccf9e1437161d51fdae5dd32cc3d713a23cb1eaf6d4201b1dac88ebeca1",
    "beweis.json": "692eda43e771d8efad135f2a92a50d5282e6ee2067c533795cce66c508be90ff",
    "beweis.py": "22576887178433e783b4779847be3523141f77b2c90eabd682954ee680b8a5a0",
    "reference.json": "352049faea2ed47ed8d0a021eb73203897c6c91555cc47cc141640a943ab1630",
    "serien.json": "dca61acc5470d93708db9cbcefb2e762099323437fc5a599f57c50cee3cbf125",
    "serien.py": "3ed3b92a455d3be6d0a61005085b3b48a6118634aa44e0c858325c4aecac4ec7",
    "status.json": "f2720896fa0b4b6c099591d03fa9e41a23e76a88b99b47aea69e8b34d1de6f8a",
    "suche.json": "69beb7cb34bb9d5c4e833517d0e9882b37838e3c6368a85266211768acdd5983",
    "suche.py": "fe69696795bb354ebaf406e0e7bfb04ca16f5d88d245278b71fb2eedd29e4cd9"
}

if __name__=='__main__':
    main()
