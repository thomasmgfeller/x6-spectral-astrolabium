# SPDX-License-Identifier: Apache-2.0
"""Erstellt oder verifiziert die eigenständige HTML-Auswertung."""
import json,sys,html
from pathlib import Path
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
from bilanz import read,series,summary
def details(t):
    rr=[]
    for section in t.split('\n## ')[1:]:
        title,body=section.split('\n',1)
        blocks=[]
        for p in body.strip('\n').split('\n\n'):
            if p.startswith('    '):
                blocks.append('<pre>'+html.escape('\n'.join(s.strip() for s in p.splitlines()))+'</pre>')
            else:blocks.append('<p>'+html.escape(p)+'</p>')
        rr.append('<details><summary>'+html.escape(title)+'</summary>'+''.join(blocks)+'</details>')
    assert len(rr)==8
    return ''.join(rr)
def fmt(z):
    # In Einheiten von 0,00001 Prozentpunkten nach aussen runden.
    return [z[0]//10**17,-(-z[1]//10**17)]
def main():
    x=read('Reihen');a=read('Anschluss');z=summary()
    assert z==read('Bilanz')
    data={};links=[];switch=[]
    names=['Grundfälle','Bisheriger Transfer','Neue Prüfung']
    default='114 | 61/16 | 1/80'
    for group,label in zip(['Basis','Transfer','Neu'],names,strict=True):
        links.append('<optgroup label="'+label+'">')
        for key in sorted(x,key=lambda v:(len(v.split(' | ')[0]),v)):
            row=x[key]
            if row['Gruppe']!=group:continue
            label=key.replace(' | ',' · ').replace('_',' · ')
            chosen=' selected' if key==default else ''
            links.append('<option value="'+key+'"'+chosen+'>'+label+'</option>')
            if a[key]['Wechsel']:
                switch.append([fmt(w['Anzeige'])for w in a[key]['Wechsel']])
            obj={}
            for e in ('16384','32768','65536','131072'):
                seq=series(x,a,key,e)[1:]
                obj[e]=[[fmt(k['Anzeige']),fmt(k['Fest'])]for k in seq]
            data[key]=obj
        links.append('</optgroup>')
    assert len(data)==39 and len(switch)==2
    text=(D/'Vorlage.html').read_text()
    for name,value in [('AUSWAHL',''.join(links)),('DATEN',json.dumps(data,separators=(',',':'))),('WECHSEL',json.dumps(switch,separators=(',',':'))),('FORMELN',details((D/'Nachweis.md').read_text()))]:
        assert text.count('@@'+name+'@@')==1
        text=text.replace('@@'+name+'@@',value)
    file=D/'X6_Radbilanz.html'
    if '--generate' in sys.argv:file.write_bytes(text.encode())
    else:assert file.read_bytes()==text.encode()
    print('PASS Offlinebericht, 39 Präparationen, 4 Einstellungen, 2 Eichungen und 30 Wechsel')
if __name__=='__main__':main()
