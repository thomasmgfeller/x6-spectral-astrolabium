# SPDX-License-Identifier: Apache-2.0
"""Explorative Verfeinerung nach Einsicht in die Fünfstufenprobe. Exakte, ungerundete Modellgrössen."""
import sys,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from feder import *
def series(factor,tag,mode,key,src,tables):
    m={k:src[tag][k]for k in ('start','endkraft')}
    H=read(m['start']['H'])
    state=h.a.init(int(tag[:2]),m)
    chain=[];path=[]
    for n,sign in enumerate(key,8):
        last=str(Q(factor*(1 if sign=='+'else -1),10**6))
        cmd=dict(id=str(n),L=last)
        if mode in ('Quelle','Bilanz'):
            rec=h.a.evaluate(m,mode,path,last)
            cmd['x']=rec['x'];path.append(rec)
        elif mode=='Eingang':cmd['last']=m['endkraft']if n==10 else [0,0]
        else:
            p=tables[tag][mode[:-1]][n-8]
            if mode[-1]=='1':p=dict(p,paar=[[[0,0],[0,0]]for _ in p['paar']])
            cmd['poly']=p
        event,state=h.a.step(state,cmd)
        j,C=arrivals(event,H,n,num(last))
        chain.append((read(event['x'][0]),j,C))
    return H,chain

def run():
    src=load(h.a.OLD/'daten/Eingaben.json')
    tables=load(h.V/'daten/Koeffizienten.json')
    data={}
    for k in [17,18,19,20,32]:
        row={}
        if k<20:targets=itertools.product(h.TAGS,h.MODES,[''.join(s)for s in itertools.product('-+',repeat=3)])
        else:targets=itertools.product(['26_2042'],['Eingang','Bilanz'],['---'])
        for tag,mode,key in targets:
            H,seq=series(k,tag,mode,key,src,tables)
            f=(seq[2][0]-seq[1][0])/(seq[1][0]-seq[0][0])
            info={}
            for name,I0 in [('fest','1.45e-6'),('nachtraeglich','1.405e-6')]:
                z=initial()
                for _,j,C in seq:z=advance(z,j,C,H,num(I0))
                _,a,b=z['records']
                info[name]=b['S']/(a['S']*f)-1
            if key=='---'and tag in ('25_2042','26_2042')and mode in ('Eingang','Bilanz'):
                # Vfrei ist unabhängig von der Winkelmessung. Projektion aus beiden aktiven Wegen.
                c,d=seq[1][2],seq[2][2]
                (x,_),(y,_)=projected(seq)
                u=num('1.40e-6' if k<=19 else '1.38e-6')
                g=(c/d).sqrt()
                if mode=='Eingang':assert g.b<B and (g*x-y).b<0
                else:assert g.a>B and (g*x-y).a>0
                F=(y+release(d,H,u)[0])/(f*(x+release(c,H,u)[0]))-1
                info.update(Schnitt=F,I=u,r=g,Test=g*x-y,T9=x,T10=y,f=f,C9=c,C10=d)
                print('Paar',k,tag,mode,F,flush=True)
            row[tag+'/'+mode+'/'+key]=info
        data[str(k)]=row
        print(k,len(row),*[hull(x[name]for x in row.values()) for name in ('fest','nachtraeglich')],flush=True)
    store('Verfeinerung.json',data)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    run()
