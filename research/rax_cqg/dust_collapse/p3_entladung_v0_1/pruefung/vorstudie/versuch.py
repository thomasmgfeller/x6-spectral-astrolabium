# SPDX-License-Identifier: Apache-2.0
"""Rekonstruktion, Einzelschritt im getrennten Prozess und Wiederholungsversuche."""
import sys,subprocess,shutil,tempfile
from pathlib import Path
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from eingang import *
from intervall import span
LOSS=num('1/16')
def dump(name,obj):
    b=(json.dumps(obj,sort_keys=True,ensure_ascii=False,separators=(',',':'))+'\n').encode()
    f=ROOT/'daten'/(name+'.json')
    if '--generate' in sys.argv:f.write_bytes(b)
    else:assert f.read_bytes()==b,name
def fits(x,n):
    if x.b<=n*B:return True
    assert x.a>n*B,(x,n)
    return False
def echo(req,rho):
    p={};d=ZERO;r=ZERO;ps=[{}]
    for i,(j,c) in enumerate(req+[(mul(v,-1),f)for v,f in req[::-1]]):
        p,e,f,w,t=profile(p,j,c)
        r=maximum(r,d+t);d+=rho*c
        if i<3:ps.append(p)
        else:
            for x in diff(p,ps[5-i]).values():close(x,ZERO)
    return r,d
def count(r,d,budget):
    if not fits(r,budget-1):return 0
    if d.b==0:return 'dauerhaft'
    assert d.a>0
    n=1+((budget-1)*B-r.b)//d.b
    assert fits(r+(n-1)*d,budget-1) and not fits(r+n*d,budget-1)
    return n
