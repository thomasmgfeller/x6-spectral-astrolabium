# SPDX-License-Identifier: Apache-2.0
"""N935. Shift the two C marks together, before preparation."""
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from reihe import F,read,eps,eta,H,lag,dec,interval,rotation,receiver,cases

def run():
    if not __debug__: raise SystemExit('Assertions required')
    ref,base=read('vergleich'),read('vorstufe')
    # Common bounds across every profile, every mode, under rotor loads.
    w,W=F('9.998'),F('10.000011')
    for p in base['profiles']:
        lo,hi=map(F,p['tube'][23])
        assert w<lo<=hi<W
    V=eta+eps*H
    P=eps+H*V
    d=eps+P/20+lag
    last,on,off=map(F,('.098012','.099340','.099385'))
    storage=F('.000132')
    # Compute sufficient interval analytically, round both ends INWARD
    # to 1e-9 rad, and keep the original independent mark errors.
    lower=last+2*d+W*(storage+2*lag)-on
    upper=w*(H-2*lag)-eps-d-2*lag-off
    unit=F('1e-9')
    first=-(-lower//unit)*unit
    final=(upper//unit)*unit
    assert lower<=first<lower+unit<0<upper-unit<final<=upper
    early,late=F('-.000012'),F('.000620')
    assert early<first<final<late
    # Includes the two out-of-window reference designs as well.
    torque=(W*H+2*eps+P/20-on-early)/10000
    total=F(ref['rotor']['drive_1_torque_max'])+2*torque
    assert on+early>2*eps+P/20 and 0<torque<20*eps and total<20*eps
    assert V/20<w and V**2+10000*torque**2<1
    def event(mark):
        return (mark+2*lag-eps-d)/W,(mark+2*lag+eps+d)/w+lag
    def wait(shift):
        gap=on+shift-last
        return (gap-2*d)/W-2*lag,(gap+2*d)/w+lag
    t0=(off-on-2*d)/W-lag
    t1=(off-on+2*d)/w+lag
    assert t0>0 and t0>=F(read('reihe')['timing']['pulse'][0])
    assert t1<=F(read('reihe')['timing']['pulse'][1])
    def test(shift):
        a,b=event(off+shift)
        c,e=wait(shift)
        assert c>=storage and b+lag<=H
        return dict(shift=dec(shift),mark_on=dec(on+shift),mark_off=dec(off+shift),
                    storage=interval(c,e),release_C=interval(a,b+lag),
                    minimum_wait_margin=dec(c-storage,True),minimum_time_left=dec(H-b-lag,True))
    # Direct time inequalities, no trajectory beyond H.
    assert wait(early)[1]<storage and event(off+early)[1]+lag<H
    assert W*H+eps<off+late+2*lag-d
    assert on+50*eps-off>2*d+lag*W
    info,*args=rotation(t0,t1)
    bounds=receiver(ref,t1,*args)
    result=cases(base,ref,bounds['branches'])
    return dict(delta_closed=[dec(first),dec(final)],shift_edges=[test(x) for x in (first,0,final)],
                pulse=interval(t0,t1),new_torque_each=dec(torque),total_torque=dec(total),
                added_stores_max=dec(V**2+10000*torque**2),
                checks=result['checks'],outcomes=result['outcomes'],
                mechanics=bounds,matrix=info,
                outside=dict(early_shift=dec(early),early_wait_max=dec(wait(early)[1]),
                             late_shift=dec(late),late_missing_angle_min=dec(off+late+2*lag-d-W*H-eps,True),
                             onset_only_reversed_order=dec(50*eps)))

if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
