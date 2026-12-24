# SPDX-License-Identifier: Apache-2.0
"""Optionaler Test aller Schalter- und Reglerpositionen des HTML-Berichts mit Node.js."""
import subprocess,sys,json
from fractions import Fraction as Q
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP, localcontext
if not __debug__:raise SystemExit('Ohne Optimierung starten.')
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'lokal20'))
from frueh import regel
src=(root/'X6_SCALE_I1_20.html').read_text(encoding='utf-8').split('<script>')[1].split('</script>')[0]
mock="""
const fields={};
const document={getElementById:id=>fields[id]??={value:'-100',style:{},setAttribute(k,v){this[k]=v}}};
"""
tests="""
for(let i=0;i<2;i++){
 $(i?'p':'m').onclick();
 if($(i?'p':'m')['aria-pressed']!=='true') throw Error('Zweig');
 for(let x=-100;x<=100;x++){
  $('d').value=String(x);$('d').oninput();
  let chunk=[];
  for(let u=-100;u<=100;u++){
   $('a').value=String(u);$('a').oninput();
   const pos=parseFloat($('dot').style.left);
   if(!(3<pos&&pos<97)) throw Error('Skala');
   chunk.push(['D','J','source','guess','full','bias','clock','pair'].map(k=>$(k).textContent));
  }
  console.log(JSON.stringify(chunk));
 }
}
$('reset').onclick();
if(branch!==0||$('a').value!=='-100'||$('d').value!=='-100') throw Error('Reset');
"""
def dez(x,k):
    with localcontext() as ctx:
        ctx.prec=70
        d=Decimal(x.numerator)/Decimal(x.denominator)
        return format(d.quantize(Decimal(1).scaleb(-k),rounding=ROUND_HALF_UP),'f').replace('.',',').replace('-','−')
proc=subprocess.Popen(['node','-e',mock+src+tests],stdout=subprocess.PIPE,text=True,encoding='utf-8')
for s in (-1,1):
    for i in range(-100,101):
        D=Q('1941.875')+Q('.00875')*i
        j=Q('.3585245')+s*Q('.0298695')+(Q('.00635995')+s*Q('.00004045'))*(D-1941)
        est=regel(s,j)[0]
        for k,row in zip(range(-100,101),json.loads(proc.stdout.readline()),strict=True):
            a=Q('1.5e-11')*k
            A,err,t,et=regel(s,j,a)
            assert row==[dez(D,5),dez(j,13),dez(a*10**9,3),dez(est,12),dez(A,12),
                        dez((A-est)*10**6,6),dez(t,15),'8,96' if s<0 else '5,05'],(s,i,k,row)
assert proc.stdout.read()=='' and proc.wait()==0
print('PASS | 80 802 Reglerkombinationen und Rückstellung. Node.js, kein visueller Test.')