def repeat(req,rho,budget,whole):
    # Bank nicht zurücksetzen. Die Rechnung endet beim ersten abgewiesenen Schritt.
    s=initial(budget)
    for i in range(12):
        j,c=req[i%3];old=serial(s)
        nxt,k=gate(s,j,c,loss=rho)
        if not k['ok']:
            assert s is nxt and serial(s)==old
            return i
        s=nxt
        close(energy(s['p'])+s['b2']/2+s['heat'],num(budget))
        if i%3==2:close(energy(s['p']),whole*((i//3+1)**2))
    raise ArithmeticError('Versuchsgrenze erreicht')
def boundary(req,rho,budget,r,d,n):
    # Mit frischen entgegengesetzten Paketen prüfen. Nulllage des Impulses
    # am Zyklusende ist eine algebraische Identität, kein Zurücksetzen.
    probes=[(0,False)] if n==0 else [(0,True)] if n=='dauerhaft' else [(n-1,True),(n,False)]
    for first,ok in probes:
        s=initial(budget);s.update(heat=d*first,b2=s['b2']-2*d*first)
        assert s['b2'].a>=2*B
        for j,c in req+[(mul(x,-1),v)for x,v in reversed(req)]:
            z,k=gate(s,j,c,loss=rho)
            if not k['ok']:
                assert z is s and not ok
                break
            s=z
        else:
            assert ok
            for v in s['p'].values():close(v,ZERO)
            close(s['heat'],d*(first+1));close(s['b2']/2+s['heat'],num(budget))
def run(proc):
    assert sha256((ROOT/'Plan.json').read_bytes()).hexdigest()==(ROOT/'Versuchsvorgabe.sha256').read_text().split()[0]
    assert PLAN['E0']==64 and PLAN['E_min']==1 and PLAN['Kontrollbudgets']==[32,128]
    dataset={};loops={};stats={};nn=0;cnt=Counter()
    for tag,mode,h,R in cases():
        orig=a.seal(R)
        table=dataset.setdefault(tag,{})[mode]={}
        stress=loops.setdefault(tag,{})[mode]={}
        results={'':({},ZERO,initial(),{})}
        packets={}
        for key in KEYS:
            i=len(key);lab=str(7+i);row,stock=R[key]
            p,last,s,prior=results[key[:-1]]
            j,c=request(row,h,lab);j4,c4=request(row,h,lab,4)
            close(j['t*'],num(L[key[-1]]));close(c4*2,c);assert pack(j)==pack(j4)
            assert len(row['s'])==(13,10,9)[i-1]
            if i==2:assert not j['t14'].zero()
            packets[key]=(j,c)
            pp,e,f,w,t=profile(p,j,c)
            close(f-e,w)
            assert {u+x:y for u,y0 in stock.items()for x,y in y0.items()}==pack({x:y for x,y in pp.items()if not x.endswith('*')})
            peak=maximum(last,t)
            aux={k:maximum(prior.get(k,ZERO),profile(p,j,C,M)[-1])for k,C,M in [('K4',c4,ONE),('I05',c,ONE/2),('I2',c,2*ONE)]}
            if s is not None:
                msg=dict(state=serial(s),H=bit(h),aktueller_ort=lab,messung=row)
                proc.stdin.write(json.dumps(msg)+'\n');proc.stdin.flush()
                state,info=gate(s,j,c)
                assert json.loads(proc.stdout.readline())==[serial(state),info]
                assert info['ok']==fits(peak,63)
                nn+=1
                if info['ok']:
                    assert pack(state['p'])==pack(pp)
                    close(f+state['b2']/2,num(64));s=state
                else:
                    assert state is s
                    s=None
            results[key]=(pp,peak,s,aux)
            comp=parts(pp);close(total(comp.values()),f)
            table[key]=pack(dict(E=f,C=c,W=w,Spitze=t,Maximum=peak,**comp,**aux))
        assert a.seal(R)==orig
        null=results['000'][0]
        for word in WORDS:
            req=[packets[word[:i+1]]for i in range(3)]
            final,peak,_,aux=results[word]
            f=energy(final)
            contrast=energy(diff(final,null))
            data=dict(Kontrast=bit(contrast),Differenz=bit(f-energy(null)))
            if word!='000' and word.count('+')==word.count('-'):
                assert contrast.a>0 and f.a>0
                cnt['ausgeglichen']+=1
            for i,rho in enumerate([ZERO,LOSS]):
                r,d=echo(req,rho)
                close(d,2*rho*total(c for j,c in req))
                if not i:close(r,peak)
                line=data[str(i)]=dict(R=bit(r),D=bit(d))
                for budget in [32,64,128]:
                    n=count(r,d,budget)
                    z=repeat(req,rho,budget,f)
                    boundary(req,rho,budget,r,d,n)
                    line[str(budget)]=[z,n]
                    if not i:assert (z>=3)==fits(peak,budget-1)
            stress[word]=data
            for name in ('Alle',mode):
                v=stats.setdefault(name,dict(Woerter=0,Reihen={},Werte={},Zaehler=Counter()))
                v['Woerter']+=1
                def addv(k,x):v['Werte'].setdefault(k,[]).append(x)
                for k,x in dict(Maximum=peak,E=f,**aux,D=read(data['1']['D']),R=read(data['1']['R'])).items():addv(k,x)
                if word!='000' and word.count('+')==word.count('-'):
                    addv('Ausgeglichen',contrast)
                    addv('DiffNull',read(data['Differenz']))
                for ii in range(1,4):
                    step=table[word[:ii]]
                    for k in ('C','E','Spitze','W'):addv(k+str(ii+7),read(step[k]))
                    w=read(step['W'])
                    assert not w.zero()
                    if w.b<0:v['Zaehler']['Rueckgabe'+str(ii+7)]+=1
                    most=maximum(*[read(table[word[:ll]]['Spitze']) for ll in range(1,4)if ll!=ii])
                    if read(step['Spitze']).a>most.b:v['Zaehler']['Maximum'+str(ii+7)]+=1
                for k,x in aux.items():
                    if fits(x,63):v['Zaehler'][k]+=1
                for i in ('0','1'):
                    for budget in ['32','64','128']:
                        z,n=data[i][budget]
                        zc=v['Reihen'].setdefault(i+'_'+budget,dict(Kontakte=Counter(),Echo=[]))
                        zc['Kontakte'][z]+=1
                        zc['Echo'].append(n)
    assert cnt['ausgeglichen']==336
    for k,v in stats.items():
        v['Werte']={m:bit(span(y))for m,y in v['Werte'].items()}
        for line in v['Reihen'].values():
            y=line['Echo']
            line['Echo']=[min(y,key=lambda z:10**10 if type(z)==str else z),max(y,key=lambda z:10**10 if type(z)==str else z)]
    dump('Raster',dataset);dump('Wiederholung',loops);dump('Bilanzen',stats)
    print('PASS 2184 rekonstruierte Präfixe,',nn,'getrennt ausgeführte Kontakte, 336 ausgeglichene Wörter')
    print('PASS 1512 Wörter × 2 Verlustfälle × 3 Budgets, Wiederholung, Rückhub und Grenzprüfung')
def main():
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp)
        for f in ['speicher.py','intervall.py']:shutil.copyfile(ROOT/'kern'/f,d/f)
        with subprocess.Popen([sys.executable,'-IBS',str(d/'speicher.py')],cwd=d,stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as proc:
            try:run(proc)
            finally:proc.stdin.close()
            assert not proc.wait()
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    main()
