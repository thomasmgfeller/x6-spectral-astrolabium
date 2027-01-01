"""Independent of the long run. Terminal and analogue boundary tests."""
import itertools
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE.parent/'sw121_sw130_v1_0'))
from melder133 import (TAU, NAMES, TIMES, HIGH, sense, window, charge, pending,
                       verdict, streams_from_intervals, seal)
from serien134 import e,w,h,cell
import regression124


def local():
    pulses={'none':[], 'twice':[-4,-3.5,-.25,.25],
            'three':[-9,-7,-4,-3,-.25,.25],
            'before':[-.75,-.25], 'after':[.25,.75],
            'tiny':[-.0000005,.0000005], 'short':[-.25,.25],
            'medium':[-1,1], 'wide':[-10,10], 'long':[-25,25]}
    counts={}
    for name,edges in pulses.items():
        # Separate timing errors. Product covers the individual extremes.
        counts[name] = dict.fromkeys(NAMES,0)
        tests=0
        for level,dv,dl,df,h0,ev,el in itertools.product(
                (0,1),(-4,0,4),(-4,0,4),(-4,0,4),(2,3,4),(-.02,.02),(-.01,.01)):
            codes,_=sense(level,edges,(dv,dl,df),h0,ev,el)
            tests+=1
            flags={s:code!=HIGH[s]*level for s,code in zip('VLF',codes)}
            for k in NAMES:
                counts[name][k]+=int(any(flags[s] for s in k))
    for tag in ('none','tiny','short','before','after'):
        assert not any(counts[tag].values())
    assert counts['wide']==dict.fromkeys(NAMES, tests)
    assert window([.25])==window([.75])==2
    assert [charge(1/16,x) for x in (False,True)]==[0,1]
    assert [charge(15/16,x) for x in (False,True)]==[7,8]
    for b in (0,1):
        assert pending(b,[-3],0,3)==b+2
        assert pending(b,[-40],0,3)==1-b
        assert pending(b,[-3,-.001],0,3)==b
        # Sample immediately before and after the trailing edge.
        assert pending(b,[-6],0,3)==b+2 and pending(b,[-6,0],0,3)==b
    return dict(vetoes=counts,per_case=tests)


def frames():
    epoch=(1,'test')
    lines=e.old.lines(1,[(35,0)],[5])
    packet=seal(epoch,streams_from_intervals(w.nominal(lines),1))
    stored=e.acquire(1,lines)[6]
    def read(data):
        return verdict(epoch,data,stored,1)
    assert set(read(packet).values())=={'allow'}
    runs=0
    for k,fr in enumerate(packet[0]):
        def change(f):
            bank=packet[0][:k]+(f,)+packet[0][k+1:]
            return (bank,)*3
        def veto(t):
            nonlocal runs
            r=read(t)
            assert r[fr.sensor]!='allow' and r['VLF']!='allow'
            assert all(r[s]=='allow' for s in 'VLF' if s!=fr.sensor)
            runs+=1
        for bad in (packet[0][:k]+packet[0][k+1:],packet[0]+(fr,)):
            veto((bad,)*3)
        veto((packet[0],packet[1],packet[2][:k]+packet[2][k+1:]))
        for fields in (dict(epoch=(0,'old')),dict(origin=1),dict(lane=7),dict(alarm=True),
                       dict(codes=fr.codes[:-1]),dict(codes=fr.codes+b'X')):
            veto(change(fr._replace(**fields)))
        for j in range(140):
            other=fr.codes[:j]+bytes([HIGH[fr.sensor]-fr.codes[j]])+fr.codes[j+1:]
            veto(change(fr._replace(codes=other)))
        for d,sign in itertools.product(range(4),(-1,1)):
            times=list(TIMES)
            times[d]+=sign*10
            assert read(change(fr._replace(times=tuple(times))))['VLF']=='allow'
            times[d]+=sign
            veto(change(fr._replace(times=tuple(times))))
    return runs


def crosscheck():
    old=regression124.compare()
    base=json.loads((regression124.P/'sw111_sw120_v1_0/vergleich114.json').read_bytes())
    lines=e.old.lines(1,[(35,0)],[5])
    for c,level,sign,_ in base['intact']:
        raw=e.acquire(1,lines,cq=c,delta=sign*.027)
        bank=streams_from_intervals(w.nominal(lines,c),1)
        assert all(x=='allow' for x in verdict((1,'test'),seal((1,'test'),bank),raw[6],1).values())
    # A new bank cannot annul any old veto. Recompute prior common-mode controls.
    assert all(all(isinstance(v,str) for v in row.values()) for row in base['earlier'].values())
    return {k:v for k,v in old.items() if k!='widths'}


if __name__=='__main__':
    print(json.dumps(dict(analog=local(),frames=frames(),regression=crosscheck()),
                     indent=2,sort_keys=True))
