"""X6 Uhr 21 · getrennter Datenweg. Python 3.12+, Standardbibliothek.
Keine Importe aus der Untersuchung. Keine Netzaufrufe, kein Ausführen fremden Codes.
"""
from collections import Counter, defaultdict
import csv, io, json, hashlib
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
from zipfile import ZipFile
from functools import lru_cache

BASE = Path(__file__).resolve().parent
SOURCE = "6e2aaea0969724c0014f1c9be5c8b5a0b61d1ec351ad3c16a4ebe1130788b172"
WORDS = (1152,1920,2176,2944)
Z = (15,17,20,22)
K = 2**21
R = Q(1,10**49)
H = 10**68
def sha(data):
    return hashlib.sha256(data).hexdigest()
def encode(obj):
    return (json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(',',':'))+'\n').encode()

def derive(path):
    """Leitet aus dem unveränderten Originalarchiv einen reduzierten Datenauszug ab."""
    raw = Path(path).read_bytes()
    if sha(raw)!=SOURCE:
        raise ValueError('Unerwarteter SHA-256-Wert des Originalarchivs')
    z = ZipFile(io.BytesIO(raw))
    pre='X6_Retardierte_Uhr_21/'
    old=ZipFile(io.BytesIO(z.read(pre+'Eingaben/Vorarbeit.zip')))
    def readold(file):
        return json.loads(old.read('X6_Praeparation_und_Empfang/'+file))
    def data(file):
        return z.read(pre+'Ergebnisse/'+file)
    def lines(file):
        return map(json.loads,data(file+'.jsonl').splitlines())
    def csvrows(name):
        return csv.DictReader(io.StringIO(data(name+'.csv').decode()))
    roots=readold('Eingaben/Wurzeln.json')
    coupling=readold('Frueh/Kopplung.json')
    graph=readold('Eingaben/Modelle.json')['ordnungen']
    neutral={}
    for r in lines('neutral'):
        assert r['status']=='OK' and r['t']==0 and Q(r['m'])==0
        n=int(r['f'][1:3])
        free=[i for i in range(n-1) if i not in (0,1,2,3,7,8,9,10)]
        ts=[Q(r['coords'][free.index(i)],H)+5 for i in Z]
        assert all(abs(t*2**80-round(t*2**80))+R*2**80<Q(1,2) for t in ts)
        neutral[r['f'],r['s']]=[Q(round(t*2**80),2**80) for t in ts]
    assert len(neutral)==96
    groups={}
    for (f,s),pkt,clock in zip(json.loads(data('Zuordnung.json')),lines('Vorgaben'),lines('Vorhersagen'),strict=True):
        n=int(f[1:3])
        x=list(map(Q,roots[f]['roots'][s]['center']))
        L=Q(roots[f]['cut_lambda']) if s=='zero' else 62+Q(2*coupling[f]+1,256)
        assert x[:2]==[-5,-4] and list(map(Q,pkt))==[x[2]+5,L,*neutral[f,s],-1 if n==25 else 1]
        assert all(x[n+i]==0 for i in Z) and x[n+3]==Q(1,8)
        assert max(x[n+i] for i in [7,8,9,10])<Q(1,250)
        assert (f,s) not in groups
        fixed=[8,9,10,n-1]
        groups[f,s]=dict(f=f,s=s,n=n,packet=pkt,clock=clock[2],
            held=[[i,str(x[i]+5),str(x[n+i])] for i in fixed]+[[7,None,str(x[n+7])]],samples=[])
    prev={}
    for r in lines('original'):
        assert r['status']=='OK'
        n=int(r['f'][1:3])
        free=[i for i in range(n-1) if i not in (0,1,2,3,7,8,9,10)]
        prev[r['f'],r['s'],r['m'],r['t']]=[r['coords'][free.index(21)],*r['coords'][-2:]]
    assert len(prev)==1152
    for r in lines('fest'):
        f,s=r['f'],r['s']
        n=groups[f,s]['n']
        assert r['status']=='OK' and r['modus']=='fest'
        assert Q(r['delta'])+R*Q(r['lip'])<R
        a=2048+256*Q(r['m'])
        assert a in WORDS
        free=[i for i in range(n-1) if i not in (0,1,2,3,7,8,9,10,*Z)]
        x=dict(zip(free+[i+n for i in free]+[3,7],r['coords'],strict=True))
        keep=[3,7,16,18,19,21]+list(range(23,n-1))
        v={str(i):x[i] for i in keep+[j+n for j in keep if j not in (3,7)]}
        groups[f,s]['samples'].append([int(a),r['t'],v,prev.pop((f,s,r['m'],r['t']))])
    assert not prev
    # Für die alte Serie wird nur der Vergleich der Vorzeichen aufbewahrt.
    before=[]
    for r in csvrows('Altvergleich'):
        o,t=Q(r['Reserve_orig']),Q(r['Reserve_fest'])
        assert abs(o)>2*R and abs(t)>2*R
        before.append([r['Fall'],r['Start'],int(r['Wort']),int(o>0),int(t>0)])
    return dict(order={str(n):graph[str(n)] for n in (25,26)},groups=list(groups.values()),older=before)

