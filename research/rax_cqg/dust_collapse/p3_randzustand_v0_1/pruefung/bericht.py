# SPDX-License-Identifier: Apache-2.0
"""Eigenständiger HTML-Bericht aus den Intervallergebnissen."""
from pathlib import Path
import json,html,sys
r=Path(__file__).resolve().parent
read=lambda k:json.loads((r/'daten'/(k+'.json')).read_bytes())
def mid(z):return sum(z)/2e24
def fmt(v,d=3):return f'{v:.{d}f}'.replace('.',',').replace('-','−')
def upper(z):return -(-z[1]//10**19)/1000
def scope(z,d=3):
    unit=10**(22-d)
    return fmt((z[0]//unit)/(10**d),d)+' bis '+fmt(-(-z[1]//unit)/(10**d),d)+' %'
def section(label,s):
    return '<details><summary>'+html.escape(label)+'</summary>'+s+'</details>'
proof='';title=None;content=''
for block in (r/'Nachweis.md').read_text().strip().split('\n\n'):
    if block.startswith('# '):continue
    if block.startswith('## '):
        if title:proof+=section(title,content)
        title=block[3:];content=''
    elif block.startswith('    '):
        content+='<pre>'+html.escape('\n'.join(v[4:]for v in block.splitlines()))+'</pre>'
    else:content+='<p>'+html.escape(block)+'</p>'
proof+=section(title,content)
data=read('Nachfolger')
long=read('Reichweite')
labels={'Z':'Z','P':'P','W2047':'W2047','W2049':'W2049','N25':'N25','N26':'N26'}
desc={'Z':'W = 2048 · κ = 106 · H = 424 · U₇ = 0','P':'W = 2048 · κ = 106 · H = 424 · U₇ = −0,034',
      'W2047':'W = 2047 · κ = 104 · H = 416 · U₇ = −1/32','W2049':'W = 2049 · κ = 108 · H = 432 · U₇ = −1/32',
      'N25':'N25 · W = 2048 · stationäre Frühwerte aus #561','N26':'N26 · W = 2048 · stationäre Frühwerte aus #561'}
for k in (96,106,116):
    for m in ('15/4','4','17/4'):
        tag=str(k)+'_'+m
        labels[tag]=f'{k} · {m}'
        desc[tag]=f'W = 2050 · κ = {k} · H/κ = {m} · U₇ = −1/32'
modes={'1_I':'H · I⋆','2_I':'2H · I⋆','4_I':'4H · I⋆','4_0':'4H · I = 0','0_I':'frei · I⋆','0_0':'frei · I = 0'}
assert len(data)==90 and set(labels)==set(long)==set(desc)
def ok(z):
    a,b=z; assert 0<a<=b
    assert b<=2*10**22 or a>2*10**22
    return b<=2*10**22
def hull(vals):return min(z[0]for z in vals),max(z[1]for z in vals)
def graph(tags):
    result='<div class="barrow bhd"><span>Ort</span><div class="tick"><b>2 %</b></div><span>Fehler</span><span>Im Band</span></div>'
    for j in range(8):
        samples=[long[t][j-1]['Fehler'] if j else data[t+'_0_0']['Fehler10'] for t in tags]
        name='10' if not j else 'X'+'₀₁₂₃₄₅₆₇'[j]
        count=sum(map(ok,samples))
        if len(tags)==15:assert count==(14 if j==7 else 15)
        width=upper(hull(samples))
        assert 0<width<2.2
        status=f'{count}/{len(tags)}' if len(tags)>1 else ('ja'if count else 'nein')
        cls='barrow' if count==len(tags) else 'barrow out'
        result+=f'<div class="{cls}"><span>{name}</span><div class="track" aria-hidden="true"><i style="width:{width*100/2.2:.5f}%"></i></div><b>{fmt(width)} %</b><span>{status}</span></div>'
    return result
def opts(v):return ''.join(f'<option value="{tag}">{label}</option>' for tag,label in v.items())
counts={'1_I':(0,0),'2_I':(12,0),'4_I':(15,0),'4_0':(15,0),'0_I':(0,0),'0_0':(15,15)}
results=''
for opt,label in modes.items():
    group=[data[t+'_'+opt] for t in labels]
    style=' class="highlight"' if opt=='0_0'else ''
    results+=f'<tr{style}><th scope="row">{label}</th>'
    for fld,expected in zip(('Fehler10','FehlerX'),counts[opt],strict=True):
        values=[q[fld]for q in group]
        assert sum(map(ok,values))==expected
        results+=f'<td>{scope(hull(values))}</td>'
    results+='</tr>'
assert [k for k,v in read('Start').items() if max(map(abs,v['Bereich']['relativ']))<2*10**22]==['W2047_null_1']
assert not any(ok(v['Bereich']['relativ']) for k,v in read('Anker').items() if '_U8_'not in k)
assert 20058*10**18<long['Z'][6]['Fehler'][0]<=long['Z'][6]['Fehler'][1]<20110*10**18
assert min(v[-1][0]for v in read('Zeigergrenze')['Einzeln'].values())>1685*10**22
assert all(v[-1]['Sperre'] and v[-1]['Reserve'][0]>58*10**24 for v in long.values())
client={};table=''
for t,label in labels.items():
    runs={}
    values=long[t]
    table+=f'<tr><th scope="row">{label}</th><td>{scope(values[5]["Fehler"],4)}</td><td>{scope(values[6]["Fehler"],4)}</td></tr>'
    for opt,device in modes.items():
        s=data[t+'_'+opt];txt=''
        e1,e2=ok(s['Fehler10']),ok(s['FehlerX'])
        assert e1 or not e2
        title='Beide Kontakte im Band'if e2 else ('Nur 10 im Band' if e1 else 'Beide Kontakte ausserhalb')
        outcome='10 mit '+scope(s['Fehler10'],4)+' · X₁ mit '+scope(s['FehlerX'],4)
        for i,(n,val)in enumerate([('9','Eichung'),('10',scope(s['Fehler10'])),('X₁',scope(s['FehlerX']))],1):
            txt+=f'<tr><th scope="row">{n}</th><td>{fmt(mid(s["T"][i]),5)}</td><td>{fmt(mid(s["R"][i]),5)}</td><td>{val}</td></tr>'
        note='Gang an 9 ≈ '+fmt(mid(s['Gang']),5)+' · Kraft an 10 ≈ '+fmt(mid(s['Feld'][2]['B']),5)+' · Kraft an X₁ ≈ '+fmt(mid(s['Feld'][3]['B']),5)
        runs[opt]=dict(titel=title,befund=outcome,rows=txt,info=note,ok=e2)
    client[t]=dict(text=desc[t],label=label,runs=runs,chart=graph([t]))
out=(r/'Vorlage.html').read_text()
for k,v in dict(PROOF=proof,GRAPH=graph(list(labels)),CASES=opts(labels),DEVICES=opts(modes),RESULTS=results,LONG=table,DATA=json.dumps(client,ensure_ascii=False,separators=(',',':'))).items():
    assert out.count('@@'+k+'@@')==1
    out=out.replace('@@'+k+'@@',v)
assert '@@'not in out
dest=r/'X6_Randzustand.html'
if '--generate'in sys.argv:dest.write_bytes(out.encode())
else:assert dest.read_bytes()==out.encode()
print('PASS Offline-Bericht, 90 Vergleiche, 15 Ketten, 10 Nachweisabschnitte')
