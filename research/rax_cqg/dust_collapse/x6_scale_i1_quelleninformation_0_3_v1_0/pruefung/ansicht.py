# SPDX-License-Identifier: Apache-2.0
"""Optionaler Funktionstest des eingebetteten Rechners mit Node.js."""
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP, ROUND_CEILING, localcontext
import json,sys,subprocess
if not __debug__:raise SystemExit('Ohne Optimierung ausführen.')
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from kanal import Q,A,sende0,relais1,schalter2,vorhersage3
js=(root/'X6_SCALE_I1_21.html').read_text().split('<script>')[1].split('</script>')[0]
mock="""
const boxes={};
const document={getElementById:id=>boxes[id]??={value:({d:'-10',a:'-100',k:'524288'})[id],setAttribute(k,v){this[k]=v}}};
"""
test="""
for(const s of ['m','p']){
 $(s).onclick();
 if($(s)['aria-pressed']!=='true')throw Error('Zweig');
 for(let D=-10;D<=10;D++){
  $('d').value=String(D);$('d').oninput();
  for(let a=-100;a<=100;a++){
   $('a').value=String(a);$('a').oninput();
   let arr=[];
   for(const K of [1,262144,510554,524288,0]){
    $('k').value=String(K);$('k').onchange();
    arr.push(['D','a0','msg','J','guess','ref','diff','limit','pair','verdict'].map(id=>$(id).textContent));
   }
   console.log(JSON.stringify(arr));
  }
 }
}
$('reset').onclick();
if(branch||$('k').value!=='524288'||$('a').value!=='-100'||$('d').value!=='-10')throw Error('Reset');
"""
def dec(q,stellen,oben=False):
    with localcontext() as ctx:
        ctx.prec=100
        a=Decimal(q.numerator)/Decimal(q.denominator)
        b=a.quantize(Decimal(1).scaleb(-stellen),rounding=ROUND_CEILING if oben else ROUND_HALF_UP)
        return format(b if b else abs(b),'f').replace('.',',').replace('-','−')
proc=subprocess.Popen(['node','-e',mock+js+test],stdout=subprocess.PIPE,text=True,encoding='utf-8')
count=0
for s in (-1,1):
    for d in range(-10,11):
        D=Q('1941.875')+Q('.0875')*d
        for j in range(-100,101):
            a=A*j/100
            basis=vorhersage3(schalter2(sende0(D,a),s))[0]
            for K,row in zip((1,262144,510554,524288,None),json.loads(proc.stdout.readline()),strict=True):
                plan=schalter2(relais1(sende0(D,a,K)),s)
                aus,t,E=vorhersage3(plan)
                msg='a unverändert' if K is None else 'keine Angabe' if K==1 else f'{plan.inhalt} von 0 … {K-1}'
                ziel=[dec(D,4),dec(a*10**9,3),msg,dec(plan.j2,13),dec(aus,15),dec(basis,15),
                      dec((aus-basis)*10**12,6),dec(E*10**12,6,True),'8,96' if s<0 else '5,05',
                      'Garantie erfüllt' if E<Q('1e-11') else 'Keine Garantie für alle a']
                assert row==ziel,(s,d,j,K,row,ziel)
                count+=1
assert proc.stdout.read()=='' and proc.wait()==0 and count==42210
print('PASS | 42 210 Einstellungen plus Reset. Logiktest mit Node.js ohne grafische Darstellung.')
