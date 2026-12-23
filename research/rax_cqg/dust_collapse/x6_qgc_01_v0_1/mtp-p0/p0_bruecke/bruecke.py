# SPDX-License-Identifier: Apache-2.0
"""MTP-P0. Deterministic in-memory regression of the existing 24-byte reader."""
from fractions import Fraction
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from math import isqrt
from pathlib import Path
import json

SOURCE = Path(__file__).resolve().parents[1]/'p0_daq'/'replay.py'
SHA = 'a3e1a5eeef0f90df9e1855bc7441c30a5f7a6324a45eac80b46790d3852388bb'
N = 1000
STEP = 100
PROFILE = [(prep,angle,'Z') for prep in ('plus','mix') for angle in (0,45,90,135,180)]
PROFILE += [('plus',90,'Y'),('mix',90,'Y'),('plus',270,'Y'),('plus',90,'X'),('plus',270,'X')]
# Independent integer oracle for the 15 explicitly indexed B- conditions.
EXPECTED = (1000,854,500,146,0, 500,500,500,500,500, 0,500,1000,500,500)

def check(ok, label):
    if not ok:
        raise ValueError(label)

def fresh():
    check(sha256(SOURCE.read_bytes()).hexdigest()==SHA,'decoder revision')
    spec=spec_from_file_location('p0_private',SOURCE)
    m=module_from_spec(spec)
    spec.loader.exec_module(m)
    check(m.CONDITIONS==PROFILE[:13] and m.W==1000 and m.SEG==10**12 and
          m.GAP==500000 and m.OFFSETS==(0,137,-241,503),'source profile')
    return m

def attach(loss):
    # Only the profile is extended. The reader, timestamp logic and analysis stay unchanged.
    m=fresh()
    m.CONDITIONS=list(PROFILE)
    m.RUN='0600000000000000000000000000001'+str(int(loss))
    plan=json.loads(m.plan())
    plan.update(schema='X6-QGC-MTP-P0.click24.bridge15', grid_ps_synthetic=STEP,
                logical_axes=True, test_efficiency_fifths=[1,4] if loss else [5,5])
    config=m.raw_json(plan)
    m.plan=lambda: config
    return m

def ideal0(prep,angle,basis):
    # Round the analytic population once, using exact integers throughout.
    if prep=='mix' or basis=='X':
        return N//2
    if basis=='Y':
        return {90:0,270:N}[angle]
    check(basis=='Z','basis')
    if angle in (45,135):
        v=2*(N//4)**2
        floor=isqrt(v)
        nearest=floor+int(4*v>=(2*floor+1)**2)
        return N//2+(nearest if angle==45 else -nearest)
    return {0:N,90:N//2,180:0}[angle]

def emit(buf,t,c,s):
    check(t%STEP==0,'off grid')
    eid=len(buf)//24
    buf.extend(eid.to_bytes(8,'little')+t.to_bytes(8,'little')+bytes([c,s])+bytes(6))

def experiment(m,loss,swap=False):
    """A controlled test vector, not a model of the source arrival process."""
    buf=bytearray()
    counts=[]
    for i,condition in enumerate(PROFILE):
        base=i*1_000_000_500_000
        pop=ideal0(*condition)
        per_side={3:[0,0],2:[0,0]}
        channels=[0,0,0,0]
        for j in range(N):
            # Deterministic allocation with exact port totals. Interleave partner signs.
            for h,n0 in ((3,pop),(2,N-pop)):
                t=base+250_000_000+(2*j+int(h==2))*500_000_000
                port=int((j+1)*n0//N==j*n0//N)
                k=per_side[h][port]
                per_side[h][port]+=1
                num=(1,4)[port] if loss else 5
                keep=((k+1)*num+2)//5>(k*num+2)//5
                if swap:
                    port=1-port
                if h==2:
                    emit(buf,t-200,h,i)
                if keep:
                    emit(buf,t+100*port,port,i)
                    channels[port]+=1
                if h==3:
                    emit(buf,t+500,h,i)
                channels[h]+=1
        counts.append(list(map(str,channels)))
    cfg=m.plan()
    blobs={'clicks.bin':bytes(buf),'counter.json':m.raw_json(dict(channel_counts=counts,transitions='0')),
           'config.json':cfg,'calibration.original':m.calibration()}
    final=dict(run_id=m.RUN,origin='synthetic',state='COMPLETE',config_sha256=m.digest(cfg),overflows=False)
    files={p:dict(bytes=len(x),sha256=m.digest(x)) for p,x in blobs.items()}
    blobs['manifest.json']=m.raw_json(dict(schema='x6.photonics.run.v1',final=final,
                                           files=files,physical_qualification='NOT_RUN'))
    return blobs

def compare(report,loss):
    check(report['evidence']=='SYNTHETIC_ONLY' and report['hardware']=='NOT_RUN','evidence')
    check(report['transitions']==report['unmatched_signals']==0,'unassigned')
    for row,i,n in zip(report['by_setting'],range(15),EXPECTED,strict=True):
        check(row['setting']==i and row['unmatched_signals']==0,'setting')
        for side,k in [('B-',n),('B+',N-n)]:
            c0,c1=k,N-k
            if loss:
                c0,c1=round(Fraction(k,5)),round(Fraction((N-k)*4,5))
            expected=dict(total=N,accepted=N,overlap=0,edge=0,history=0,
                          empty=N-c0-c1,only0=c0,only1=c1,double=0)
            check(row['heralds'][side]==expected,'port mapping')
    check(report['events']==(45000 if loss else 60000),'stream size')
    if loss:
        # The conditional share must be 1/5 for an equal population. Keep all heralds.
        d=report['by_setting'][2]['heralds']['B-']
        check(5*d['only0']==d['only0']+d['only1'] and 2*d['empty']==N,'selection')

def reject(task,reason):
    try:
        task()
    except ValueError as e:
        check(str(e)==reason,'unexpected reason: '+str(e))
        return
    raise AssertionError('missing rejection: '+reason)

def main():
    original=fresh()
    for loss in (False,True):
        m=attach(loss)
        vector=experiment(m,loss)
        check(all(t%STEP==0 for _,t,*_ in m.TAG.iter_unpack(vector['clicks.bin'])),'reader grid')
        report=m.replay(vector)
        compare(report,loss)
        reject(lambda: original.decode(vector['clicks.bin']),'coverage')
        reject(lambda: original.replay(vector),'run')
        reject(lambda: compare(m.replay(experiment(m,loss,swap=True)),loss),'port mapping')
        print('PASS |', 'Verlust' if loss else 'Ideal', '| 15 Stellungen × 2 Partnerports, je 1 000.',
              'SHA-256 der flüchtigen Testfolge', m.digest(vector['clicks.bin']))
    check(len(original.CONDITIONS)==13 and sha256(SOURCE.read_bytes()).hexdigest()==SHA,'isolation')
    print('PASS | Raster 100 ps. 60 Vierfelderbilanzen und 6 Negativtests. SYNTHETIC_ONLY. Hardware NOT_RUN.')

if __name__=='__main__':
    main()
