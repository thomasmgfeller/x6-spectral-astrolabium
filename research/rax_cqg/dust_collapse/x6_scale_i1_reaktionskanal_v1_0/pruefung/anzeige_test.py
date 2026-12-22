# SPDX-License-Identifier: Apache-2.0
"""Datenabgleich mit dem Laufprotokoll und optionaler JavaScript-Test mit Node."""
from pathlib import Path
from hashlib import sha256
from html.parser import HTMLParser
import json, re, subprocess, sys
if not __debug__:raise SystemExit('Ohne -O starten.')
root=Path(__file__).resolve().parent
def tables():
    out={}
    for row in (root/'Lauf.txt').read_text(encoding='utf8').splitlines():
        if re.match('^[LBU] D[12] ',row):
            out[row[0]+row[3]]=d={}
        elif row.startswith(('M *','Delta ell_B','z bei Pi_A')):
            d[{'M':'M','D':'B','z':'z'}[row[0]]]=json.loads(row[row.index('['):])
    assert set(out)=={m+j for m in 'LBU' for j in '12'}
    return out

class Check(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=set()
    def handle_starttag(self,tag,attrs):
        p=dict(attrs)
        assert not set(p).intersection(('href','src','srcset'))
        if 'id' in p:
            assert p['id'] not in self.ids
            self.ids.add(p['id'])

def test():
    page=(root/'X6_SCALE_I1_Reaktionskanal.html').read_text(encoding='utf8')
    check=Check()
    check.feed(page)
    code,=re.findall(r'<script>(.*?)</script>',page,re.S)
    js='const ids='+json.dumps(sorted(check.ids))+';'+r"""
const db={};
for (const id of ids) db[id]={value:({case:"2",mode:"L",v:100,z:0}[id]??""),addEventListener(k,f){this[k]=f},setAttribute(k,v){this[k]=v}};
const document={getElementById:k=>db[k]};
""" +code+ r"""
const hash=require('node:crypto').createHash('sha256');
const cases={};
for(const key of Object.keys(data).sort()){
 by('mode').value=key[0];by('case').value=key[1];by('case').change();by('lock').click();
 if(by('free').hidden!==true||by('outA').textContent!=="exakt 0")throw Error();
 cases[key]=[by('outB').textContent,by('need').textContent];
 by("move").click();
 if(by('free').hidden!==false)throw Error();
 for(let v=-100;v<=100;v++)for(let z=-100;z<=100;z++){
  by('v').value=v;by('z').value=z;by('z').input();
  hash.update(by('outA').textContent+'|'+by('outB').textContent+'\n');
 }
 by("reset").click();
 if(by('outA').textContent!=="exakt 0"||by('outB').textContent!=="exakt 0")throw Error();
}
console.log(JSON.stringify({data,cases,hash:hash.digest('hex')}));
"""
    a=json.loads(subprocess.run(['node','-'],input=js.encode(),stdout=subprocess.PIPE,check=True).stdout)
    t=tables()
    assert a['data']==t
    h=sha256()
    def span(l,u,k=3):
        def f(x):
            return ('−' if x<0 else '')+str(abs(x)//10**k)+','+str(abs(x)%10**k).zfill(k)
        if l==u:return 'exakt 0' if l==0 else f(l)
        return '['+f(l)+' bis '+f(u)+']'
    for key,d in sorted(t.items()):
        b,inf=a['cases'][key]
        if key[1]=='1':assert b=='exakt 0'
        else:
            assert b==span(d['B'][0]//100,-(-d['B'][1]//100))
            assert span(*d['z'],9) in inf
        for v in range(-100,101):
            for z in range(-100,101):
                def row(i):
                    corners=[x*v+y*z for x in d['M'][i] for y in d['M'][i+1]]
                    return span(min(corners)//10000,-(-max(corners)//10000))
                h.update((row(0)+'|'+row(2)+'\n').encode())
    assert h.hexdigest()==a['hash']
    print('PASS | 242406 Reglerkombinationen, 6 Festhaltetests, 6 Rückstellungen. Simulierte Bedienelemente.')
if __name__=='__main__':test()
