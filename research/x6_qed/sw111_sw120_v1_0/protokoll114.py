"""Cross-check compressed traces against scalar cycles. Exercise every live slot."""
from pathlib import Path
import sys
import json
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parent))
import zelle113 as c
from zelle113 import e,g,h,w

def run():
    epoch=(1,'protocol')
    raw=e.acquire(1,e.old.lines(1,[(35,0)],[5]))
    p=raw[6]
    library,rows=c.collect(epoch,p)
    for _,k,ids,symbols in rows:
        for i,s in enumerate(symbols):
            assert int.from_bytes(ids[4*i:4*i+4],'little')==i
            assert library[s]==c.cycle(p[k][i],previous=p[k][i-1] if i else 0)
    # All labelled transitions and physical schedule corners at nominal phase.
    total=0
    for times in product(*c.BOUNDS):
        for prev,bit in product(range(2),repeat=2):
            record=c.cycle(bit,previous=prev,times=times)
            assert c.decode(record)==bit
            total+=1
    for i in range(5):
        for value in (c.BOUNDS[i][0]-1,c.BOUNDS[i][1]+1):
            clock=list(c.NOM)
            clock[i]=value
            assert h.outcome(c.decode,c.cycle(0,times=tuple(clock)))=='E alarm'
    # The same readback would pass a stamp-only test. Explicit alarm is decisive.
    late=c.cycle(1,times=(-170,125,275,441,585))
    assert late.alarm and c.decode(late._replace(alarm=False))==1
    # An absent, duplicated or replayed slot at any position must veto even
    # for repeated data. Include zero-valued guards at both ends.
    checks=0
    for _,k,ids,symbols in rows:
        for i in range(len(symbols)):
            def reason(new_ids,new_symbols):
                edited=(*rows[:k],(epoch,k,new_ids,new_symbols),*rows[k+1:])
                return h.outcome(c.inspect,epoch,1,c.seal(1,(library,edited)))
            assert reason(ids,symbols[:i]+symbols[i+1:])=='E count'
            assert reason(ids,symbols[:i+1]+symbols[i:])=='E count'
            stale=ids[:4*i]+((i-1)%len(symbols)).to_bytes(4,'little')+ids[4*i+4:]
            assert reason(stale,symbols)=='E index'
            checks+=3
    # A second check from the producer side changes a single valid symbol
    # and recomputes both copies. The retained P wire must still agree.
    lines=e.old.lines(1,[(35,0)],[5])
    args=(1,1,raw[:6]+raw[7:],g.capture(p,p),h.zero(1),
          h.seal(1,h.observe(lines)),w.observe(w.nominal(lines),1))
    assert c.read(epoch,c.seal(1,(library,rows)),*args)==['+']
    swapped=c.collect(epoch,p,[(0,26,'invert',0)])
    assert h.outcome(c.read,epoch,c.seal(1,swapped),*args)=='E/P'
    return dict(scalar_slots=5*140,missing_duplicate_stale=checks,corners=total,
                local_deadline_violations=10,late_without_alarm_decodable=True,
                coherent_E_alteration='E/P',positive='+')

if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
