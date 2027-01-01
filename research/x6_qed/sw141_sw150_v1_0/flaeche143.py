"""SW143. Piecewise linear integration, gate tests and previous one-pole model."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import json
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'sw131_sw140_v1_0'))
from melder133 import charge, sense, switches, integral, TAU


def tri(x,h):
    return F(3,4)*max(0,1-abs(x)/h)


def gate(h,left,right):
    pts=sorted(set([left,right]+[x for x in (-h,0,h) if left<x<right]))
    return sum((y-x)*(tri(x,h)+tri(y,h))/2 for x,y in zip(pts,pts[1:]))


def triangle(h):
    # Plateau coordinates, h in ps. Tail bound for START 26 in SW142.
    full=gate(h,-20,20)
    assert full==3*h/4 and tri(h/3,h)==F(1,2)
    assert gate(h,-20,0)==full/2 and gate(h,h,20)==0
    tests=0
    for p,dv,dl,dm,err in product((0,1),(-4,0,4),(-4,0,4),(-4,0,4),(-1,0,1)):
        values=[gate(h,k+dv-8,k+dv)/8 for k in range(-8,17)]
        # In plateau coordinates the largest departure from either rail.
        assert max(values)+err*F(2,100)<F(1,4)
        mean=gate(h,dl-16,dl+16)/32
        signed=p+(1-2*p)*mean
        residual=gate(h,dm-16,dm+16)/32
        assert charge(signed+err*F(1,100))==8*p
        assert charge(residual+err*F(1,100))==0
        assert abs(signed-p)==mean==residual
        assert 2*h/3<2
        tests+=1
    return dict(h=str(h),full_ps=str(full),by_P_ps=str(full/2),
                L32_mean=str(full/32),V8_max=str(full/8),tests=tests)


def rc(w):
    edges=[-w/2,w/2]
    drive=switches(edges)
    area=drive[1]-drive[0]  # infinite isolated response
    ans=[]
    for p in (0,1):
        for delta in (-4,0,4):
            codes,_=sense(p,edges,(delta,)*3)
            mean=integral(delta-16,delta+16,p,drive,TAU)/32
            residual=abs(mean-p)  # unipolar by v in [0,1]
            assert abs(8*residual%1-.5)>1e-6
            assert charge(residual)==abs(codes[1]-8*p)
            assert residual*32<=area+1e-10
            ans.append(dict(p=p,delta=delta,window_ps=round(residual*32,9),
                            code_M=charge(residual),VLF=codes))
    return dict(D_width_ps=w,full_ps=round(area,9),
                by_P_ps=round(integral(-32,0,0,drive,TAU),9),readings=ans)


def multiple():
    # Two disjoint triangular errors of opposite polarity, one on each rail.
    h=F(3,16)
    first=gate(h,-16,16)
    second=-gate(h,-16,16)
    assert first+second==0 and abs(first)+abs(second)>0
    # Two same-sign pulses in one gate, only the second at P.
    pair=sum(gate(h,-16-c,16-c) for c in (-4,0))
    assert pair==2*first
    return dict(signed_opposite=str(first+second),absolute_opposite=str(2*first),
                same_gate_ps=str(pair),same_gate_code=charge(pair/32))


if __name__=='__main__':
    rows=[triangle(F(3,2)*w) for w in (F(1,8),F(1,10**6),F(1,10**12),F(1,10**30))]
    print(json.dumps(dict(triangle=rows,multiple=multiple(),
                          single_pole=[rc(w) for w in (20,2,1,.5,.000001)]),
                     sort_keys=True,indent=2))
