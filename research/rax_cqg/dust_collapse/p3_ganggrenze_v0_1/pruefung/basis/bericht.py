# SPDX-License-Identifier: Apache-2.0
"""Zählung der vollständigen Folgen und Offlineansicht."""
import json,html,sys
from pathlib import Path
D=Path(__file__).resolve().parent
def read(name):return json.loads((D/'daten'/(name+'.json')).read_bytes())
def encode(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'))
def store(path,s):
    if '--generate' in sys.argv:path.write_bytes(s.encode())
    else:assert path.read_bytes()==s.encode(),str(path)
def details(text):
    acc=[]
    for chapter in text.split('\n## ')[1:]:
        heading,body=chapter.split('\n',1)
        blocks=[]
        for par in body.strip().split('\n\n'):
            if par.startswith('    '):blocks.append('<pre>'+html.escape('\n'.join(w.strip()for w in par.splitlines()))+'</pre>')
            else:blocks.append('<p>'+html.escape(par)+'</p>')
        acc.append('<details><summary>'+html.escape(heading)+'</summary>'+''.join(blocks)+'</details>')
    assert len(acc)==7
    return ''.join(acc)
limit=2*10**22
def status(u):
    if any(x>limit or y< -limit for x,y in u):return 'Ausserhalb'
    if any(x< -limit or y>limit for x,y in u):return 'Offen'
    return 'ImBand'
def group(t):return 'Zusatz' if t.startswith(('102 |','110 |'))else 'Bekannt'
def calc(rows):
    ret=[]
    for i in range(31):
        vals={k:[a['Anzeige']for a in v[2:3+i]]for k,v in rows.items()}
        verdicts=[status(a)for a in vals.values()]
        assert all(z[0]>0 for vv in vals.values()for z in vv)
        top,t=max((v[1],k)for k,vv in vals.items()for v in vv)
        ret.append(dict(Ort=next(iter(rows.values()))[i+2]['Ort'],Anzahl=len(rows),Obergrenze=top,Fall=t,
                        **{name:verdicts.count(name)for name in ('ImBand','Offen','Ausserhalb')}))
    return ret
def scaled(v):return [v[0]//10**16,-(-v[1]//10**16)]
def display(item):return html.escape(item.replace('_',' · '))
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions müssen aktiv sein.')
    v=read('Vergleich')
    switches=read('Zeitpunkt')
    keys=['Regel-32768','Fest-32768','Regel-65536','Fest-65536']
    cases=sorted(v,key=lambda t:(group(t),t))
    assert len(cases)==51 and sum(group(t)=='Bekannt'for t in cases)==39
    table={}
    for key in keys:
        rows={t:s[key]['Kontakte']for t,s in v.items()}
        assert all(len(seq)==33 and all(x['Positiv']and x['C'][0]>28*10**17 and x['Mitte'][0]>485*10**20 and min(x['A'][0],x['B'][0])-x['Aktiv'][1]>499*10**20 for x in seq[1:])for seq in rows.values())
        table[key]={g:calc({t:s for t,s in rows.items() if g=='Alle'or group(t)==g})for g in ('Alle','Bekannt','Zusatz')}
        if key.startswith('Regel'):
            for t,seq in rows.items():
                changes=[i-2 for i in range(1,33)if seq[i]['N']!=seq[i-1]['N']]
                assert changes in ([13,19,24],[13,19,25])
                assert seq[-1]['N']==1024
    for k,u24,u30 in zip(keys,[42,43,51,51],[26,26,51,51],strict=True):
        q=table[k]['Alle']
        assert q[24]['ImBand']==u24 and q[-1]['ImBand']==u30 and q[21]['ImBand']==51
    assert [switches[s]['Spaetester'] for s in ('24','30')]==[18,7]
    assert table[keys[0]]['Bekannt'][24]['ImBand']==34
    store(D/'daten/Bilanz.json',encode(table)+'\n')
    p=cases.index('110 | 63/16 | 1/64')
    options=''.join(f'<option value="{i}"'+(' selected' if i==p else '')+'>'+display(t)+' · '+group(t)+'</option>' for i,t in enumerate(cases))
    data=[[[[x['N'],*scaled(x['Anzeige']),x['Status']]for x in v[t][k]['Kontakte'][2:]]for k in keys]for t in cases]
    action={goal:[[b['ImBand'],b['Offen'],b['Ausserhalb'],scaled(b['Maximum'])[1]]for b in row['Vergleich']] for goal,row in switches.items()}
    out=(D/'Vorlage.html').read_text()
    for label,value in [('FAELLE',options),('MESSUNGEN',encode(data)),('WECHSEL',encode(action)),('TEXT',details((D/'Nachweis.md').read_text()))]:
        assert out.count('@@'+label+'@@')==1
        out=out.replace('@@'+label+'@@',value)
    store(D/'X6_Winkelregel.html',out)
    print('PASS Bilanz, Einzelanzeigen und Bericht')
