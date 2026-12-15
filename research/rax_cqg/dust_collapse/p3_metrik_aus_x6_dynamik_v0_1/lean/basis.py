# SPDX-License-Identifier: Apache-2.0
"""Überträgt ausschließlich die Eingabedaten aus dem unveränderten Vorpaket."""
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
from hashlib import sha256
import json,sys
HERE=Path(__file__).resolve().parent
PRE=HERE/'X6_Metrik_Pruefpaket.zip'
SHA='1ac12a642cf58666b1b904c15a2a3078ae2e0af56dd6b30fb56c802847250b24'

def generate():
    assert sha256(PRE.read_bytes()).hexdigest()==SHA
    with ZipFile(PRE) as z:
        raw=z.read("X6_Metrik/X6_Autonomie_Schritt_5_Pruefpaket.zip")
    for n in [5,4]:
        with ZipFile(BytesIO(raw)) as z:
            raw=z.read(f'X6_Autonomie_Schritt_{n}/X6_Autonomie_Schritt_{n-1}_Pruefpaket.zip')
    with ZipFile(BytesIO(raw)) as z:
        model,_=json.loads(z.read('X6_Autonomie_Schritt_3/Vorstudie/Eingaben/Modell.json'))
        boxes=json.loads(z.read('X6_Autonomie_Schritt_3/Daten/Robust.json'))['cuts']
    lines=['-- SPDX-License-Identifier: Apache-2.0','import X6.Positiv','',
        '/- Die Zeitboxen von #525, geschnitten mit t₁₈ ≤ 5,037 aus #527.',
        '   Einheit 10⁻¹². Bei N26 ist die Eingangszeile 24 identisch mit 23.',
        '   Die Masken kodieren die strikte Vergangenheit. Siehe basis.py. -/',
        'namespace X6.Basis','open X6.Positiv','open X6.Positiv.Serie','']
    for n in (25,26):
        e=model[str(n)]['E']
        masks=[sum(1<<i for i,k in e if k==j)for j in range(n)]
        lines.append(f'def masks{n} : List ℕ := {masks}')
    lines+=['','def bounds : Serie → ℕ → ℕ × ℕ']
    for g in ['H','G']:
        a,b=[z['bounds']for z in boxes if z['series']==g]
        assert a==b
        a['18'][1]=min(a['18'][1],5037*10**15)
        a['24']=a['23']
        for i in sorted(map(int,a)):
            l,h=a[str(i)]
            assert l%10**6==0 and h%10**6==0
            lines.append(f'  | {g}, {i} => ({l//10**6}, {h//10**6})')
    lines+=['  | _, _ => (0,0)','','end X6.Basis']
    return ('\n'.join(lines)+'\n').encode()
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Ohne -O')
    out=HERE/'X6/Basis.lean'
    raw=generate()
    if '--write' in sys.argv:out.write_bytes(raw)
    assert raw==out.read_bytes()
    print('PASS Masken und Zeitboxen aus dem Originalarchiv')
