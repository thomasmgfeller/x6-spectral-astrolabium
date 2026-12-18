# SPDX-License-Identifier: Apache-2.0
"""Interaktiven Offline-Bericht aus den Ergebnissen erzeugen und Kernaussagen prüfen."""
from pathlib import Path
import sys,html,json
root=Path(__file__).resolve().parent
def load(s):return json.loads((root/'daten'/(s+'.json')).read_bytes())
def proof():
    out='';opened=False
    for b in (root/'Nachweis.md').read_text().strip().split('\n\n'):
        if b.startswith('# '):continue
        if b.startswith('## '):
            if opened:out+='</details>'
            out+='<details><summary>'+html.escape(b[3:])+'</summary>'
            opened=True
        elif b.startswith('    '):
            out+='<pre>'+html.escape('\n'.join(line[4:]for line in b.splitlines()))+'</pre>'
        else:out+='<p>'+html.escape(b)+'</p>'
    return out+'</details>'
def fmt(v):return f'{v:.4f}'.replace('.',',')
def bounds(z):return [z[0]//10**18/10000,-(-z[1]//10**18)/10000]
def msg(z):return ' bis '.join(map(fmt,bounds(z)))+' %'
def state(z):
    return 0 if max(map(abs,z))<=2*10**22 else (1 if z[0]>2*10**22 or z[1]<-2*10**22 else 2)
def tag(j):return '10'if j==0 else 'X'+str(j).translate(str.maketrans('0123456789','₀₁₂₃₄₅₆₇₈₉'))
def table(rows,marks=()):
    out=''
    for j,row in enumerate(rows):
        cl=' class="highlight"' if j in marks else ''
        out+=f'<tr{cl}><th scope="row">'+row[0]+'</th>'+''.join('<td>'+s+'</td>'for s in row[1:])+'</tr>'
    return out
labels=dict(Z='Z',P='P',W2047='W2047',W2049='W2049',N25='N25',N26='N26')
desc={'Z':'W = 2048 · κ = 106 · H = 424 · U₇ = 0','P':'W = 2048 · κ = 106 · H = 424 · U₇ = −0,034',
      'W2047':'W = 2047 · κ = 104 · H = 416 · U₇ = −1/32','W2049':'W = 2049 · κ = 108 · H = 432 · U₇ = −1/32',
      'N25':'N25 · stationäre Frühwerte bei W = 2048','N26':'N26 · stationäre Frühwerte bei W = 2048'}
for k in (96,106,116):
    for m in ['15/4','4','17/4']:
        code=str(k)+'_'+m.replace('/','-')
        labels[code]=f'{k} · {m}'
        desc[code]=f'W = 2050 · κ = {k} · H/κ = {m} · U₇ = −1/32'
old={t:load('Zeit_'+t)['Reihen']for t in labels}
points={t:load('Signale_'+t)for t in labels}
rows={k:v['128_16384']for k,v in old.items()}
for i,(name,item)in enumerate(sorted(load('Transfer').items()),1):
    key=f'T{i:02d}'
    k,m,u=name.split(' | ')
    labels[key]=f'{k} · {m} · {u}'.replace('-','−')
    desc[key]=f'Zusatzfall {i} · W = 2046 · κ = {k} · H/κ = {m} · U₇ = {u}'.replace('-','−')
    rows[key]=item['Reihe']
assert len(rows)==27 and labels['T09']=='112 · 31/8 · 1/100'
def prefix(row,key='Anzeige'):
    for j,x in enumerate(row['Test']):
        if key not in x or state(x[key]):return j-1
    return len(row['Test'])-1
def upper(row,j):return bounds(row['Test'][j]['Anzeige'])[1]
def counter(j,keys,field='Anzeige'):return sum(prefix(rows[k],field)>=j for k in keys)
oldkeys=list(old);newkeys=list(rows)[15:]
assert all('Sperre'not in row and row['Offen'] is None and len(row['Test'])==18 for row in rows.values())
assert all(row['Reserve'][0]>58*10**24 for row in rows.values())
assert all(x['Anzeige'][0]>0 and state(x['Anzeige'])!=2 for row in rows.values()for x in row['Test'])
assert [counter(i,oldkeys)for i in range(12,18)]==[15,15,15,14,14,14]
assert [counter(i,newkeys)for i in range(12,18)]==[12,10,6,4,4,3]
assert [prefix(rows[t])for t in ('Z','P','T09','T12')]==[14,17,12,12]
assert [counter(14,newkeys[i::3])for i in range(3)]==[4,2,0]
assert min(prefix(row,'Altanzeige')for row in rows.values())==12
assert min(prefix(old[k]['128_16384'],'Altanzeige')for k in old)==14
assert max(upper(row,i)for row in rows.values()for i in range(13))==1.9893
assert max(upper(rows[k],i)for k in old for i in range(15))==1.9949
hits=''
for j in range(12,18):
    count=counter(j,rows)
    marks=''
    for ix,(t,row)in enumerate(rows.items()):
        if ix==15:marks+='<i class="gap"></i>'
        cls='no'if prefix(row)<j else ('new'if ix>=15 else 'old')
        marks+=f'<i class="{cls}"></i>'
    hits+=f'<div class="hitrow"><strong>{tag(j)}</strong><div aria-hidden="true" class="strip">{marks}</div><b>{count}/27</b></div>'
s=load('Schranken')['Impulswechsel']
assert state(s['8192']['Anzeige'])==1 and state(s['16384']['Anzeige'])==0
local=table([('wie bisher',msg(s['8192']['Anzeige']),'nein'),('halbiert',msg(s['16384']['Anzeige']),'ja')],[1])
group=lambda n,e:[seq[f'{n}_{e}']for seq in old.values()]
def shared(n,e):return min(prefix(q)for q in group(n,e))
def failure(n,e,j):
    assert shared(n,e)==j
    sg=[q.get('Sperre')for q in group(n,e)]
    if all(sg) and len(group(n,e)[0]['Test'])==j+1:
        assert all(z['Ort']=='X'+str(j+1)for z in sg)
        return 'Zeiger bei '+tag(j+1)
    assert all(len(x['Test'])>j+1 for x in group(n,e))and any(state(x['Test'][j+1]['Anzeige'])==1 for x in group(n,e))
    return 'Zeit bei '+tag(j+1)
brief=[]
for n,e,a,b,j in [(32,8192,'wie bisher','wie bisher',6),(64,8192,'½','wie bisher',6),(32,16384,'wie bisher','½',7),(64,16384,'½','½',12),(128,16384,'¼','½',14)]:
    brief.append((a,b,tag(j),failure(n,e,j)))
allm=[];loss=0
for e,n in sorted(tuple(map(int,s.split('_')[::-1]))for s in old['Z']):
    j=shared(n,e)
    failed=[s[f'{n}_{e}']['Abbruch']for s in points.values()if s[f'{n}_{e}']['Abbruch']]
    if e==32768:
        assert all(q['Grund']=='Rad'for q in failed)
        assert all(q['Offen']=={'Ort':'X1','Grund':'Rad'}for q in group(n,e))
        loss+=len(failed)
    allm.append((str(n),str(e),'–' if j<0 else tag(j),f'{15-len(failed)}/15'))
assert loss==57 and len(allm)==18
outcomes=[];options='';data={}
for i,(t,row)in enumerate(rows.items()):
    if i==0:options+='<optgroup label="Bisherige 15 Fälle">'
    if i==15:options+='</optgroup><optgroup label="Zwölf zusätzliche Fälle">'
    options+=f'<option value="{t}">{labels[t]}</option>'
    series=[]
    for target,real in [('Anzeige','Direkt'),('Altanzeige','Alt')]:
        assert all(max(bounds(x[target]))<2.25 for x in row['Test'])
        series.append([bounds(x[target])+[state(x[target])]+bounds(x[real])for x in row['Test']])
    data[t]={'info':desc[t],'s':series}
    values=[]
    for j in (12,13,14,17):
        value=fmt(upper(row,j))
        if state(row['Test'][j]['Anzeige']):value='<strong class="badcell">'+value+'</strong>'
        values.append(value)
    outcomes.append((labels[t],*values))
options+='</optgroup>'
htmltext=(root/'Vorlage.html').read_text()
for k,v in dict(PROOF=proof(),LOCAL=local,HITS=hits,MAIN=table(brief,[4]),SETTINGS=table(allm),LONG=table(outcomes),
                CASES=options,DATA=json.dumps(data,separators=(',',':'),ensure_ascii=False)).items():
    assert htmltext.count('@@'+k+'@@')==1
    htmltext=htmltext.replace('@@'+k+'@@',v)
assert '@@'not in htmltext
dest=root/'X6_Messimpuls.html'
if '--generate'in sys.argv:dest.write_bytes(htmltext.encode())
else:assert htmltext.encode()==dest.read_bytes()
print('PASS 27 Fälle, 18 Einstellungen, Lesergrenzen und Offline-Bericht')
