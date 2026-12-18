# SPDX-License-Identifier: Apache-2.0
"""Bericht deterministisch aus den zertifizierten Tabellen erzeugen."""
from pathlib import Path
import json,html,sys
r=Path(__file__).resolve().parent
read=lambda k:json.loads((r/'daten'/(k+'.json')).read_bytes())
data=read('Verlaeufe')
limits=read('Schranken')
extra=read('Randwechsel')
cases=data['Faelle']
def mid(z):return sum(z)/2e24
def fmt(v,d=3):return f'{v:.{d}f}'.replace('.',',').replace('-','−')
def upper(z):return -(-z[1]//10**19)/1000
def rangefmt(z):return '['+fmt(z[0]//10**19/1000)+' bis '+fmt(upper(z))+']'
def section(label,s):
    return '<details><summary>'+html.escape(label)+'</summary>'+s+'</details>'
proof='';title=None;content=''
for block in (r/'Nachweis.md').read_text().strip().split('\n\n'):
    if block.startswith('# '):continue
    if block.startswith('## '):
        if title:proof+=section(title,content)
        title=block[3:];content=''
    elif block.startswith('    '):
        content+='<pre>'+html.escape('\n'.join(v.strip()for v in block.splitlines()))+'</pre>'
    else:content+='<p>'+html.escape(block)+'</p>'
proof+=section(title,content)
chart='<div class="barrow bhd"><span>Endkraft</span><div class="tick"><b>2 %</b></div><span>Fehler</span></div>'
for label,u,v in [('Lokal · A und B',cases['A']['Wuerfel']['relativ'],cases['B']['Wuerfel']['relativ'])]+[
    ('Stationär vorbereitet · N'+tag[:2],cases[tag]['Wuerfel']['relativ'],s['Test']['aus']['Test']['***']['Fehler'])for tag,s in extra.items()]:
    assert 0<u[0]<=u[1]<2*10**22 and 331*10**20<v[0]<=v[1]<4*10**22
    chart+='<div class="top"><strong>'+label+'</strong></div>'
    for tag,z in [('an',u),('aus',v)]:
        color=' out'if tag=='aus'else ''
        chart+=f'<div class="barrow{color}"><span>{tag}</span><div class="track"><i style="width:{upper(z)*25:.5f}%"></i></div><b>{fmt(upper(z))} %</b></div>'
bars=''
for key in 'AB':
    p=cases[key]['Punkte']['000']
    T,R,S=[mid(p[k][2]) for k in 'TRS']
    bars+=f'<div class="line"><strong>Fall {key} · {fmt(S,6)}</strong><span>{fmt(T,6)} + {fmt(R,6)}</span></div>'
    bars+=f'<div class="dur" aria-hidden="true"><i style="width:{T*225:.6f}%"></i><em style="width:{R*225:.6f}%"></em></div>'
keys=['000']+sorted(set(cases['A']['Punkte'])-{'000'})
options=''.join('<option value="'+k+'">'+('Nulllast'if k=='000'else '  '.join(k.replace('-','−')))+'</option>'for k in keys)
rows=''; client={'rate':mid(data['Altgang']),'cases':{}}
for key in ['A','B','C','D','25_2048','26_2048']:
    s=cases[key];w=s['Wuerfel'];label=key if len(key)==1 else 'N'+key[:2]
    rows+=f'<tr><th scope="row">{label}</th><td>{rangefmt(w["relativ"])}</td><td>{rangefmt(w["fest"])}</td></tr>'
    points={}
    assert set(keys)==set(s['Punkte'])
    for k,p in s['Punkte'].items():
        vals={q.lower()+str(i):mid(p[q][i-8])for q in 'STR'for i in (9,10)}
        points[k]=dict(g=mid(p['Gang']),rel=mid(p['relativ']),fixed=mid(p['fest']),d9=mid(p['d9']),d10=mid(p['d10']),**vals)
    client['cases'][key]=dict(u=mid(s['U']),end=mid(s['B']),points=points)
bounds=''
for label,v in [('A und B',limits['Paar']),('N25 an / aus',extra['25_2048']),('N26 an / aus',extra['26_2048']),
                ('Alle sechs · Eichung an 9',limits['Verlauf']),('A bis D · Gang frei',limits['VierLokal']),
                ('Alle sechs · Gang frei',limits['Gemeinsam'])]:
    bounds+=f'<tr><th scope="row">{label}</th><td>{fmt(100*mid(v["Untergrenze"]))} %</td><td>{fmt(100*mid(v["Obergrenze"]))} %</td></tr>'
out=(r/'Vorlage.html').read_text()
for k,v in dict(PROOF=proof,GRAPH=chart,BARS=bars,LOAD=options,RESULTS=rows,LIMITS=bounds,DATA=json.dumps(client,separators=(',',':'))).items():
    assert out.count('@@'+k+'@@')==1
    out=out.replace('@@'+k+'@@',v)
assert '@@'not in out and len(keys)==9
dest=r/'X6_Eingangsregel.html'
if '--generate'in sys.argv:dest.write_bytes(out.encode())
else:assert dest.read_bytes()==out.encode()
print('PASS Offline-Bericht mit 54 Lastfolgen und 2 Gängen')
