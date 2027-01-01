"""Verify SW91–100 and the aggregate record. Python 3.12, standard library."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

P = Path(__file__).resolve().parent
ROOT = P.parents[2]


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def test(name,cached=False):
    wanted = (P/(name+'.json')).read_bytes()
    if not cached:
        actual = subprocess.check_output([sys.executable,'-IBS',name+'.py'],cwd=P)
        assert actual.replace(b'\r\n',b'\n')==wanted,name
    return json.loads(wanted)


def main():
    if not __debug__:
        raise RuntimeError('Assertions required')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick',action='store_true',help='Use archived full series')
    quick = parser.parse_args().quick
    assert sorted((P/'SHA256SUMS').read_text().splitlines())==sorted(
        digest(f)+'  '+f.name for f in P.iterdir() if f.is_file() and f.name!='SHA256SUMS')
    for name,value in json.loads((P/'reference.json').read_bytes()).items():
        assert digest(ROOT/name)==value,name
    a = test('zeit92')
    old = json.loads((P.parent/'sw81_sw90_v1_0/zeit82.json').read_bytes())
    for block,idx in [('F',0),('G_and_H',3)]:
        for key in ('peak_as','first_peak_index','over_50ps','marks','samples'):
            assert a[block][key]==old['grid'][idx][key]
    assert a['edges']['control_nearest_R_mark_min_ps']==363
    assert a['edges']['paired_edge_radius_ps']==150 and a['continuous_ps']['P']==49
    gate = test('fenster93')
    assert gate['window_ps']['180']=='R window' and gate['window_ps']['190']=='clear'
    critical = test('kritik94')
    assert [x['R_records_low'] for x in critical['low_tests']]==[False,True]
    d = test('pruefung94')
    assert len(d['earlier'])==14 and len(d['isolated'])==18
    assert len(d['sw85'])==20 and all(x[3:]==['R window']*2 for x in d['sw85'])
    assert len(d['sweep'])==93 and [x[:2] for x in d['sweep']]==critical['sweep']['local_matches_ps_mV']
    assert d['internal']['R_ps_from_start']==critical['witness']['R_stamps_ps']==[4940,7940]
    assert d['internal']['results']['hold']==['loss'] and d['internal']['P_in']=='0110'
    assert d['internal']['P_out']=='0111' and d['internal']['equal_banks']
    series = test('serien94',quick)
    prior = json.loads((P.parent/'sw81_sw90_v1_0/system84.json').read_bytes())
    assert len(prior)==len(series)==3 and [s['SW16'] for s in series]==[True,False,True]
    for s,g in zip(series,prior):
        assert s['ids']==36000 and s['bits_per_bank']==14400300
        assert s['P_sha256']==g['sha256'] and s['bounds']==g['bounds']
        assert s['markers_per_clock']==92 and s['min_report_distance_ps']==350
    t = series[0]['controls']
    assert t['P24']==t['intact24']==t['AB_25824']=='R window'
    assert t['P25']=='P/Q' and t['both25']=='R level'
    assert t['C_internal_26']==dict(actual_P=0,stored_P=1,equal_ids=36000,
                                     SW16=True,equal_records=True)
    ledger = test('bilanz100')
    assert len(ledger['not_run'])==24 and ledger['steps']['SW100']=='HOLD'
    info = json.loads((P/'status.json').read_bytes())
    assert info['synthetic_only'] and not info['qkd_release']
    print('SW91–100 OK | SW85 STOP | SW95 STOP | SW100 HOLD |',
          'archived series' if quick else 'full')


if __name__=='__main__':
    main()
