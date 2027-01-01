"""Recompute original cases on the predecessor readers and SW111."""
import json
from pathlib import Path
import subprocess
import sys

P = Path(__file__).resolve().parent.parent


def replay(folder, name):
    base = P / folder
    out = subprocess.check_output([sys.executable, '-IBS', name+'.py'], cwd=base)
    assert out.replace(b'\r\n', b'\n') == (base/(name+'.json')).read_bytes()
    return json.loads(out)


def compare():
    i = replay('sw101_sw110_v1_0', 'vergleich104')
    s = 'sw111_sw120_v1_0'
    j = replay(s, 'vergleich114')
    z = replay(s, 'zelle113')
    a = replay(s, 'protokoll114')
    t = replay(s, 'zeit112')
    for key in ('sw85','sw95'):
        assert [[r[0],250,r[1],r[2]] if key=='sw85' else [*r[:2],27,4] for r in i[key]] == [
            r[:4] for r in j[key]]
        assert all(r[-2:] == ['E transition','J window'] for r in j[key])
    assert all(j['short'][ind]['20']==['loss'] and
               j['short'][ind]['40']=='J window' for ind in ('23','26'))
    return dict(SW85=len(j['sw85']),SW95=len(j['sw95']),intact=len(j['intact']),
                earlier=len(j['earlier']), widths=j['short'], protocols=a['missing_duplicate_stale'],
                P=t['dual']['registers']['P'], codes=len(z['matrix']))


if __name__ == '__main__':
    print(json.dumps(compare(), indent=2, sort_keys=True))
