# SPDX-License-Identifier: Apache-2.0
"""Explorative Nachprüfung nach Öffnung des ersten Vergleichs."""
from erzeugen import *
from inverse import *
from ablauf import sha
import tempfile,shutil,subprocess,sys
def run(out,workers):
    R=json.loads((out/'Referenz.json').read_text())
    F=json.loads((out/'Prognose.json').read_text())['13']
    V=json.loads((out/'Messung.json').read_text())['13']
    key,=[k for k,s in R.items() if D(s['D'])*D(F[k]['rows'][0]['D'])<0]
    f=F[key]['rows'][0]
    q=Model(26)
    assert f['n']==26==R[key]['n']
    # Der angepasste Parametersatz wird zum zweiten Zeugen. Unabhängiger Start.
    par=list(map(D,f['params']))
    X=[q.solve(par,w)[0] for w in (2048,2042,2054,2051)]
    assert norm([a-D(b) for a,b in zip(controls(X[1])+controls(X[2]),V[key])])<D('5e-14')
    other=dict(n=26,params=f['params'],X=[list(map(str,x)) for x in X],
               D=str(X[-1][35]-X[-1][34]),group='Kollision',partner=key)
    assert D(other['D'])*D(R[key]['D'])<0
    newkey=sha(out/'Prognose.json')[:14]
    R[newkey]=other
    (out/'Kollision.json').write_text(raw({newkey:other}))
    packets={}
    for d in [14,15]:
        for i,r in R.items():
            x=[list(map(D,t)) for t in r['X']]
            obs=controls(x[1])+controls(x[2])
            v=[str(t.quantize(D(1).scaleb(-d))) for t in obs]
            assert norm([a-D(b)for a,b in zip(obs,v)])<D('.5').scaleb(-d)-D('1e-55')
            packets.setdefault(str(d),{})[i]=v
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp);(tmp/'quellen').mkdir()
        for path in ['modell.py','inverse.py','lesen.py','quellen/Zertifikat.lean']:
            shutil.copyfile(HERE/path,tmp/path)
        (tmp/'Messung.json').write_text(raw(packets))
        subprocess.run([sys.executable,'-B','-S','lesen.py',str(workers)],cwd=tmp,check=True)
        shutil.copyfile(tmp/'Messung.json',out/'Nachmessung.json')
        shutil.copyfile(tmp/'Prognose.json',out/'Nachprognose.json')
    f=json.loads((out/'Nachprognose.json').read_text());summ={}
    for d,v in f.items():
        summ[d]=dict(N=sum(t['selected']==R[i]['n'] for i,t in v.items()),
           both=sum(t['selected']==R[i]['n']and D(t['rows'][0]['D'])*D(R[i]['D'])>0 for i,t in v.items()),
           cases=len(v),abstain=sum(t['selected'] is None for t in v.values()),
           max_D_error=str(max(abs(D(t['rows'][0]['D'])-D(R[i]['D']))for i,t in v.items())),
           max_k_error=str(max(abs(D(t['rows'][0]['params'][0])-D(R[i]['params'][0]))for i,t in v.items())),
           max_m_error=str(max(abs(D(t['rows'][0]['params'][1])-D(R[i]['params'][1]))for i,t in v.items())))
    (out/'Nachvergleich.json').write_text(raw(summ))
if __name__=='__main__':run(HERE/'daten',3)