@lru_cache(None)
def graph_rows(edges,n,L):
    E=set(edges)
    assert (3,21) not in E and (21,3) not in E
    assert (11,12) in E and (12,7) in E
    delta={(15,16):-Q(1,10**11),(16,18):-Q(1,10**11),(17,18):-Q(1,10**11),
           (18,7):-Q(1,10**11),(22,21):L,(22,7):-Q(89,8)}
    assert set(delta)<=E
    rows=defaultdict(dict)
    for i,j in sorted(E):
        length=sum((i,a) in E and (a,j) in E for a in range(n))
        c=(1,-9,16,-8,0)[min(4,length)]+delta.get((i,j),0)
        if c: rows[i][j]=c
    return rows

def predict(clock,word,upper):
    """Nur für die vier zugelassenen Wörter oder die Neutral-Kontrolle."""
    l,h=clock
    a=Q(19,6)+Q(word-2048,K)
    b0,b1=7-Q(4,K),7+Q(4,K)
    a0,a1=a-Q(104,K),a+Q(upper,K)
    if 32*l>=17*a1+15*b1 and 32*h<=15*a0+17*b0: return '1'
    if 32*h<17*a0+15*b0 or 32*l>15*a1+17*b1: return '0'
    return '?'
def blind(clock,upper):
    c={predict(clock,a,upper) for a in WORDS}
    return c.pop() if len(c)==1 else '?'
def target(t,x,y):
    assert x+2*R<y and 32*t-17*x-15*y>64*R
    gap=15*x+17*y-32*t
    assert abs(gap)>64*R
    return str(int(gap>0))
def outcome(guess,w):
    return 'offen' if guess=='?' else 'richtig' if guess==w else 'falsch'

