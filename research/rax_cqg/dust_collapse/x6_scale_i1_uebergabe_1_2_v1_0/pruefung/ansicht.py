# SPDX-License-Identifier: Apache-2.0
"""JavaScript des HTML-Berichts über Node.js gegen exakte Python-Werte prüfen."""
from pathlib import Path
import re,json,sys,subprocess
if not __debug__:raise SystemExit('Ohne Optimierung starten.')
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from relais import F,W,L,R,richtung,abweichung
html=(root/'X6_SCALE_I1_23.html').read_text()
js,=re.findall('<script>(.*?)</script>',html,re.S)
ids=re.findall(' id="([^"]+)"',html)
assert len(ids)==len(set(ids))
inputs={}
for tag in re.findall('<input [^>]+>',html):
    d=dict(re.findall('(\\w+)="([^"]+)"',tag))
    if d['type']=='range':inputs[d['id']]=[int(d[k]) for k in ('min','max','value')]
assert inputs==dict(quelle=[-100,100,50],mitte=[-4,4,0],ende=[-4,4,0])
setup="""const box={},document={getElementById:id=>box[id]};
for(const id of %s)box[id]={checked:false,setAttribute(k,v){this[k]=v}};
for(const [id,v] of Object.entries(%s))box[id].value=v[2];
"""%(json.dumps(ids),json.dumps(inputs))
test="""
const rows=[];
function shot(){return ['a','y','a2','j0','j1','j2','netto','du','dw','ziel'].map(k=>box[k].textContent).concat([box.arm0.x2,box.arm1.x2,box.arm0.y2,box.arm1.y2])}
const initial=shot();
for(let i=-100;i<=100;i++)for(let h=-4;h<=4;h++)for(let t=-4;t<=4;t++)for(const b of [false,true]){
 box.quelle.value=i;box.mitte.value=h;box.ende.value=t;box.alt.checked=b;box.alt.oninput();rows.push(shot())
}
box.ausgleich.onclick();const cancel=shot();box.reset.onclick();
process.stdout.write(JSON.stringify([initial,rows,cancel,shot()]));
"""
initial,rows,cancel,reset=json.loads(subprocess.check_output(['node','-e',setup+js+test]))
assert initial==reset==rows[(150*81+40)*2] and cancel==rows[(200*81+51)*2]
def num(x):return F(x.replace('−','-').replace(',','.'))
expected=[]
for h in range(-4,5):
    for k in range(-4,5):
        A,T=1+F(h,65536),L+F(k-h,65536)
        _,i,j,l,u,w=abweichung(A,T)
        for b in [0,1]:
            expected.append(([str(i/R+b),str(j/R-b),str(l/R)],(F('3.465')+j-b*R,u+b*A,w-b*A*L),
                             ('Vorladung' if b else 'Alle' if h==k==0 else 'Bei 1' if not j else 'Die Kopie')))
assert len(rows)==32562
for i in range(201):
    x=F(i-100,100)
    u,v=richtung(x)
    r=rows[162*i]
    assert num(r[0])==num(r[2])==3*x/2
    assert all(abs(num(a)-b)<=F(1,2000000) for a,b in zip(r[1].split(' | '),(u,v),strict=True))
    assert all(abs(a-b)<1.e-10 for a,b in zip(r[10:],(90+70*u,270+70*u,98-70*v,98-70*v),strict=True))
    for a,(j,vals,status) in zip(rows[162*i:162*(i+1)],expected,strict=True):
        assert a[:3]==r[:3] and a[10:]==r[10:] and a[3:6]==j and a[9].startswith(status)
        assert all(abs(num(h)-v)<=F(501,10**15) for h,v in zip(a[6:9],vals,strict=True))
print('PASS | 32562 Einstellungen, beide Tasten, Zeiger und Reaktionen')
