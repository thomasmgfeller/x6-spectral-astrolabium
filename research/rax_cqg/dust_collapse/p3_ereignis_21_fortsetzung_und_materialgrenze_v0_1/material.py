"""Two independent rows of material probes on one control time slice."""
from fractions import Fraction as F
from brueche import I
from terminal import square

EMPTY = {15, 17, 20, 22}
OFFSETS = (F(0), F(1,32768))
BASELINE = F(8)
PROFILES = {"fein": (F(1,8192), F(1,65536), F(1,4096)),
            "grob": (F(1,512), F(1,1024), F(1,256))}


def positions(stored, clock, via):
    pts = [[I(x) for x in row] for row in stored]
    if via == 20:
        pts[17], pts[20] = pts[20], pts[17]
    fraction = (clock[22]-clock[via])/(clock[21]-clock[via])
    pts.append([u + fraction*(v-u) for u,v in zip(pts[via],pts[21])])
    return pts


def archived_geometry(coords, states):
    output = {}
    for side, clock in states.items():
        for via in (17,20):
            pts = positions(coords[side]["gleiches_Seitenbit"],clock,via)
            x,y,z = (coord.l for coord in pts[21])
            c = (clock[21]-F(1,2))/8
            # Exact bound on radial depth in the original moving-centre family.
            # sqrt((R+z)^2+d) − (R+z) is nonnegative and ≤ d/[2(R+z)].
            depth = -c-z-I(0,(x*x+y*y)/(2*(1024+z)))
            smallest = {}
            for offset in OFFSETS:
                margins = []
                for j,p in enumerate(pts):
                    if j == 21:
                        continue
                    dx,dy,dz = [u-v for u,v in zip(p,pts[21])]
                    dz = dz-offset
                    dt = (clock[j]-clock[21])/8
                    # Squared exterior margin divided by 2R, affine in 1/R.
                    intercept = dz+dt
                    slope = (square(dx)+square(dy)+square(dz)-square(dt))/2
                    for inv_r in (0,F(1,1024)):
                        value = intercept+slope*inv_r
                        margins.append(value.l if j in EMPTY else -value.h)
                assert min(margins)>0
                smallest[str(offset)] = str(min(margins))
            assert 0 < depth.l <= depth.h < F(1,64)
            output[f"{side}/via{via}"] = dict(Tiefe_21_im_Archiv=depth.data(),
                historischer_Mittelpunkt="(0,0,-R)",historischer_Radiusparameter_ab=1024,
                neue_Familie_bei_21_Radius_ab=1024,
                kleinste_normierte_Quadratmarge_der_22_anderen=smallest)
    return output


def heights(profile):
    step=PROFILES[profile][0]
    lo,hi=F(-1,64)/step,F(1,16)/step
    assert lo.denominator==hi.denominator==1
    return [i*step for i in range(int(lo),int(hi)+1)]


def error_bound(profile,speed=F(1,8)):
    _,position,timing=PROFILES[profile]
    return position+timing*speed


def generate(profile,radius,offset):
    e=error_bound(profile)
    stations={}
    for L in (0,BASELINE):
        stream=[]
        for h in heights(profile):
            d2=L*L+(radius-offset-h)**2
            # I/O denote inside/outside. Unknown bits are separately adversarial.
            flag='I' if d2<(radius-e)**2 else 'O' if d2>(radius+e)**2 else '?'
            stream.append(flag)
        stations[L]=''.join(stream)
    return stations


def bound_transition(grid,bits,e,envelope):
    expected='IO?' if envelope else 'IO'
    if len(bits)!=len(grid) or any(ch not in expected for ch in bits):
        return None
    outside=[h for h,b in zip(grid,bits) if b=='O']
    inside=[h for h,b in zip(grid,bits) if b=='I']
    if not outside or not inside:
        return None
    lo,hi=max(outside)-2*e,min(inside)+2*e
    return None if lo>hi else I(lo,hi)


