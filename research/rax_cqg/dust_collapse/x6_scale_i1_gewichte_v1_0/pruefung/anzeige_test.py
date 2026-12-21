# SPDX-License-Identifier: Apache-2.0
"""Zusätzlicher Anzeigetest für Node.js. Die Kernprüfung erfordert nur Python."""
from fractions import Fraction as Q
from pathlib import Path
import re, json, subprocess, sys
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from empfaenger import antwort, signal, TAFEL
from entwurf import eingabe
html=(root/'X6_SCALE_I1_Gewichte.html').read_text()
ids=re.findall(' id="([^"]+)"',html)
assert len(set(ids))==len(ids)
pre="const widgets="+json.dumps({k:{'style':{}} for k in ids})+""";
for(const z of Object.values(widgets)){
 z.setAttribute=function(a,b){this[a]=b};z.addEventListener=function(a,b){this[a]=b};
}
const document={getElementById:i=>widgets[i]};
"""
post="""
for(const m of ['L','B','U']){
 widgets[m].onclick();
 let lower=+slider.min, upper=+slider.max;
 for(let k=lower; k<=upper; k++){
  slider.value=k;slider.input();
  console.log(JSON.stringify([m,k,...['dval','low','high','j0','j1','msig','mj','m16','m19','psig','pj','p16','p19'].map(a=>widgets[a].textContent)]))
  for (const key of ['mbar16','mbar19','pbar16','pbar19']){
    let p=parseFloat(widgets[key].style.width);
    if(!(0<p && p<100))throw Error('Balken');
  }
 }
 widgets.reset.onclick();
 if(widgets.dval.textContent!=='0,001941')throw Error('Referenz');
}
"""
js=pre+html.split('<script>')[1].split('</script>')[0]+post
out=subprocess.check_output(['node'],input=js.encode('utf-8')).decode('utf-8').splitlines()
def num(t):return Q(t.replace(',','.').replace('−','-'))
counts={'L':0,'B':0,'U':0}
for line in out:
    m,k,*values=json.loads(line)
    d,l,h,j0,j1,*res=map(num,values)
    assert [l*10**6,h*10**6]==list(map(Q,TAFEL['regeln'][m]['D']))
    den=10**10 if m=='U' else 10**8
    assert l*den+counts[m]==k==d*den<=h*den
    mu,delta=signal(m,d)
    for s,(p,r,x,y) in zip((-1,1),(res[:4],res[4:]),strict=True):
        t=mu-s*delta
        assert abs(p-t)<Q('5.1e-12')
        assert all(abs(v-w)<Q('5.1e-12') for v,w in zip([j0,j1,r],eingabe(m,s,d*10**6),strict=True))
        for w,interval in zip((x,y),antwort(m,d,t),strict=True):
            assert max(abs(w-a) for a in interval)<Q('5e-13')
    counts[m]+=1
assert counts=={'L':927,'B':14901,'U':26}
print('PASS',sum(counts.values()),'Reglerstellungen mit beiden Gewichtspaaren',counts)

