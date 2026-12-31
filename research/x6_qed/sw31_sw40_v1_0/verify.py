"""SW40. Run python3 -IBS verify.py in the repository or the extracted ZIP."""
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
    z=replay(P,'zaehler')
    assert 0.185<z['samples']['7.75']['rises_low_ns'][1][1]<0.186
    cert=replay(P,'gegenprobe')
    assert cert['close']['low_ps']==['<',230] and cert['wide']['count_mismatch']
    replay(P,'kritik')
    data=replay(P,'integration')
    b,c=data['boundary'],data['controls']
    assert b['Z1']==b['Z2'] and b['physical_STARTs']==36001 and b['start_pair_same_record']
    assert b['source6ns']=='count conflict' and b['id']==25824 and b['data_pair_same_record']
    assert b['if_double']==prev['boundary']['oracle'] and b['accepted']==prev['boundary']['reconstructed']
    assert c['positive']['positive'] and not c['negative']['positive'] and c['SW09_edits']==2013
    s=json.loads((P/'status.json').read_bytes())
    assert s['SW35']=='STOP' and s['SW40']=='HOLD' and s['synthetic_only']
    assert all(s['SW'+str(i)]=='NOT_RUN' for i in range(36,40))
    print('REPLAY OK | SW25 reproduced | SW35 STOP in Z | SW36-39 NOT_RUN | SW40 HOLD')


FROZEN = {
    "Pruefplan.md": "392c5a617192efbd924edf83b958f1069b589fc463cd5c2ca56016ad59ca2bb1",
    "SW32.md": "6b9828b3b77b04c304ba81d0a839a0c5a8e5541f49e87e7146484831b3214ccc",
    "SW33.md": "cf0f4e8b4bc277b5c72b0977e53af0f62b0e615410e65237de8ca8c5d1ef5d79",
    "SW34.md": "5d23f760938dd8a67ac965f50095fd2329e33730e7823966005d8f4184e7b2af",
    "SW34_Kritik.md": "85e238987536b89c2fb6da5093863de797cbebd5aaa1d870cbdf9915bf476494",
    "SW35.md": "7d7043a9db5353f62bc8aa4a167c33add750496cf9baba9c1ea9b3c3af060ed4",
    "gegenprobe.json": "a9541a014856aef46cd48ff2c3ffe593a1bb3538380e70a354d08b42c5bb2332",
    "gegenprobe.py": "77ad6b0fa4ac1e676e5af18e6ad86a834f59c5d111dacce4fd90c7bf3cd2202c",
    "integration.json": "cf22cf39bb6fbd2fddfe6e93f983655196d2fcc5bc37ae465b7d0716fdc55f1f",
    "integration.py": "c0ba065f7b7fd104e3822ba04f6251e6822be6c4c5b8bed48710cb2064ee727f",
    "kritik.json": "4a8f05a162e6171496bf8f55e89ca8cf1ee3fbb7f0221a11f1685cdae88c73f2",
    "kritik.py": "db26563f4b79adfba71d977b0af00d44557d3e0d96b4bd8f2956949b44fb8404",
    "reference.json": "3a013fecea3748b04ef5dbd963696c38a4262d0b30b695b914837ebc54c8edbd",
    "status.json": "66d83f157bd26ac3c175f54d0c508baf7b484888d60f9d0c0d03922ffb4b491e",
    "zaehler.json": "45c277c1a371a86264fd7174af7dc9f3811bee74c335db11844695b24cab8c0e",
    "zaehler.py": "cf2c4805e999d3c9dcff7eccc2d38a20cf146eac36b3b7472271d37ba25171e7"
}

if __name__=='__main__':
    main()
