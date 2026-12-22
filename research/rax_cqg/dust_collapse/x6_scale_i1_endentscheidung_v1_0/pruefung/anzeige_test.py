# SPDX-License-Identifier: Apache-2.0
"""Zusatztest der I1.8-Anzeige. Node.js prüft das Programm, ohne einen Browser zu starten."""
from html.parser import HTMLParser
from fractions import Fraction as Q
from pathlib import Path
import re
import sys
import json
import subprocess

sys.path.insert(0,str(Path(__file__).resolve().parent))
from ansicht import HTML, ROOT, seite, daten


class Tags(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = {}
        self.stack = []
    def handle_starttag(self,tag,attrs):
        a = dict(attrs)
        if 'id' in a:
            assert a['id'] not in self.ids,a['id']
            self.ids[a['id']]=a
        if tag not in ('meta','br'):
            self.stack.append(tag)
    def handle_endtag(self,tag):
        assert self.stack.pop()==tag,tag


s=HTML.read_text(encoding='utf-8')
assert s==seite() and not re.search(r'\b(?:src|href)\s*=|\bfetch\s*\(|XMLHttpRequest|@import|url\(',s,re.I)
tags=Tags()
tags.feed(s)
tags.close()
assert not tags.stack
for x in tags.ids.values():
    for a in ('aria-labelledby','for'):
        assert a not in x or x[a] in tags.ids
data=s.split('id="daten">')[1].split('</script>')[0]
assert json.loads(data)==daten()
code=s.split('<script>')[1].split('</script>')[0]
before=r"""
const check=require('node:assert/strict');
const nodes={};
for(const [id,a] of Object.entries(@@IDS@@)){
  nodes[id]={...a,innerHTML:'',textContent:'',className:'',setAttribute(k,v){this[k]=v}};
}
nodes.daten.textContent=JSON.stringify(@@DATA@@);
const document={getElementById:id=>nodes[id]};
""".replace('@@IDS@@',json.dumps(tags.ids)).replace('@@DATA@@',data)

after=r"""
function snapshot(){
  return [n,mode,k,test,pair,get('result').textContent,get('reason').textContent,
          get('plot').innerHTML,get('rows').innerHTML,get('context').innerHTML,
          get('params').innerHTML,get('readout').innerHTML,get('guide').textContent];
}
const init=snapshot();
check.deepEqual(init.slice(0,6),[26,'L',0,'weights',12,'Beides ist möglich']);
check.equal((get('point').innerHTML.match(/<option /g)||[]).length,28);
for(const nn of [25,26])for(const m of 'LBU')for(const filter of tests)for(const p of [12,24]){
  get('n'+nn).onclick();get(m).onclick();get(filter).onclick();get('pair'+p).onclick();
  for(let q=0;q<28;q++){
    get('point').value=''+q;get('point').onchange();
    const snap=snapshot();
    check(get('lesen').textContent.endsWith(nn===26?'→  +1':'→  −1'));
    check(get('vorhersage').textContent.includes(nn===26?'muss 13':'keiner der Ausgänge'));
    check.deepEqual(snap.slice(0,5),[nn,m,q,filter,p]);
    check(!/NaN|undefined|Infinity/.test(JSON.stringify(snap)));
    check.equal(get('prev').disabled,q===0);
    check.equal(get('next').disabled,q===27);
    for(const id of tests)check.equal(get(id)['aria-pressed'],String(id===filter));
    for(const id of [25,26])check.equal(get('n'+id)['aria-pressed'],String(id===nn));
    for(const id of [12,24])check.equal(get('pair'+id)['aria-pressed'],String(id===p));
    for(const id of 'LBU')check.equal(get(id)['aria-pressed'],String(id===m));
    const chosen=[...snap[8].matchAll(/class="badge (\w+)"/g)].map(o=>o[1]);
    const linked=[...snap[8].matchAll(/13 dabei\? <\/small>(Ja|Nein)/g)].map(o=>o[1]==='Ja');
    const parents=[...snap[8].matchAll(/Eltern <\/small>([\d, ]+)<\/span>/g)].map(o=>o[1]);
    const bars=[...snap[7].matchAll(/class="bar \w" style="left:([\d.]+)%;width:([\d.]+)%;/g)].map(o=>[+o[1],+o[2]]);
    const zero=+snap[7].match(/class="marker" style="left:([\d.]+)%/)[1];
    console.log(JSON.stringify([...snap.slice(0,6),chosen,linked,parents,bars,zero,get('jump').hidden,
              get('zoneLabel').hidden,get('zoneText').textContent,snap[9],snap[10]]));
    get('next').onclick();check.equal(k,Math.min(27,q+1));if(q<27)get('prev').onclick();
    check.deepEqual(snapshot(),snap);
    if(!get('jump').hidden){
      get('jump').onclick();
      check(get('jump').hidden);
      check.equal(k,nn===25?23:0);check.equal(mode,nn===25?'U':'L');check.equal(pair,24);
      get(m).onclick();get('pair'+p).onclick();
    }
  }
}
get('reset').onclick();check.deepEqual(snapshot(),init);
"""
run=subprocess.run(['node','-'],input=(before+code+after).encode(),stdout=subprocess.PIPE,check=True)
rows=json.loads((ROOT/'ref'/'Transfer.json').read_bytes())
ref={(r['N'],r['m'],r['k'],r['j']):r for r in rows}
seen=set()
for line in run.stdout.decode().splitlines():
    n,m,k,criterion,p,title,states,connected,parents,bars,zero,jump,hidden,label,context,params=json.loads(line)
    seen.add((n,m,k,criterion,p))
    assert connected==[n==26,False,False,True]
    base='23' if n==25 else '23, 24'
    assert parents==[base if n==25 else '11, 13, 23, 24',base,'11, '+base,'13, '+base]
    entries=[ref[n,m,k,j] for j in range(1,5)]
    def matches(r):
        if not r['ok']:return 'off'
        if criterion=='station':return 'yes'
        if criterion=='weights':
            return 'yes' if abs(Q(r['dx']))<Q('2.2') and abs(Q(r['dy']))<Q('.053') else 'miss'
        return 'yes' if r['j']==1 or n==25 and r['j']==2 else 'miss'
    assert states==[matches(r) for r in entries]
    values={c for c,status in zip(connected,states) if status=='yes'}
    assert title==('Beides ist möglich' if len(values)==2 else '13 gehört dazu' if values=={True} else '13 bleibt ausserhalb')
    assert context.endswith('<b>'+', '.join('D'+str(j+1)for j in range(4)if states[j]=='yes')+'</b></span>')
    for key in ('D','a','W'):
        assert key+' <b>'+entries[0][key].replace('-', '−').replace('.',',')+'</b>' in params
    assert jump==entries[-1]['ok']
    pair=[entries[0],entries[1]] if p==12 else [entries[1],entries[3]]
    assert hidden!=pair[-1]['ok']
    assert len(bars)==1+int(pair[-1]['ok'])
    if not hidden:
        dist=abs(Q(pair[0]['dx'])-Q(pair[-1]['dx']))
        assert label==('Lücke' if dist>Q('4.4') else 'Überlappung')
    for (left,width),r in zip(bars,pair):
        assert 0<left<left+width<100 and 0<zero<100
        assert abs((left+width/2-zero)*4.4/width-float(r['dx']))<1e-10
        assert (left<zero<left+width)==(abs(Q(r['dx']))<Q('2.2'))
assert len(seen)==1344
print('PASS I1.8 | 1344 Ansichten, 672 Rasterfälle, Auswahl, Endverknüpfung und Toleranzintervalle.')
