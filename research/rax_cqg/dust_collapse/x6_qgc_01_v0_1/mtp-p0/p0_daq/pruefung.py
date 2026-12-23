# SPDX-License-Identifier: Apache-2.0
"""X6-QGC · Offline-Grenzfälle. Keine physische Freigabe."""
from pathlib import Path
import argparse, json, struct, sys, zlib
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import replay as r
from replay import require, digest, raw_json

def seal(data):
    m=dict(schema='x6.photonics.run.v1', physical_qualification='NOT_RUN', qed='NOT_APPLICABLE',
           files={p:dict(bytes=len(x),sha256=digest(x)) for p,x in data.items() if p!='manifest.json'},
           final=dict(state='COMPLETE',origin='synthetic',run_id=r.RUN,overflows=False,
                      config_sha256=digest(r.plan())))
    return dict(data,**{'manifest.json':raw_json(m)})

def encode(row):
    """Explicit byte offsets independent of the replay struct."""
    return b''.join(v.to_bytes(w,'little') for v,w in zip(row,(8,8,1,1,2,4),strict=True))

def fixture():
    events=[]
    # Relative corrected ps. All 13 settings deliberately share the same diagnostic pattern.
    channels=[(1000,3), (100000,3),(98999,0),
              (300000,3),(299000,0), (500000,3),(501000,1),
              (700000,3),(699000,0),(701000,1),
              (900000,3),(902000,2),(900000,1),
              (1100000,2),(1101000,1), (r.SEG-1500,3)]
    for i in range(13):
        base=i*(10**12+500000)
        events.extend((base+t+(0,137,-241,503)[c],c,i) for t,c in channels)
        if i<12:
            events.append((base+10**12+3000,0,255))
    stream=b''.join(encode((n,*event,0,0)) for n,event in enumerate(sorted(events)))
    counts=dict(channel_counts=[['3','4','2','7'] for _ in range(13)],transitions='12')
    return seal({'clicks.bin':stream,'counter.json':raw_json(counts),
                 'config.json':r.plan(),'calibration.original':r.calibration()})

def snapshot(events):
    """Small SGNCv007 frame, two single clicks, no repeats, common corrected epoch."""
    rows=[0]*60
    counts=[0]*24
    for t,c in events:
        j=t//2000
        require(rows[j]==0,'diagnostic fixture needs separate bins')
        rows[j]|=1<<c
        counts[18+c]+=1
    for mask in rows:
        counts[mask]+=1
    counts[16]=len(rows)
    payload=struct.pack('<8sBBBBIQQQQ24Q',b'SGNCv007',7,0,0,0,1,0,120000,2000,100,*counts)
    return payload+struct.pack('<I',zlib.crc32(payload))

def classify(a,b,shift=0,control=None,stop=120000):
    group=[[(a+shift,0)],[],[] if control is None else [(control+shift,2)],[(b+shift,1)]]
    return r.analyze(group,shift,shift+stop)['heralds']['B-']

def witness():
    near,far=[(61999,0),(62000,3)],[(60000,0),(63999,3)]
    f=snapshot(near)
    require(len(f)==244 and f==snapshot(far),'identical snapshots')
    require(classify(61999,62000)['only0']==1 and classify(60000,63999)['empty']==1,'witness')
    return f

def raster(frame,repo=None):
    """Exhaust two adjacent 2-ns bins at the 100-ps design step.
    With --repo, check every case against two independent original programs.
    """
    step,width=100,2000
    if repo:
        root=repo/'experiments/photonic-two-qubit'
        design=json.loads((root/'optics/optikplan-v0.2/design_inputs.json').read_bytes())
        require((design['tdc_step_ps'],design['full_window_ps'])==(step,width),'design grid')
        sys.path.insert(0,str(root/'reference/sagnac_v0_7/sim'))
        sys.path.insert(0,str(root/'hardware/detection-qualification-v0.1'))
        from reference import reference
        from analysis import coincidence_components
        from drivers import decode_frame,validate
    hits=misses=0
    for a in range(60000,62000,step):
        for h in range(62000,64000,step):
            expected=int(h-a<=1000)
            candidate=snapshot([(a,0),(h,3)])
            require(candidate==frame,'grid collision')
            row=classify(a,h)
            require(row['only0']==expected and row['empty']==1-expected,'grid decision')
            if repo:
                ev=[(0,a,1,0),(3,h,1,0),(4,120000,1,0)]
                counts,flags=reference(0,120000,width,ev,cal=1)
                record=decode_frame(candidate,origin='synthetic',expected_sequence=100)
                require(flags==0 and validate(record)==(0,1,width,counts),'original snapshot')
                events=[dict(channel=0,t_ps=a),dict(channel=3,t_ps=h)]
                diag=coincidence_components(events,[0]*4,full_window_ps=width)
                require(diag['unique_pairs']==expected and diag['ambiguous_components']==0 and
                        diag['unmatched_singles']==2*(1-expected),'original pair rule')
            hits+=expected
            misses+=1-expected
    require((hits,misses)==(55,345),'grid totals')
    source='Originalprogramme' if repo else 'Offline'
    print('PASS |',source,'| Raster 100 ps. 400 gleiche Frames, 55 Treffer und 345 Leerfälle.')

