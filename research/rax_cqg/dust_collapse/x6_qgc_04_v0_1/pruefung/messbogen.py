"""Only preflight of summary values. Cannot approve a measurement or drive hardware."""
from pathlib import Path
import sys,json,math
from copy import deepcopy
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from integration import bound
from moden import envelope
from q04_phase import referenz as ref
from q04_ort.ort import travel
FILES='mechanics optics safety images motion normal calibration freeze blind transfer spectral statistics'.split()
STATS='BD2_clear_low_mm D_clear_low_mm left_low right_low bridge_high travel_high_mm phase_rate_high_rad_s time_to_edge_high_ms D_high_um A_high_urad S_high_um B_high_urad'.split()
def form():
    return {'id':'X6-QGC-04','purpose':'PREFLIGHT_ONLY','run_id':None,'sha256':dict.fromkeys(FILES),'bounds':dict.fromkeys(STATS)}
def template():return json.dumps(form(),indent=2)+'\n'
def require(x,key):
    if not x:raise ValueError(key)
def evaluate(a):
    require(type(a)==dict and a.keys()==form().keys() and a['id']==form()['id'] and a['purpose']=='PREFLIGHT_ONLY','schema')
    h,v=a['sha256'],a['bounds']
    require(type(h)==type(v)==dict and set(h)==set(FILES) and set(v)==set(STATS),'fields')
    if None in [a['run_id'],*h.values(),*v.values()]:return 'NOT_READY | incomplete'
    require(isinstance(a['run_id'],str) and a['run_id'].strip(),'run')
    require(all(isinstance(x,str) and len(x)==64 and set(x)<=set('0123456789abcdef') for x in h.values()) and len(set(h.values()))==len(h),'records')
    require(all(type(x) in [float,int] and 0<=x<1e6 and math.isfinite(x) for x in v.values()),'finite nonnegative')
    bd,diag,l,r,b,m,rate,ms,d,A,s,B=[v[k] for k in STATS]
    require(l+r<=1 and b<=1 and ms>0,'scales')
    if bd<bound('BD2',8)[0] or diag<bound('D',8)[0]:return 'HOLD | aperture'
    if min(l,r)==0 or travel(l,r,b)<=m:return 'INCONCLUSIVE | motion'
    if rate>ref.V or ms>50.6 or d>2 or A>25 or s>5 or B>20:return 'HOLD | beyond profile'
    u,*_,total=envelope(d,A,s,B)
    require(u+ref.worst(.0506,ref.V)<.005 and total<.01,'budget')
    return 'REVIEW_ONLY | verify records and all other conditions independently'
def check():
    import hashlib
    require(template()==(ROOT/'Messbogen.json').read_text(),'template')
    a=form()
    require(evaluate(a).startswith('NOT_READY'),'blank')
    a.update(run_id='SYNTHETIC',sha256={x:hashlib.sha256(('fake '+x).encode()).hexdigest() for x in FILES},bounds=dict(zip(STATS,[10,11,.49,.49,.002,1.5,.02,50.6,2,25,5,20],strict=True)))
    require(evaluate(a).startswith('REVIEW_ONLY'),'test')
    for i,x,result in [(0,9.6,'HOLD'),(1,10,'HOLD'),(2,0,'INCONCLUSIVE'),(5,2,'INCONCLUSIVE'),(6,.1,'HOLD'),(8,3,'HOLD'),(9,None,'NOT_READY')]:
        z=deepcopy(a);z['bounds'][STATS[i]]=x;require(evaluate(z).startswith(result),STATS[i])
    for x in [True,-1,float('nan'),float('inf'),'2']:
        z=deepcopy(a);z['bounds'][STATS[0]]=x
        try:evaluate(z)
        except ValueError:continue
        raise RuntimeError('bad type')
    print('PASS | blank and synthetic screens | no automatic release')
if __name__=='__main__':
    if sys.argv[1:]==['--template']:sys.stdout.write(template())
    elif sys.argv[1:]==['--test']:check()
    else:
        if len(sys.argv)>2:raise SystemExit('one input')
        def unique(pairs):
            require(len(pairs)==len(dict(pairs)),'duplicate')
            return dict(pairs)
        x=Path(sys.argv[1]) if len(sys.argv)==2 else ROOT/'Messbogen.json'
        try:print(evaluate(json.loads(x.read_text(encoding='utf-8'),object_pairs_hook=unique)))
        except (TypeError,ValueError,OSError) as e:raise SystemExit('INVALID | '+str(e))
