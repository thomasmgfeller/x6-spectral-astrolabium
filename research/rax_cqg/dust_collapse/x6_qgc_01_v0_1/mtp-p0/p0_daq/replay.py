# SPDX-License-Identifier: Apache-2.0
"""X6-QGC · P0. Offline-Testprofil ab unverschobenen Klicks, keine Geräteanbindung."""
from bisect import bisect_left, bisect_right
from hashlib import sha256
from pathlib import Path
from struct import Struct
import json

HERE = Path(__file__).resolve().parent
TAG = Struct('<QQBBHI')
W, D, SEG, GAP = 1000, 50000, 10**12, 500000  # ps, Testannahmen
OFFSETS = (0, 137, -241, 503)  # nur synthetischer Grenztest
CONDITIONS = [(prep, angle, 'Z') for prep in ('plus','mix') for angle in (0,45,90,135,180)]
CONDITIONS += [('plus',90,'Y'),('mix',90,'Y'),('plus',270,'Y')]
RUN = '06000000000000000000000000000001'

def require(ok, why):
    if not ok:
        raise ValueError(why)

def raw_json(x):
    return (json.dumps(x, ensure_ascii=False, allow_nan=False, indent=2, sort_keys=True)+'\n').encode()

def digest(data):
    return sha256(data).hexdigest()

def calibration():
    return raw_json(dict(evidence='synthetic', offset_ps=list(OFFSETS),
                         raw_time='ps', apply='offline_once', reference=0))

def plan():
    segments = [dict(id=i, preparation=p, phi_deg=a, basis=b, start_ps=str(i*(SEG+GAP)),
                     stop_ps=str(i*(SEG+GAP)+SEG)) for i,(p,a,b) in enumerate(CONDITIONS)]
    return raw_json(dict(run_id=RUN, evidence='synthetic', schema='X6-QGC-MTP-P0.click24.test1',
        layout='<QQBBHI', test_format_step_ps=1, hardware_step_ps=None, channel=['A0','A1','B+','B-'], sdk=[1,2,3,4], accepted_partner=3,
        calibration_sha256=digest(calibration()), half_window_ps=W, diagnostic_history_ps=D,
        transition=255, segments=segments))

def decode(data):
    """Check declared setting against *raw* segment boundaries before applying offsets."""
    require(data and len(data)%TAG.size==0,'length')
    groups=[[[] for _ in range(4)] for _ in CONDITIONS]
    transitions=0
    last=-1
    for ordinal,(eid,t,ch,s,flags,res) in enumerate(TAG.iter_unpack(data)):
        require(eid==ordinal,'sequence')
        require(t>=last,'timestamp order')
        require(ch<4,'channel')
        require(flags==res==0,'quality')
        i,dt=divmod(t,SEG+GAP)
        require(i<len(groups) and (dt<SEG or i<len(groups)-1),'coverage')
        require(s==(i if dt<SEG else 255),'setting')
        last=t
        if s==255:
            transitions+=1
            continue
        groups[s][ch].append((t-OFFSETS[ch],eid))
    return groups,transitions

def analyze(group, lo, hi):
    """Corrected times, closed coincidence windows, half-open segment.
    The veto uses only the heralds. No port choice enters eligibility.
    """
    h=sorted((t,eid,ch) for ch in (2,3) for t,eid in group[ch])
    times=[[x[0] for x in group[c]] for c in (0,1)]
    require(all(x==sorted(x) for x in times),'order')
    used=set()
    tally={side:dict(total=0, edge=0, overlap=0, accepted=0, history=0,
                     empty=0, only0=0, only1=0, double=0) for side in ('B+','B-')}
    for k,(t,eid,c) in enumerate(h):
        n=tally['B+' if c==2 else 'B-']
        n['total']+=1
        if t<lo+max(D+W,2*W) or t>=hi-2*W:
            n['edge']+=1
            continue
        if (k and t-h[k-1][0]<=2*W) or (k+1<len(h) and h[k+1][0]-t<=2*W):
            n['overlap']+=1
            continue
        n['accepted']+=1
        mask=0
        risk=False
        for i,x in enumerate(times):
            a,b=bisect_left(x,t-W),bisect_right(x,t+W)
            risk |= a>0 and x[a-1]>=t-W-D
            require(b-a<=1,'repeated port')
            if b>a:
                signal=group[i][a][1]
                require(signal not in used,'double use')
                used.add(signal)
                mask|=1<<i
        n['history']+=int(risk)
        n[('empty','only0','only1','double')[mask]]+=1
    for n in tally.values():
        require(n['total']==n['edge']+n['overlap']+n['accepted'],'herald balance')
        require(n['accepted']==sum(n[k] for k in ('empty','only0','only1','double')),'click balance')
    return dict(heralds=tally, unmatched_signals=sum(map(len,times))-len(used))

def replay(blobs):
    expected={'clicks.bin','config.json','calibration.original','counter.json'}
    require(set(blobs)==expected|{'manifest.json'},'file set')
    m=json.loads(blobs['manifest.json'])
    require(m.get('schema')=='x6.photonics.run.v1' and m.get('physical_qualification')=='NOT_RUN'
            and m.get('final')==dict(run_id=RUN, origin='synthetic', state='COMPLETE',
                                    config_sha256=digest(plan()),overflows=False)
            and m['final']['overflows'] is False,'run')
    require(m.get('files')=={p:dict(bytes=len(blobs[p]),sha256=digest(blobs[p])) for p in expected},'hash')
    require(blobs['config.json']==plan(),'profile')
    require(blobs['calibration.original']==calibration(),'calibration')
    groups,tr=decode(blobs['clicks.bin'])
    counts=dict(channel_counts=[[str(len(x)) for x in g] for g in groups],transitions=str(tr))
    require(blobs['counter.json']==raw_json(counts),'counter comparison')
    rows=[]
    margin=max(map(abs,OFFSETS))
    for i,g in enumerate(groups):
        start=i*(SEG+GAP)
        result=analyze(g,start+margin,start+SEG-margin)
        rows.append(dict(setting=i,**result))
    totals={}
    for side in ('B+','B-'):
        ns=[row['heralds'][side] for row in rows]
        totals[side]={k:sum(x[k] for x in ns) for k in ns[0]}
    return dict(evidence='SYNTHETIC_ONLY', test_format_step_ps=1, hardware_step_ps=None, hardware='NOT_RUN', science='NOT_ASSESSED',
                events=len(blobs['clicks.bin'])//TAG.size, transitions=tr,
                totals=totals, unmatched_signals=sum(r['unmatched_signals'] for r in rows),
                by_setting=rows)

def read(folder):
    entries=list(folder.iterdir())
    require(all(f.is_file() and not f.is_symlink() for f in entries),'file type')
    return {f.name:f.read_bytes() for f in entries}

if __name__=='__main__':
    print(raw_json(replay(read(HERE/'beispiel'))).decode(),end='')