def legacy(repo,frame):
    sources=json.loads((HERE/'Quellen.json').read_bytes())['sha256']
    for key,val in sources.items():
        require(digest((repo/key).read_bytes())==val,key)
    print('PASS |',len(sources),'fixierte Projektquellen.')
    lab=repo/'experiments'/'photonic-two-qubit'/'laborbetrieb-v0.1'
    sys.path.insert(0,str(lab))
    from verify_run import verify
    from drivers import decode_frame, validate
    require(verify(HERE/'beispiel')==dict(files_verified=4,run_state='COMPLETE',run_id=r.RUN),'lab archive')
    rec=decode_frame(frame,origin='synthetic',expected_sequence=100)
    require(validate(rec)[:3]==(0,1,2000),'lab frame')
    from frame_codec import FrameError
    try:
        decode_frame(frame[:-1]+bytes([frame[-1]^1]),origin='synthetic',expected_sequence=100)
    except FrameError:
        pass
    else:
        raise AssertionError('CRC')
    q=repo/'research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/pruefung/technik'
    sys.path.insert(0,str(q))
    from formatcheck import check_tags, LEGACY, RAW
    stream=(HERE/'beispiel/clicks.bin').read_bytes()
    # First four settings use only the numeric subrange 0..3 or 255.
    require(check_tags(stream[:4*17*24],profile=LEGACY,transport=RAW)==(64,4),'binary overlap')
    try:
        check_tags(stream,profile=LEGACY,transport=RAW)
    except ValueError as e:
        require(str(e)=='Einstellung','legacy profile rejection')
    else:
        raise AssertionError('wrong profile')
    raster(frame,repo)
    print('PASS | Originales verify_run, SGNCv007-Decoder, CRC und Profilgrenze.')

def tests():
    blobs=r.read(HERE/'beispiel')
    require(blobs==fixture(),'fixture regenerated')
    report=r.replay(blobs)
    require(raw_json(report)==(HERE/'Ergebnis.json').read_bytes(),'report')
    require((report['events'],report['transitions'],report['unmatched_signals'])==(220,12,26),'totals')
    neg=dict(total=7,edge=2,overlap=1,accepted=4,empty=1,only0=1,only1=1,double=1,history=1)
    pos=dict(total=2,edge=0,overlap=1,accepted=1,empty=0,only0=0,only1=1,double=0,history=0)
    for i,row in enumerate(report['by_setting']):
        require(row==dict(setting=i,heralds={'B-':neg,'B+':pos},unmatched_signals=2),'row')
    frame=witness()
    require(frame==(HERE/'SGNCv007.bin').read_bytes(),'frame')
    print('PASS | Formatraster 1 ps | 13 Stellungen, 220 Datensätze, 12 Übergänge, 26 unzugeordnete Signalklicks.')
    for side in ('B-','B+'):
        print(side,json.dumps(report['totals'][side],sort_keys=True))
    raster(frame)
    print('PASS | Formattest 1 ps. Gleiches SGNCv007 bei unterschiedlichen relativen Zeiten. SHA-256',digest(frame))
    # Edge testing in integer ps even beyond exact floating-point integers.
    for shift in (0,2**53+5,2**64-120001):
        for dt in (-1001,-1000,-999,0,999,1000,1001):
            require(classify(70000+dt,70000,shift)['only0']==int(abs(dt)<=1000),'inclusive edge')
        for dt in (-2001,-2000,0,2000,2001):
            require(classify(70500,70000,shift,70000+dt)['overlap']==int(abs(dt)<=2000),'cross veto')
        for t in (50999,51000,117999,118000):
            require(classify(t,t,shift)['edge']==int(not 51000<=t<118000),'segment edge')
    n=0
    def reject(data,why):
        nonlocal n
        try:
            r.replay(data)
        except ValueError as e:
            require(str(e)==why,(why,str(e)))
            n+=1
            return
        raise AssertionError(why)
    def mutate(key,value,why):
        reject(seal({**blobs,key:value}),why)
    payload=blobs['clicks.bin']
    reject({**blobs,'clicks.bin':payload[:-1]},'hash')
    reject({**blobs,'extra':b''},'file set')
    reject({**blobs,'manifest.json':blobs['manifest.json'].replace(b'COMPLETE',b'ABORTED')},'run')
    reject({**blobs,'manifest.json':blobs['manifest.json'].replace(b'synthetic',b'hardware_port')},'run')
    mutate('clicks.bin',payload[:-1],'length')
    mutate('clicks.bin',payload[:-24],'counter comparison')
    mutate('clicks.bin',6*frame,'sequence') # Exactly 61 times 24 bytes.
    mutate('config.json',blobs['config.json'].replace(b'B-',b'B+'),'profile')
    mutate('config.json',blobs['config.json'].replace(b'X6-QGC-MTP-P0.click24.test1',b'OPTIK-CHSH-0.1'),'profile')
    mutate('calibration.original',r.calibration().replace(b'137',b'138'),'calibration')
    mutate('counter.json',blobs['counter.json'].replace(b'"7"',b'"6"'),'counter comparison')
    for index,field,val,why in [(0,0,1,'sequence'),(1,0,0,'sequence'),(1,1,100,'timestamp order'),
                                (0,2,4,'channel'),(0,3,1,'setting'),(16,3,0,'setting'),
                                (0,4,1,'quality'),(0,5,1,'quality'),(219,1,2**64-1,'coverage'),
                                (3,1,100600,'repeated port')]:
        rows=[list(x) for x in r.TAG.iter_unpack(payload)]
        rows[index][field]=val
        if why=='repeated port':
            # Put both raw port-0 events inside one gate without changing channel totals.
            rows[1][1]=99000
        mutate('clicks.bin',b''.join(map(encode,rows)),why)
    print('PASS | 48 Zeitgrenzen,',n,'abgewiesene Gegenproben. SYNTHETIC_ONLY. Hardware NOT_RUN.')
    return frame

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--repo',type=Path)
    a=p.parse_args()
    frame=tests()
    if a.repo:
        legacy(a.repo.resolve(),frame)
