# SPDX-License-Identifier: Apache-2.0
"""Optionaler vollständiger Logiktest mit Python und Node.js, kein Layouttest."""
from pathlib import Path
import sys,subprocess,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from regler import quelle,regle,empfang
from feld import Q,decimal,punkt,ROOT
js=(ROOT/'X6_SCALE_I1_Vorbereich.html').read_text(encoding='utf-8').split('<script>')[1].split('</script>')[0]
start="""
const doc={};
function elem(value=''){return {value,dataset:{},setAttribute(){},addEventListener(){},appendChild(){}}}
for(let id of ['modus','s','variante','a','stufe','bit','rest','mitte','x','y','W','W0','anzeige','korrektur','symbole'])doc[id]=elem()
Object.assign(doc,{modus:elem('L'),s:elem('-1'),variante:elem('0'),a:elem('0')});
const document={getElementById:id=>doc[id],createElement:()=>elem(),querySelector:()=>elem(),querySelectorAll:()=>[]}
"""
end="""
for(let m of 'LBU') for(let sig of [-1,1]) for(let v of [0,1]){
 doc.modus.value=m;doc.s.value=String(sig);doc.variante.value=String(v);
 for(let i=-1500;i<=1500;i++){auswahl(i);console.log(['bit','stufe','W','W0','mitte','x','y'].map(t=>doc[t].dataset.value).join(' '))}
 tasten.forEach((btn,k)=>{btn.onclick();if(+doc.stufe.dataset.value!==k-3)throw Error('Stufe')})
}
"""
out=iter(subprocess.run(['node','-'],input=(start+js+end).encode(),check=True,stdout=subprocess.PIPE).stdout.decode().splitlines())
cases=0
for m in 'LBU':
    for s in (-1,1):
        for v in (0,1):
            q=m,Q(1941),s,v
            reprs={}
            for b in (-1,1):
                _,z=punkt(*q,empfang(b))
                assert all(decimal(x-e,14)==decimal(x+e,14) for x,e in z)
                reprs[b]=[decimal(x,14) for x,e in z]
            for i in range(-1500,1501):
                b,j=quelle(Q(i,10**12))
                actual=next(out).split()
                expected=[str(b),str(j),decimal(regle(*q,j),14),decimal(regle(*q,0),14),str(750*b),*reprs[b]]
                assert actual==expected,(q,i,actual,expected)
                cases+=1
assert cases==36012 and next(out,None)==None
print('PASS 36012 Eingaben, 84 Stufentasten, 24 Prognosen, 14 Nachkommastellen.')
