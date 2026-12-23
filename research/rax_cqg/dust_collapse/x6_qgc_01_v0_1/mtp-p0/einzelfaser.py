"""Synthetischer Integrationstest der bevorzugten Variante, keine Gerätebefehle."""
from pathlib import Path
import importlib.util, json, csv, math
from fractions import Fraction as Q
root=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('bruecke',root/'p0_bruecke/bruecke.py')
b=importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)
check=b.check
N=1000
def estimate(count):
    h=count['accepted']
    check(h>0 and h==sum(count[k] for k in ('only0','only1','empty','double')),'denominator')
    return Q(count['only0']-count['only1'],h)
def contrasts(scores):
    return tuple((scores[i]-scores[j])/2 for i,j in [(0,4),(12,10),(13,14)])
def generate(rows,case):
    m=b.attach(False)
    m.RUN='0800000000000000000000000000000'+str(case)
    cfg=json.loads(m.plan())
    cfg.update(run_id=m.RUN,schema='X6-QGC-MTP-P0.single-fibre.synthetic',scenario=case,
               test_efficiency_fifths=([1,4] if case==4 else [5,5]),B_plus='vacuum_in_selected_fibre')
    m.plan=lambda:m.raw_json(cfg)
    clicks=bytearray()
    channels=[]
    for i,r in enumerate(rows):
        check((r['input'],int(r['phi_deg']),r['logical_axis'])==m.CONDITIONS[i] and i==int(r['setting_id']) and r['status']=='DESIGN_ONLY','axes')
        n=round(Q(r['p0_ideal'])*N)
        check(n==b.EXPECTED[i],'incompatible design')
        if case in (1,2,3) and i in (10,12):n=N-n if case==1 else N//2
        if case==3 and i in (13,14):n=N if i==13 else 0
        if case==5:n=N//2
        # Deterministic rounding and sequence, no randomness or realistic detector statistics.
        n0,n1=(round(Q(n,5)),round(Q((N-n)*4,5))) if case==4 else (n,N-n)
        channels.append([str(j) for j in (n0,n1,N,N)])
        for j in range(N):
            t=i*(m.SEG+m.GAP)+250000000+j*1000000000
            if j<n0+n1:
                b.emit(clicks,t+(100 if j>=n0 else 0),int(j>=n0),i)
            b.emit(clicks,t+500,3,i)
            b.emit(clicks,t+500000000-200,2,i)
    blobs={'clicks.bin':bytes(clicks),'counter.json':m.raw_json(dict(channel_counts=channels,transitions='0')),
           'config.json':m.plan(),'calibration.original':m.calibration()}
    final=dict(run_id=m.RUN,origin='synthetic',state='COMPLETE',config_sha256=m.digest(m.plan()),overflows=False)
    files={p:dict(bytes=len(x),sha256=m.digest(x)) for p,x in blobs.items()}
    blobs['manifest.json']=m.raw_json(dict(schema='x6.photonics.run.v1',final=final,
                                           files=files,physical_qualification='NOT_RUN'))
    out=m.replay(blobs)
    check(out['hardware']=='NOT_RUN' and out['evidence']=='SYNTHETIC_ONLY','evidence')
    scores=[]
    for seg,c in zip(out['by_setting'],channels,strict=True):
        a,h=seg['heralds']['B-'],seg['heralds']['B+']
        check(a['accepted']==h['accepted']==h['empty']==N and a['double']==0,'B+ incorrectly pooled')
        check([str(a['only0']),str(a['only1'])]==c[:2],'count mismatch')
        scores.append(estimate(a))
    return contrasts(scores),out['events']
def main():
    rows=list(csv.DictReader((root/'Stellungen.csv').read_text().splitlines()))
    check(len(rows)==15,'incomplete')
    print('SYNTHETIC_ONLY | FC_A+ | B+ empty | B- | N=1000/setting | WZ WY WX')
    for j,(name,target) in enumerate([('ideal',(1,1,0)),('phase_reversed',(1,-1,0)),('output_dephased',(1,0,0)),('output_quarter_phase',(1,0,1)),('eta_20_80',(Q(1,2),Q(1,2),0)),('zero_overlap',(0,0,0))]):
        observed,n=generate(rows,j)
        check(observed==target,name)
        print('PASS |',name,n,'tags |',*(str(e) for e in observed))
    for n in (10000,100000):
        print('iid | n=%d | three contrasts 99%% half-width %.7f | 60 cell shares 99%% half-width %.7f'%(n,math.sqrt(math.log(600)/n),math.sqrt(math.log(12000)/(2*n))))
    print('iid | for half-width <=0.01 | three contrasts n=%d | 60 cell shares n=%d'%(math.ceil(math.log(600)/.01**2),math.ceil(math.log(12000)/(.01**2*2))))
    # Empty windows and ambiguous clicks must never be discarded from valid denominators.
    check(estimate(dict(only0=30,only1=10,empty=50,double=10,accepted=100))==Q(1,5),'all heralds')
    b.reject(lambda: estimate(dict(only0=0,only1=0,empty=0,double=0,accepted=0)),'denominator')
    print('PASS | double and empty give 0, zero denominator rejected. Hardware NOT_RUN.')
if __name__=='__main__':main()
