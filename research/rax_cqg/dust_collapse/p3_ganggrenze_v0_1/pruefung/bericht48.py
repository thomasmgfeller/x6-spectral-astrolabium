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
    assert len(acc)==8
    return ''.join(acc)
sys.path.insert(0,str(D))
from bilanz48 import tags,methods,intervals,pairs,evaluate
def small(x):return [x[0]//10**17,-(-x[1]//10**17)]
def item(t):
    vals=[[small(s) for s in intervals(t,k)]for k in methods]
    couple=[[str(x['Minus'][0]//10**12),str(x['Plus'][0]//10**12),x['Raster']]for x in pairs[t]]
    return [vals,couple]
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions müssen aktiv sein.')
    result=evaluate()
    assert result==read('Bilanz')
    htmlsource=(D/'Vorlage.html').read_text()
    choices=''.join(f'<option value="{i}"'+(' selected'if t=='P' else '')+'>'+html.escape(t.replace('_',' · '))+'</option>'for i,t in enumerate(tags))
    rows=[[[v.get(k,0)for k in ('Bestanden','Offen','Ausserhalb','Gesperrt')]for v in result['Verfahren'][m]['Alle']]for m in methods]
    resolution=[[v[k]for k in ('Gleich','Getrennt')]for v in result['Raster']]
    for label,value in [('CASES',choices),('EINZEL',choices),('VALUES',encode(list(map(item,tags)))),('TABLE',encode(rows)),('GRID',encode(resolution)),('METHOD',details((D/'Nachweis.md').read_text()))]:
        assert htmlsource.count('@@'+label+'@@')==1
        htmlsource=htmlsource.replace('@@'+label+'@@',value)
    store(D/'X6_Ganggrenze.html',htmlsource)
    print('PASS eigenständiger HTML-Bericht')
