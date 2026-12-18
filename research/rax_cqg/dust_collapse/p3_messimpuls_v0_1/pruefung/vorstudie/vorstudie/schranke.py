# SPDX-License-Identifier: Apache-2.0
"""Untere Schranken für alle gemeinsamen Trägheiten und erreichbare obere Schranken."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from versuche import *
from feder import ZERO,energy,add,dif,eta,ONE,dt_half,release,pairs
# Aus #560 feder.projected. Der Kredit aus der anfänglichen Drehbewegung wird
# fallweise bestimmt. Die frühere spezielle Obergrenze 0,00019 entfällt.
def projected(seq):
    """Bereich für beliebige zulässige Nachläufe. Radabgriffe exakt, Winkelarbeit über die Differenzenergie."""
    stages=[];P={};D=ZERO
    for i,(_,j,C) in enumerate(seq):
        if i:assert all(key not in j for pair in pairs for key in pair)
        u=64-D-energy(P)
        v=64-D-C-energy(add(P,h.mul(j,ONE/2)))
        P=add(P,j);w=64-D-energy(P)-C
        stages.append(dict(Vfrei=[u,u-C/4,u-C,v,w,w+C*45/64,w+C*15/16]))
        D+=C/16
    credit=total(sq(o)for o in dif(seq[0][1]))/4
    assert credit.b<num('.00020').a
    # Der ausschliesslich durch Radabgriffe bedingte Offset wird mitgeführt.
    # Ein zusätzlicher positiver Winkelrückfluss wird von späteren Abgriffen
    # mit (1+eta)^-2 gedämpft. Seine Summe ist höchstens credit.
    extra=I(0,credit.b)
    w=ZERO
    out=[]
    for (_,j,C),r in zip(seq[1:],stages[1:],strict=True):
        acc=[];freq=[2*C,2*energy(j),15*C/8]
        for k,v in enumerate(r['Vfrei']):
            before=(2*(v+w+extra)).sqrt()
            if k:acc.append(dt_half(left,before,freq[(k-1)//2]))
            w-=(v+w)*(1-ONE/sq(1+eta))
            assert (v+w).a>19*B
            left=(2*(v+w+extra)).sqrt()
        out.append((total(acc),left))
    return out

def witness(p,e):
    H=read(p['H'])
    seq,_=commit(p,('0',)*3,e)
    (x,_),(y,_)=projected(seq)
    t,u,v=[row[0]for row in seq]
    return [dict(T=a,C=seq[i][2],H=H,d=d)for i,a,d in [(1,x,u-t),(2,y,v-u)]]
def exclusion(x,y,mult,point,low):
    # D(I) = T_x+R_x - mult*(T_y+R_y). T in festen Einschlüssen.
    # Das Quadrat des Quotienten der R-Ableitungen ist gebrochen linear.
    r=y['C']/x['C']
    r0=r*(x['H']/y['H']).sqrt()
    rinf=r.sqrt()
    assert mult.a>0
    if low:assert max(r0.b,rinf.b)<mult.a
    else:assert min(r0.a,rinf.a)>mult.b
    def S(z):return z['T']+release(z['C'],z['H'],point)[0]
    gap=S(x)-mult*S(y)
    print('unterhalb'if low else 'oberhalb',point,'Faktor',mult,'Abstand',gap)
    assert gap.a>0
    return dict(x=x,y=y,Multiplikator=mult,Ableitung0=r0,AbleitungInf=rinf,Abstand=gap)
def check_bounds():
    prepared,_=data()
    tests={name:witness(*v)for name,v in prepared.items()}
    def prove(a0,b0,split,bound,upper,keys,gain=None):
        threshold=num(split);delta=num(bound);lim=num(upper)
        safe=delta+num("1e-8")  # Expliziter Abstand auch für das Infimum.
        certificate={}
        for name,low in [(a0,True),(b0,False)]:
            t9,t10=tests[name]
            if gain is None:
                other=t9
                mult=(1+safe)*t10['d']/other['d']
            else:
                other=tests['D'][1]
                mult=(1+safe)/(1-safe)*t10['d']/other['d']
            certificate[name]=exclusion(t10,other,mult,threshold,low)
        achievable={}
        for tag in keys:
            p,e=prepared[tag]
            H=read(p['H'])
            seq,_=commit(p,(Band,)*3,e)
            z=run(seq,H,threshold)
            t,u,v=[s[0]for s in seq]
            rho=num(gain)if gain else (u-t)/z[1]['S']
            defect=rho*z[2]['S']/(v-u)-1
            assert defect.norm()<lim.a,(tag,defect)
            achievable[tag]=defect
        print('PASS',a0,b0,gain,100*delta,'< maximaler Fehler im Optimum <',100*lim,'%')
        return dict(Trennwert=threshold,Untergrenze=delta,Geprueft=safe,Obergrenze=lim,Belege=certificate,
                    Gang=num(gain)if gain else None,Erreichbar=achievable)
    values={
      'Paar':prove('A','B','1.24388e-6','.03150','.03152','AB'),
      'Verlauf':prove('C','B','1.3618e-6','.03261','.03264',prepared),
      'Gemeinsam':prove('25_2048','B','1.2615e-6','.02309','.02310',prepared,'2.413733'),
      'VierLokal':prove('A','B','1.24388e-6','.02304','.02307','ABCD','2.4185')
    }
    put('Schranken.json',values)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    check_bounds()