def decode(reports,profile,envelope=False,baseline=BASELINE,speed=F(1,8)):
    if set(reports)!={0,baseline}:
        return None
    bounds=[bound_transition(heights(profile),reports[L],error_bound(profile,speed),envelope)
            for L in (0,baseline)]
    if any(v is None for v in bounds):
        return None
    h=bounds[1]-bounds[0]
    if h.l<=0 or h.h>=baseline:
        return None
    def invert(s):
        return (baseline**2+s*s)/(2*s)
    return I(invert(h.h),invert(h.l)),h,bounds[0]


def instrument():
    out={}
    for profile in PROFILES:
        for r in (1024,1536,2048):
            for b in OFFSETS:
                streams=generate(profile,F(r),b)
                # Envelope uses only forced bits. Any admissible completed record
                # tightens those same lower/upper bounds, even with differing errors.
                result=decode(streams,profile,envelope=True)
                assert result is not None
                bounds,sag,anchor=result
                assert bounds.l <= r <= bounds.h and anchor.l <= -b <= anchor.h
                assert (sag.l**2+BASELINE**2-2*r*sag.l>=0 and
                        sag.h**2+BASELINE**2-2*r*sag.h<=0)
                for replacement in ('I','O'):
                    record={L:s.replace('?',replacement) for L,s in streams.items()}
                    specific=decode(record,profile)
                    assert specific and bounds.l<=specific[0].l<=r<=specific[0].h<=bounds.h
                normal={L:s.replace('?','I') for L,s in streams.items()}
                damaged={**normal,0:'X'+normal[0][1:]}
                assert decode(damaged,profile) is None
                assert decode({0:normal[0]},profile) is None
                assert decode({0:streams[0][1:],BASELINE:streams[BASELINE]},profile) is None
                out[f'{profile}/{r}/{b}']=dict(R=bounds.data(),Pfeilhoehe=sag.data(),
                    Scheiteltiefe=anchor.data(),Radiusband=("PASS" if bounds.l>=F(95,100)*r
                    and bounds.h<=F(105,100)*r else "HOLD"),
                    erzwungene_Bits_mit_unbestimmten_Toleranzzellen={str(L):s for L,s in streams.items()})
    return out


def collapse_probe(radius,anchor,profile):
    """Raw detector in Eulerian areal positions on the control slice at the stamp."""
    e=error_bound(profile,F(1))
    out={}
    for lateral in (0,1):
        bits=[]
        for h in heights(profile):
            d2=lateral**2+square(anchor-h)
            bits.append('I' if d2.h<(radius.l-e)**2 else
                        'O' if d2.l>(radius.h+e)**2 else '?')
        out[lateral]=''.join(bits)
    return out


def collapse_controls(step3):
    out={}
    for mass in ('0.25','1','4'):
        for time in ('halb','stern'):
            r=I(*step3['klassische_Kontrollen'][f'nah/{mass}/{time}']['R_wahr'])
            assert r.l-F(1,256)>2*F(mass)
            for profile in PROFILES:
                wires=collapse_probe(r,r,profile)
                estimate=decode(wires,profile,True,F(1),F(1))
                if estimate is None:
                    band='OFFEN'
                else:
                    lo,hi=estimate[0].l,estimate[0].h
                    assert lo<=r.l<=r.h<=hi
                    band='PASS' if lo>=F(95,100)*r.h and hi<=F(105,100)*r.l else 'HOLD'
                out[f'{mass}/{time}/{profile}']=dict(R_ref=r.data(),Radiusband=band,
                    R=estimate[0].data() if estimate else None,
                    Meldungen={str(k):v for k,v in wires.items()})
    false=step3['falsche_Reflektormarke']
    r,mirror=I(*false['R_klein']),I(*false['R_gross'])
    raw=collapse_probe(r,mirror,'fein')
    assert all(set(row)=={'O'} for row in raw.values())
    assert decode(raw,'fein',True,F(1),F(1)) is None
    out['falscher_Spiegel']=dict(Status='KEIN_MATERIALUEBERGANG',Aussenmeldungen=sum(map(len,raw.values())))
    return out
