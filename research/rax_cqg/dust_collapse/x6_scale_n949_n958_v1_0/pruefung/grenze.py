# SPDX-License-Identifier: Apache-2.0
"""N929, N932. Witness before readout and interfaces to both proofs of #696."""
from fractions import Fraction as Q
from itertools import combinations
import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from abgleich import load,check

eps,eta,H,lag=map(Q,('1e-6','1e-5','.01','5e-8'))
w0,w1=Q('9.94'),Q('10.001')
T0,T1=Q('.0098000194'),Q('.0098606841')
ask=Q('.000132')
limit=Q('3.40925e-6')
def show(x,up=True):
    assert x>=0
    a=x*10**18
    n=-(-a//1) if up else a//1
    return f'{n//10**18}.{n%10**18:018d}'

def torque():
    # First exit. All follower accelerations initially bounded by eps.
    v=eta+eps*H
    p=eps+v*H
    r,k=Q('.05'),Q('.0001')
    def cap(mark):
        return k*(2*eps+H*w1-Q(mark)+r*p)
    old,mid,late=map(cap,('.075','.0978','.099340'))
    assert 0<late<mid<old and r*old<eps and w0-r*v>0
    first=4*old+5*mid+2*late
    second=2*old
    assert first<20*eps and second<10*eps
    assert Q(load('kontakt')['time']['rotor1_load_max'])+2*late<20*eps
    assert Q(load('vergleich')['rotor']['drive_1_torque_max'])+2*late<20*eps
    energy=(v**2+late**2/k)
    assert energy<1
    clearance=Q('.099340')-2*eps-r*p-w1*T1
    assert clearance>0
    # Same rotor. For T use both the individual OFF lag and the handover lag.
    delay=(Q('.099340')-Q('.098012')-2*(eps+r*p+lag))/w1-2*lag
    assert delay>ask and T1+ask<H
    return dict(first_torque=show(first),second_torque=show(second),
                new_two_energy=show(energy),clearance_through_T_min=show(clearance,False),
                time_until_first_contact_min=show(delay,False))

def interfaces():
    graph=check()
    norm=load('norm')
    a=load('kontakt')
    z=load('vergleich')
    b=z['receiver']
    c=b['cases']
    assert graph['counts']=={'0':232,'1':48,'2':16}
    assert graph['checks']==sum(c['tests'].values())==4440
    assert len(c['tests'])==15 and set(c['tests'].values())=={296}
    assert load('graph')['transported']==332640
    for proof in ('messung','vorstufe'):
        d=load(proof)
        assert d['graph']['matrices']==55 and Q(d['graph']['peak_plus_contact'])<22349
        assert min(map(Q,d['margins']))>eps
        for index,row in enumerate(d['profiles']):
            assert min(map(Q,row['gap_lower']))>0
            for mode,s in zip(('0','-50','50','100','C'),(0,-1,1,1,1 if index else -1)):
                assert a['per_profile'][index][mode]==[s,0,-s]
                for j,station in enumerate('WYL'):
                    lo,hi=map(Q,row['modes'][mode]['read'][j])
                    g2=Q(norm[station]['g2'])
                    if s:
                        sign=(-s,s,-s)[j]
                        directed=min(sign*lo,sign*hi)
                        assert directed>eps and (directed-eps)**2>(201*eps)**2*g2
                    else:
                        assert (max(abs(lo),abs(hi))+eps)**2<(199*eps)**2*g2
    assert Q(load('messung')['shift_upper'])<Q('3e-7')
    assert Q(load('vorstufe')['timing']['shift_max'])<Q('3e-7')
    assert 2*(eps+H*eta)+8*Q('1e-9')+4*Q('3e-7')+Q('.025')*lag==limit
    old=load('regeneration')['relay']
    alt=z['sender']
    assert Q(old['neutral_speed_max'])<Q('.0004') and old['active_speed']==['0.0198','0.0202']
    assert Q(alt['neutral_max'])<Q('.0004') and Q(alt['speed_error_at_exit'])<Q('.0001')
    assert Q(alt['centre_max'])+Q(alt['ramp_max'])<Q('.0022')
    for t in (a['time']['handover'],z['rotor']['release']):
        assert T0<=Q(t[0])<Q(t[1])<=T1
    for signed in (a['active'],c['signed_positive'],c['signed_negative']):
        assert all(Q('.009889999')<=abs(Q(x))<=Q('.010110001') for x in signed)
    for x in [a['null_max'],a['cut_link_u_max'],*c['quiet'],*c['open_branch']]:
        assert abs(Q(x))<=Q('.000210001')
    q=Q('2.866113e-6')
    assert max(abs(Q(x)) for x in [a['q_max'],a['cut_link_q_max'],*b['q2']])<=q
    assert eps+max(Q(a['heat_per_link']),Q(b['heat_add_max_each']))<1
    assert max(Q(a['peak_force']),Q(b['force_max_each']))<Q('.013')
    individual=(4+Q('.025')/2+eta)/2
    assert individual<Q('2.007')
    rail=eps+H*individual
    assert rail<Q('.041')
    # Before T include the asynchronous contact durations and possible two lags.
    pre=2*(eps+H*eta)+2*individual*(Q(a['time']['duration'][1])+Q(a['time']['skew'])+lag)
    assert pre<10*eps
    drift=q+Q('.010110001')*(H-T0)
    assert drift<10*eps
    return dict(cases=graph,individual_B_before_readout_max=show(individual),
                single_travel_from_origin_max=show(rail),q_before_T_max=show(pre),
                q_free_until_H_max=show(drift))

def witness():
    w=load('wiederholung')['loss_of_both_bounds_at_H']
    matrix=w['matrix']
    ids=tuple(w['zero_based'])
    assert matrix=='003120210' and ids==(3,4,5) and w['mode']=='free' and w['drive']=='direct'
    assert list(map(Q,w['initial_B']))==[eps,-eps,eta,-eta]
    col=list(combinations(range(9),3)).index(ids)
    assert load('graph')['cases'][matrix][col]=='1'
    assert load('kontakt')['cases'][matrix][col]=='+'
    assert load('messung')['profiles'][1]['ns']==[1,2,3,0,0]
    assert Q('.0198')>2*eta
    q=2*eps+2*eta*T0
    vmax_time=(limit-q)/Q('.0093')
    end=q+Q('.0093')*ask
    assert 0<vmax_time<Q('.00013046')<ask and end>limit
    return dict(matrix=matrix,zero_based=ids,triplet_index_zero_based=col,
                q_at_T_min=show(q,False),joint_duration_max=show(vmax_time),
                q_if_continuous_min=show(end,False),excess_min=show(end-limit,False))
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required')
    print(json.dumps(dict(load=torque(),previous=interfaces(),witness=witness()),sort_keys=True,indent=2))
