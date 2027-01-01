"""SW134: keep truth outside reader, compare integrations and old interlocks."""
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from serien134 import e, w, cell, h
from melder133 import verdict, seal, sense, streams_from_intervals, HIGH

HERE=Path(__file__).resolve().parent


def local():
    rows=json.loads((HERE/'kritik134.json').read_bytes())['nominal_apertures']
    for row in rows:
        d=float(row['width_D_ps'])
        c=float(row['center_ps'])
        for start in (0,1):
            signals,window=sense(start,[c-d/2,c+d/2])
            assert abs(max(abs(v-start) for v in window[:2])-float(row['V_peak_deviation']))<1e-9
            assert abs(abs(window[2]-start)-float(row['L_deviation']))<1e-9
            for name,code in zip('VLF',signals):
                assert (code!=HIGH[name]*start)==row[name+'_veto']
    return len(rows)*2


def coupled():
    epoch=(1,'bench')
    lines=e.old.lines(1,[],[5])
    raw=e.acquire(1,lines)
    p=raw[6]
    r=h.seal(1,h.observe(lines))
    a=w.nominal(lines)
    j=w.observe(a,1)
    normal=streams_from_intervals(a,1)
    def run(d,edit,obs,channels):
        rec=cell.collect(epoch,d,edit)
        pack=cell.seal(1,rec)
        result=h.outcome(cell.inspect,epoch,1,pack)
        if isinstance(result,str):
            return result
        # Compare against the externally bound stored P. Additional veto only.
        banks=w.g.capture(result,p)
        veto=verdict(epoch,seal(epoch,channels),banks[0],1)
        answer=h.outcome(cell.read,epoch,pack,1,1,raw[:6]+raw[7:],banks,h.zero(1),r,obs)
        return answer if isinstance(answer,str) else dict(old=answer,new=veto)
    out={}
    for i in (23,26):
        other=w.insert(a,0,1000*i+750,20)
        d=(w.sample(other[0],1),*p[1:])
        wrong=[(0,i,'invert',0)]
        def packets(width):
            bank=streams_from_intervals(a,1)
            codes,_=sense(p[0][i],[-width/2,width/2])
            for s,v in zip('VLF',codes):
                row=bytearray(bank[s][0])
                row[i]=v
                bank[s][0]=bytes(row)
            return bank
        seen=packets(20)
        row={mode:run(d,[(0,i,mode,0)],w.observe(other,1),seen) for mode in ('held','skip')}
        row['same_D_written']=run(d,[],w.observe(other,1),seen)
        row['zero_J_phase']=run(d,wrong,w.observe(other,1,0),seen)
        row['honest_sensors']=run(d,wrong,w.observe(other,1),seen)
        row['outside_C_and_bank']=run(d,wrong,w.observe(other,1),normal)
        # A single failed monitor has no power to alter the ordered original P.
        row['L_failed']=run(p,[],j,{**normal,'L':seen['L']})
        assert (row['held'],row['skip'])==('E not empty','E transition')
        assert row['same_D_written']=='J/P' and row['zero_J_phase']=='J disagreement'
        assert set(row['honest_sensors']['new'].values())=={'code'}
        assert set(row['outside_C_and_bank']['new'].values())=={'allow'}
        assert row['L_failed']['new']==dict(V='allow',L='code',F='allow',VLF='code')
        out[i]=row
    return out


if __name__=='__main__':
    print(json.dumps(dict(comparisons=local(),interlocks=coupled()),indent=2,sort_keys=True))
