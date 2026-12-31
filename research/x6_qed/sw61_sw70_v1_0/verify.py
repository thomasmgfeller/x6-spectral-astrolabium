"""SW70. From Git checkout or offline archive. Python 3.11+, no -O."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

P=Path(__file__).resolve().parent
root=P/'reference' if (P/'reference').is_dir() else P.parents[2]
q=root/'research/x6_qed'
prev=q/'sw51_sw60_v1_0'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def replay(name,folder=P,short=False):
    file=folder/(name+'.json')
    if short and '--quick' in sys.argv and '--history' not in sys.argv:
        return json.loads(file.read_bytes())
    result=subprocess.check_output([sys.executable,'-IBS',str(folder/(name+'.py'))],cwd=folder)
    assert result.replace(b'\r\n',b'\n')==file.read_bytes(),file
    return json.loads(result)


def main():
    if not __debug__:
        raise RuntimeError('disable optimizations')
    files=[p for p in P.iterdir() if p.is_file() and p.name!='SHA256SUMS']
    assert sorted((P/'SHA256SUMS').read_text().splitlines())==sorted(sha(f)+'  '+f.name for f in files)
    for path,value in json.loads((P/'reference.json').read_bytes()).items():
        assert sha(root/path)==value,path
    if '--history' in sys.argv:
        assert replay('abgleich',q/'sw21_sw30_v1_0')['boundary']['same_records']
        assert replay('integration',q/'sw31_sw40_v1_0')['boundary']['start_pair_same_record']
        assert replay('serien',q/'sw41_sw50_v1_0')['boundary']['data_pair_same_record']
        assert replay('beweis',prev)['off_gap_gt']==3140
        assert replay('suche',prev)['replacement_4250_ps']['double_survives']['AB']
        assert replay('serien',prev)['boundary']['cases']['shift_START']['silent_A']=='B width'
    r=replay('trio')['cases'][1]
    assert r['old_AB']=='accepted' and len(r['after'])==2 and r['C']==[[4,6]]
    assert r['decisions']['AB']=='C length' and r['decisions']['ABC']=='accepted'
    assert replay('grenzen')['ps']['pause_gt']==3400
    assert replay('klassen')['rejected_bit_flips']==2264
    assert not replay('suche64')['scan']['suspect']
    series=replay('serien64',short=True)
    b,c=series['boundary'],series['controls']
    assert b['id']==25824 and b['physical_STARTs']==36001
    for case in ('shift_START','shift_data'):
        assert b['cases'][case]['silent_AB']=='C length'
    assert b['accepted_single']['positive'] and not b['if_double']['positive']
    assert c['positive']['positive'] and not c['negative']['positive']
    assert c['SW09_edits']==2013
    f=replay('folge70',short=True)
    assert f['corners']=={'single':8192,'C length':8192}
    assert f['capacity']['total']==77500950
    assert replay('sw68')['all_match']
    blind=replay('blind69',short=True)
    assert [v['verdict'] for v in blind['series']]==[True,False,True]
    assert all(v['ids_checked']==36000 and v['verdict']==v['independent'] for v in blind['series'])
    assert len(blind['series'][0]['rejected'])==4
    status=json.loads((P/'status.json').read_bytes())
    assert status['SW65']=='PASS' and status['SW70']=='HOLD' and status['synthetic_only']
    assert all('SW'+str(i) in status for i in range(61,71))
    print('REPLAY OK | SW65 PASS in E | SW70 HOLD',*sys.argv[1:])


if __name__=='__main__':
    main()
