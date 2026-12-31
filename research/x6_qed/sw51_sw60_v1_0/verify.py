"""SW60. Run python3 -IBS verify.py in the repository or the extracted ZIP."""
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
    if '--history' in sys.argv:
        v=replay(OLD,'abgleich')['boundary']
        w=replay(OLD.parent/'sw31_sw40_v1_0','integration')['boundary']
        x=replay(OLD.parent/'sw41_sw50_v1_0','serien')['boundary']
        assert v['same_records'] and w['start_pair_same_record'] and x['data_pair_same_record']
        assert x['accepted']==v['reconstructed'] and x['if_double']==v['oracle']
    assert len(replay(P,'duo')['cases'][1]['node'])==2
    assert replay(P,'beweis')['off_gap_gt']==3140
    attack=replay(P,'suche')
    assert attack['scan']['suspect']==[]
    assert attack['replacement_4250_ps']['double_survives']==dict(A=False,B=False,AB=True,none=False)
    d=replay(P,'serien')
    b,c=d['boundary'],d['controls']
    assert b['physical_STARTs']==36001 and b['starts']==36000 and b['id']==25824
    assert b['accepted_single']['positive'] and not b['if_double']['positive']
    assert b['accepted_single']['L']==4145 and b['if_double']['L']==4144
    assert len(b['cases'])==5 and all(z['block'] for z in b['cases'].values())
    for name in ('shift_START','shift_data'):
        case=b['cases'][name]
        assert case['silent_A']=='B width' and case['silent_B']=='multiplicity'
    assert c['positive']['positive'] and not c['negative']['positive']
    assert c['SW09_edits']==2013 and c['SW19_after']==c['SW09_block']=='multiplicity'
    y=replay(P,'folge')
    assert y['SW56']['corners']['accepted']==6144 and y['SW57']['union_upper']<.01
    assert y['SW58']['subtotal_bytes']==68500760
    runs=replay(P,'system59')['series']
    assert [r['verdict'] for r in runs]==[True,False,True]
    assert all(r['ids_checked']==36000 and r['verdict']==r['independent'] for r in runs)
    assert len(runs[0]['rejected'])==3
    s=json.loads((P/'status.json').read_bytes())
    assert s['SW55']=='PASS' and s['SW60']=='HOLD' and s['synthetic_only']
    assert all('SW'+str(i) in s for i in range(51,61))
    print('REPLAY OK | SW55 PASS in D | SW60 HOLD')


FROZEN = {
    "Pruefplan.md": "b13331d98b992ef695b4404a80df2fdaaf7f5c42f3fc17881a7e5d888cc8ff0f",
    "README.md": "8f7c6e0d0bd12cce20eec1285c04e6eb3ec9f5091f24c66e4cfdfa8f69a729b2",
    "SW52.md": "ac0fa4f911d7cc236577c73303a091a721982e19d35dc0f8697e113bdced6ad1",
    "SW53.md": "56799409caa636c3ebd8e6897020d74e9704d9c54f16c79818485951d4e06236",
    "SW54.md": "86337c62bd42c640114baea2ca7efaa342aec22103a6e9aa24842eba1f28d26c",
    "SW54_Kritik.md": "406eeb1d8b9e0393e8db0e663c71c713b174c2d63e5548b5b3fe2b7d7bae45e5",
    "SW55.md": "48787e3914cad782f1bd6b0be465f831b614e793809288eb8a14044e96e41cd3",
    "SW56_SW58.md": "7cb0c0ed0c77ed251be83b96ff20aa46558857450747f6e5d404c39023b0868d",
    "SW59-Blindplan.md": "3d6dc67e1b13b1308c8e236f24371cc85cb9ebc173a1da1e984f40bffefa218d",
    "SW59.md": "ee19a2e3bfba8ea93f929b6c298d692520aa8ddddae1bcd251cbd31251462c6f",
    "beweis.json": "227b408412b78699a5dee4b7dcca16946d329bab21b6554aede7879f350ba526",
    "beweis.py": "4ec3fc2e96bcfd3723549fc54c56422e27de2a4eaa7ab5bdaad85de2666613a2",
    "duo.json": "cd5f7cf424b9b455cc4f138dd6a36d4162a8c51909a1afced5ff79a5a8fd2b04",
    "duo.py": "e0785d5b0083f8d789fd824e924d6a52a893e94b51683278e3bec42d16130f19",
    "folge.json": "fc1c3d7ae7e1e496dd8ccf88953e7335bba3151e3f0ccb6a71feac013ad43a0e",
    "folge.py": "5210d2c65e636dcb77ca5ce30b248b08805bffae9c0d61b38c0dc1ac8e41adde",
    "reference.json": "e0b122607c52b186fb32e4f5b83948319c183618e4619fddd9704fbe8d7dd534",
    "serien.json": "2cbfda883716af8b3b56892aac5745ab97fc6716429a4140ca08e11030f323b4",
    "serien.py": "a5155b1e4fc32d3a383a1dc35114618c1a2d9653a8a2b00a1faba3498e4d7500",
    "status.json": "48f2bdcb9c3abf297b3daaa8dfbf97427c60d68f626ad411a3c0f833b28a007d",
    "suche.json": "7bafeddd4df28720de81f4f9e3281bcae9214766b5c90dde25da527ae8c0c5ab",
    "suche.py": "90a021df33c265c1d2e418dcaa33b41d1748ff3ac4ce1677197e6b2b3a289a3d",
    "system59.json": "b2283597df45f55f9a3f6917e7e6bc4db4f6fc4e45918d079bf1f035a7663428",
    "system59.py": "1fd877d5a4fae6e1c055dbf72156c066651f0081f440ad690d5ca1dd11149772"
}

if __name__=='__main__':
    main()
