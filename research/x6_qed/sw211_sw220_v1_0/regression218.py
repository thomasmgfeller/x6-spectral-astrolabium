"""H211 audit with cached SW184 input only. No project imports."""
import json
from decimal import Decimal as D, getcontext, ROUND_HALF_UP
from pathlib import Path

if not __debug__:
    raise RuntimeError("enable assertions")
getcontext().prec = 60
here = Path(__file__).resolve().parent
spec = dict(SW155=('0.75','0.09375',False), SW155_short=('0.75','0.0000015',False),
            smooth155=('0.75','0.1',True), small=('0.52','0.06',False),
            smooth=('0.52','0.06',True), narrow=('0.52','0.000001',True),
            central=('0.53','0.1',False), triple=('0.53','0.1',False))


def sample(name,bit):
    a,d,smooth=spec[name]
    a,d=D(a),D(d)
    # At nominal P, the central half pulse fits completely, both satellites miss.
    assert 0<d<D('.13')<D('.37')-D('.08')
    if smooth:
        # Solve z^3=1/(4a) from above.
        z=D(1)
        for _ in range(12):
            z=(2*z+1/(4*a*z*z))/3
        assert abs(4*a*z**3-1)<D('1e-50')
        dwell=2*d*(1-z).sqrt()
        pre=a*d*16/35
    else:
        dwell=2*d*(1-1/(4*a))
        pre=a*d/2
    radius=d
    if name=='triple':
        radius=D('.45')
        assert 2*D('.08')*(1-D('.25')/D('.33125'))<dwell
    # One actual open interval, no state of the switch changed by the source.
    edges=(-500,500)
    assert -560<=edges[0]<=-440 and 440<=edges[1]<=560
    assert edges[0]<-1000*radius<0<1000*radius<edges[1]
    mean=bit+(1-2*bit)*pre/D('.13')
    code=int((100*mean).to_integral_value(rounding=ROUND_HALF_UP))
    assert abs(100*mean-code)<D('.499999') and abs(dwell-D('.05'))>D('1e-6')
    return code,float(round(dwell,10)),dwell>=D('.05'),float(radius)


def source(name):
    a,d,smooth=spec[name]
    a,d=D(a),D(d)
    cap=40/D(2).ln()
    q=cap*a
    peak=q/d*(96/(25*D(5).sqrt()) if smooth else 1)/1000
    # Independent upper bound on the filtered positive and negative charges.
    c=a*d*(D(32)/35 if smooth else 1)/D('.2')
    assert a>D('.5') and a/D('.2')<5 and c<D('.005')
    return dict(Q_to_P_fC_per_V=str(round(q,9)),Q_roundtrip_abs_fC_per_V=str(round(2*q,9)),
                Q_net=0,peak_A_per_V=str(round(peak,6)),C_each_at_most=str(round(c,13)))


controls=[]
cases=[]
for r in json.loads((here.parent/'sw181_sw190_v1_0/serien184.json').read_bytes()):
    b=r['bounds']
    comp=max([4000]+[v for k,v in b.items() if k!='XY'])
    ok=b['XY']>comp
    assert ok==r['decision'] and r['ids']==36000 and 'C' in r['clear']
    controls.append(dict(epoch=[r['run'],r['all5']],XY=b['XY'],threshold=comp,SW16=ok))
    for row in r.get('cases',[]):
        assert r['run']==6901 and r['all5']
        i,name=row['index'],row['name']
        bit={23:0,26:1}[i]
        assert bit==row['stored'] and 1-bit==row['D']
        c=row['results']['C']
        p,n,l,h=c['codes']
        lo=max(0,l-5-n,h-5-p)
        hi=min(100,l+5+p,h+5+n)
        usable=lo<=hi and (lo>50 if bit else hi<50)
        assert usable==c['charge_clear']
        prior=row['legacy_clear'] and usable and not c['alarm']
        assert c['released_ids']==36000*prior
        code,dwell,veto,radius=sample(name,bit)
        new=not veto and abs(code-bit*100)<=23
        release=prior and new
        same=c['visible_equal'] and code==bit*100 and not veto
        cases.append(dict(index=i,profile=name,code=code,dwell_ps=dwell,dwell_veto=veto,
                          new_clear=new,prior_clear=prior,identical=same,
                          ids=36000*release,SW16=ok if release else None,
                          wrong_bit_released=release,endpoint_clear=True,support_radius_ps=radius))

assert len(cases)==16 and {(x['index'],x['profile']) for x in cases}=={
    (i,p) for i in (23,26) for p in spec}
assert [r['SW16'] for r in controls]==[True,True,False,True]
assert all(x['wrong_bit_released']==(x['profile'] in ('SW155_short','narrow')) for x in cases)
# Only now inspect the outputs under review.
base=json.loads((here.parent/'sw201_sw210_v1_0/serien204.json').read_bytes())
active=json.loads((here/'serie211.json').read_bytes())
for i,(ctrl,old,trial) in enumerate(zip(controls,base,active,strict=True)):
    assert ctrl['epoch']==old['epoch']==trial['epoch']
    assert ctrl['SW16']==old['SW16']==trial['SW16']
    assert old['code_sha256']==trial['code_sha256']
    assert old['samples']==trial['samples']==5*(80*36000+60)
    assert old['ids']==trial['ids']==36000 and trial['endpoint_clear']
    scored=cases if i==0 else []
    assert trial['cases']==scored
    assert old['cases']==[{k:v for k,v in c.items() if k not in
                          ('endpoint_clear','support_radius_ps')} for c in scored]
print(json.dumps(dict(controls=controls,cases=cases,
                 local={k:source(k) for k in ('narrow','SW155_short')}),
                 indent=2,sort_keys=True))