def analyse(d):
    packets={}; clocks=[]; counts=defaultdict(Counter)
    mix=Counter(); optimum=mandatory=react=0
    arms=ends=0
    results=[]; table=[]; upgraded=[]
    mingap=None; minabs=None; maxabs=Q(0)
    for g in sorted(d['groups'],key=lambda h:(h['f'],h['s'])):
        f,s,n=g['f'],g['s'],g['n']
        obs=tuple(map(Q,g['packet']))
        assert len(obs)==7 and obs not in packets
        packets[obs]=f,s
        clk=tuple(map(Q,g['clock']))
        assert clk[0]<clk[1] and clk[1]-clk[0]<Q(1,10**55)
        clocks.append(clk)
        coarse,new=blind(clk,78),blind(clk,14)
        # Kein Zugriff auf die Lösungswerte in den beiden blinden Regeln oben.
        L=obs[1]
        C=graph_rows(tuple(map(tuple,d['order'][str(n)])),n,L)
        labels={}; weights={}; reaction=defaultdict(list)
        for a,dt,v,old in g['samples']:
            assert (a,dt) not in labels
            coord={int(i):Q(u,H) for i,u in v.items()}
            T={i:x+5 for i,x in coord.items() if i<n}
            T.update(zip(Z,obs[2:6],strict=True))
            V={i-n:x for i,x in coord.items() if i>=n}
            V.update(dict.fromkeys(Z,0))
            for j,tj,wj in g['held']:
                if tj is not None: T[j]=Q(tj)+(Q(dt,2**14) if j==n-1 else 0)
                V[j]=Q(wj)
            assert T[21]-R<=clk[0]<=clk[1]<=T[21]+R
            t,x,y=(Q(q,H)+5 for q in old)
            assert t+R<clk[0] or t-R>clk[1]
            w=target(T[21],T[3],T[7])
            assert target(t,x,y)==w
            assert -104+K*R<K*(T[3]-Q(19,6))-(a-2048)<14-K*R
            assert K*(abs(T[7]-7)+R)<4
            assert all(0<V[i]-R<V[i]+R<1 for i in (16,19,21))
            weights[a,dt]=[V[i] for i in (16,19,21)]
            labels[a,dt]=w
            for i in Z:
                center=width=Q(0)
                for j,c in C[i].items():
                    ht=R if j in coord else 0
                    hw=R if n+j in coord else 0
                    dy=T[j]-T[i]
                    center+=c*dy*V[j]
                    width+=abs(c)*(ht*abs(V[j])+hw*abs(dy)+hw*ht)
                assert abs(center)>width
                react+=1
                lo,hi=center-width,center+width
                reaction[i].append((lo,hi))
                minabs=min(minabs or abs(center),abs(center)-width)
                maxabs=max(maxabs,abs(center)+width)
            choices={'blind_alt':coarse,'neutral_alt':predict(clk,2048,78),'mit_Wort_alt':predict(clk,a,78),'blind_neu':new}
            for name,val in choices.items(): counts[name][outcome(val,w)]+=1
            results.append([f,s,a,dt,w,*choices.values()])
        assert set(labels)==set(product(WORDS,(-1,0,1)))
        for i in Z:
            v=sorted(reaction[i])
            diff=min(q[0]-p[1] for p,q in zip(v,v[1:]))
            assert diff>0
            mingap=min(mingap or diff,diff)
        for typ,pairs in [('arm',[((a,t),(4096-a,t)) for a in WORDS[:2] for t in (-1,0,1)]),
                          ('end',[((a,0),(a,t)) for a in WORDS for t in (-1,1)])]:
            for p,q in pairs:
                assert all(abs(x-y)>2*R for x,y in zip(weights[p],weights[q],strict=True))
                if typ=='arm': arms+=1
                else: ends+=1
        n0=list(labels.values()).count('0')
        mix[(n0,12-n0)]+=1
        assert (s=='zero' and 0<n0<=12) or (s=='A' and n0==0) or (s=='B' and n0==12)
        if predict(clk,2048,78)=='?':
            assert n0==6
        mandatory+=12*int(0<n0<12)
        optimum+=min(n0,12-n0)
        assert (new=='?')==(0<n0<12)
        if coarse!=new: upgraded.append((f,s,new))
        wcols=[]
        for a in WORDS:
            vals={labels[a,t] for t in (-1,0,1)}
            assert len(vals)==1
            wcols.append(vals.pop())
        table.append([f,s,n0,12-n0,*wcols,coarse,new,round(263851660*sum(clk)/2+1441025)+1])
    assert len(packets)==96 and len(results)==1152 and len(d['older'])==1536
    assert all(p[1]<q[0] for p,q in zip(sorted(clocks),sorted(clocks)[1:]))
    distinct=[]
    for i in range(6):
        seen=defaultdict(set)
        for packet in packets:seen[packet[i]].add(packet[-1])
        assert all(len(v)==1 for v in seen.values())
        distinct.append(len(seen))
    older=[row for row in d['older'] if row[-2]!=row[-1]]
    assert len(older)==1
    assert mix==Counter({(0,12):32,(12,0):34,(3,9):13,(6,6):9,(9,3):8})
    assert (mandatory,optimum,react,arms,ends)==(360,117,4608,576,768)
    assert upgraded==[('N25_light_24','zero','0')]
    numbers={key:[v[x] for x in ('richtig','offen','falsch')] for key,v in counts.items()}
    assert numbers=={'blind_alt':[780,372,0],'neutral_alt':[993,84,75],'mit_Wort_alt':[1116,36,0],'blind_neu':[792,360,0]}
    assert mingap>Q('1.13e-9') and minabs>Q('5.65165e-10') and maxabs<Q('3.00426e-5')
    assert distinct==[64,64,96,96,96,96]
    info=dict(Reihenfolge=['richtig','offen','falsch'],Auswertung=numbers,Gruppen_Null_Eins={str(k):v for k,v in sorted(mix.items())},
        Enthaltungen_min=mandatory,Fehler_min_ohne_Enthaltung=optimum,Reaktionen=react,Armpaare=arms,Endpaare=ends,
        Zusatzentscheidungen_Gruppe=upgraded,Einzelwerte_ohne_Bit=distinct,Altserie_Wechsel=older)
    def csvfile(header,records):
        mem=io.StringIO()
        writer=csv.writer(mem,lineterminator='\n')
        writer.writerow(header.split())
        writer.writerows(records)
        return mem.getvalue().encode()
    return {'Bilanz.json':(json.dumps(info,ensure_ascii=False,indent=2)+'\n').encode(),
      'Gruppen.csv':csvfile('Fall Start N0 N1 W1152 W1920 W2176 W2944 blind_alt blind_neu Anzeige',table),
      'Entscheide.csv':csvfile('Fall Start Wort Endschritt W blind_alt neutral_alt mit_Wort_alt blind_neu',results)}
