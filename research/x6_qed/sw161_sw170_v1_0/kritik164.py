"""SW164. Independent local tests. Normalized voltage, ps, fF, mA/V."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
import json
import math

getcontext().prec=56
h=F(51,100)
d=F(1,32)
tail=F(1,2**500)
ck=F(8,100)


def show(x):
    return format(D(x.numerator)/D(x.denominator),'.12f')


def bounds():
    # ln(2) = 2 atanh(1/3), rational upper bound for its tail.
    n=20
    lo=sum(2*F(1,3)**(2*k+1)/(2*k+1) for k in range(n))
    hi=lo+2*F(1,3)**(2*n+1)/(2*n+1)*F(9,8)
    assert F(69,100)<lo<hi<F(7,10)
    cap_lo,cap_hi=40/hi,40/lo
    assert 0<cap_lo-F(306,10)<cap_hi-F(306,10)<100
    area=2*d*h
    port=area*hi+tail
    local=2*h+area*hi
    charge=port+local
    extra_count=ck*(2*h+tail)/cap_lo
    assert charge<F(1065,1000) and charge+extra_count<F(11,10)
    w=area/F(2,5)+tail
    assert w<F(8,100)
    assert area/8+tail+F(2,100)<F(1,4)
    assert area/32+tail+F(1,100)<F(1,16)
    assert 2*d<F(1,5)<2<40 and 100+64<190
    assert h>F(1,2) and h+tail<1
    second_area=2*h/F(25)
    second_charge=2*h+2*second_area*hi+3*tail
    assert second_area/F(2,5)+tail<F(103,1000)
    assert second_charge<F(1077,1000)
    assert F(25,32)*F(1,25)==F(1,32)
    assert second_charge+ck*(2*h+3*tail)/cap_lo<F(11,10)
    assert second_area/8+tail+F(2,100)<F(1,4)
    assert second_area/32+tail+F(1,100)<F(1,16)
    assert F(2,25)<F(1,5)
    # Alternative net current clamp with smaller total capacitance.
    slope=h/F(1,4)
    radius=F(1,500)
    peak_min=h-slope*radius
    peak_current=24*slope+40*tail
    w_alt=(h/4)/F(3,5)+tail
    assert peak_min>F(1,2) and peak_current<50 and w_alt<F(225,1000)
    assert F(1,2)+2*radius<2
    return {k:show(x) for k,x in dict(C_D_fF=cap_lo,
        support_ps=2*d,area_upper_ps=area,W_departure_upper=w,
        exact_width_aggregate_upper=second_charge,
        port_upper=port,local_upper=local,aggregate_upper=charge,
        including_duplicate_Ck_upper=charge+extra_count,
        ideal_net_peak_mA_per_V_upper=peak_current,
        ideal_net_peak_height_lower=peak_min,ideal_net_W_upper=w_alt).items()}


def sample(index,divisor,exact,n=16384):
    # Discrete balance of charge in subintervals, midpoint port current.
    # Use departure from the plateau, ignoring the analytically bounded tail.
    b=int(index==26)
    sign=1-2*b
    half=(.04 if exact else float(d))/divisor
    a=math.log(1.02)*((32/25)**2-1) if exact else 1.
    step=2*half/n
    k=math.log(2)
    cap=40/k
    def pulse(j):
        if j<=0 or j>=n:
            return 0.
        u=2*j/n-1
        return sign*float(h)*math.exp(-a*u*u/(1-u*u))
    duration=area=port_abs=local_abs=max_current=net_abs=0.
    high=0
    for j in range(n):
        left,right,mid=pulse(j),pulse(j+1),pulse(j+.5)
        net=right-left
        port=-mid*k*step
        local=net-port
        peak=abs(net)*cap/step
        duration+=step*(peak>=55)
        area+=step*abs(mid)
        max_current=max(peak,max_current)
        port_abs+=abs(port)
        local_abs+=abs(local)
        net_abs+=abs(net)
        high+=int((b+mid>.5)!=b)
    width=2*half*math.sqrt(math.log(1.02)/(a+math.log(1.02)))
    assert abs(high*step-width)<2*step
    assert abs(net_abs-1.02)<1.e-11 and duration<.20 and max_current>65
    assert port_abs+local_abs<(1.077 if exact else 1.065)
    assert area/.4<(.103 if exact else .08)
    if exact:
        assert abs(width-.0625/divisor)<1e-12
    assert int(b+pulse(n/2)>.5)==1-b
    return dict(profile="scaled" if exact else "standard",index=index,stored=b,D=1-b,divisor=divisor,
        subintervals=n,**{key:format(val,'.10g') for key,val in dict(
        width_plateau_ps=width,area_ps=area,port=port_abs,local=local_abs,
        aggregate=port_abs+local_abs,variation=net_abs,
        net_peak_mA_per_V=max_current,above_55_ps=duration).items()})


if __name__=='__main__':
    print(json.dumps(dict(bounds=bounds(),grid=[
        sample(i,j,exact) for exact in (False,True) for i in (23,26) for j in (1,16,65536)]),indent=2,sort_keys=True))
