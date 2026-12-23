"""Contract guards and entirely synthetic workflow tests. No authority to approve runs."""
from pathlib import Path
from hashlib import sha256
from math import isfinite,log,sqrt,ceil
import json,sys
base=Path(__file__).resolve().parents[1]
def digest(obj):
    return sha256(json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
def file_hash(name):
    return sha256((base/name).read_bytes()).hexdigest()
def orderhash():
    sys.path.insert(0,str(base/'modell'))
    from kern import relations
    return digest([list(relations(n)) for n in range(5)])
def contracts():
    model={'model_id':'CST-DUST-COHERENT-BOUNDARY-001','model_version':'atomic.v0.1/readout.audit1',
        'state_space_id':'C3 at T=-1/4','encoding_id':'element count 0,1,2 with positive sqrt(p)',
        'observable_id':['A','B','joint','number_resolved'],'evidence_class':'finite_model',
        'causal_order_hash':orderhash(),'causal_order_scope':'full finite ensemble. See plan and generator, no single fixed order.',
        'plan_sha256':file_hash('modell/original/plan.json'),'generator_sha256':file_hash('modell/kern.py'),
        'target_operation':'effects from A,B by congruence with diag(p)^(-1/2), resolved blocks generated separately',
        'target_distribution':'modell/Soll.json','target_sha256':file_hash('modell/Soll.json'),
        'compiler_version':'XMC-01.audit1','compiler_sha256':file_hash('modell/kompiler.py'),
        'resolved_sha256':file_hash('modell/zusatz.py'),'evidence':'retrospective internal check'}
    impl={'id':'QCU-execution-template.audit1','model_hash':digest(model),
        'networks':[file_hash('modell/Netze.json'),file_hash('modell/Zahlnetze.json')],
        'device':None,'calibration':None,'setting_map':None,'firmware':None,'timebase':None,
        'raw_schema':None,'trial_rule':None,'blind_split':None,'statistical_plan':None,
        'channel_model':None,'witness_receipt':None,'readiness':'NOT_READY','execution':'NOT_RUN'}
    return {'model':model,'execution':impl,'execution_hash':digest(impl)}
def pin(x):
    keys=('kind','calibration_ids','confirmation_ids','locked_before','min_n','limit')
    return digest({k:x[k] for k in keys})
def check_synthetic(frozen,manifest):
    # Structure check only. Confirmation results can never issue a hardware PASS.
    if pin(manifest)!=frozen:return 'INVALID'
    if manifest.get('kind')!='synthetic':return 'INVALID'
    if set(manifest['calibration_ids']) & set(manifest['confirmation_ids']):return 'INVALID'
    if not (manifest['calibration_ids'] and manifest['confirmation_ids']):return 'NOT_READY'
    if not manifest['locked_before']<manifest['first_event']:return 'INVALID'
    if manifest['postfit'] or manifest['error_flags'] or not manifest['complete']:return 'INVALID'
    if manifest['n']<manifest['min_n']:return 'INCONCLUSIVE'
    u,l,m=manifest['upper'],manifest['lower'],manifest['limit']
    if not all(isfinite(x) for x in (l,u,m)) or not (0<=l<=u<=1 and 0<=m<=1):return 'INVALID'
    return 'PASS' if u<=m else ('FAIL' if l>m else 'INCONCLUSIVE')
def guards():
    # Illustrative abnormal cases for a SIMULATED replay summary only.
    x=dict(kind='synthetic',calibration_ids=['D'],confirmation_ids=['T'],locked_before=1,first_event=2,
        postfit=False,error_flags=[],complete=True,n=80,min_n=60,upper=.02,lower=.005,limit=.04)
    assert check_synthetic(pin(x),x)=='PASS'
    assert check_synthetic(pin(x),dict(x,limit=.08))=='INVALID'
    for changes,want in [
        (dict(confirmation_ids=['D']),'INVALID'),(dict(locked_before=2),'INVALID'),
        (dict(kind='measurement'),'INVALID'),(dict(postfit=True),'INVALID'),
        (dict(n=20),'INCONCLUSIVE'),(dict(calibration_ids=[]),'NOT_READY'),
        (dict(complete=False),'INVALID'),(dict(error_flags=['gap']),'INVALID'),
        (dict(upper=.06),'INCONCLUSIVE'),(dict(lower=.05,upper=.07),'FAIL')]:
        y=dict(x,**changes)
        assert check_synthetic(pin(y),y)==want
    assert not any(contracts()['execution'][k] for k in ['device','calibration','blind_split','statistical_plan'])
    n=ceil(log(2*18/.01)/(2*.00207**2))
    print('PASS | 12 synthetische Regeltests. Keine Zeitbezeugung. Bestätigungsmessung NOT_RUN.')
    print('Reines Rechenbeispiel 18 Anteile, alpha=0.01, Halbbreite 0.00207 | n je Eingabe',n)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Ohne -O starten')
    if '--json' in sys.argv:print(json.dumps(contracts(),indent=2))
    else:
        assert contracts()==json.loads((base/'vertrag/Bindung.json').read_text())
        guards()
