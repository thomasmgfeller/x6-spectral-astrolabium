# SPDX-License-Identifier: Apache-2.0
"""I1.16. Alle 80 HTML-Intervalle aus der vollständigen Punktrechnung bestätigen."""
import json
from itertools import combinations_with_replacement, product
from pathlib import Path
import sys
import subprocess

if not __debug__:
    raise SystemExit('Ohne Optimierung ausführen.')
root = Path(__file__).resolve().parent
sys.path.insert(0, str(root))
import abschlussprobe as g

text = (root/'X6_SCALE_I1_16.html').read_text(encoding='utf-8')
raw = text.split('<script id="data" type="text/plain">', 1)[1].split('</script>', 1)[0].strip()
entries = [row.split() for row in raw.splitlines()]
values = {k: list(map(int,v)) for k,*v in entries}
keys = ['%d%d'%pair for pair in combinations_with_replacement(range(4),2)]
assert list(values) == keys and len(entries) == 10
assert all(len(v) == 8 for v in values.values())
assert ' '.join(' '.join(r) for r in entries) == ' '.join(
    ' '.join([k,*map(str,values[k])]) for k in keys)


def daten():
    ref = g.referenz()
    _, P, _, _ = g.daten(g.N)
    for k in keys:
        _, intervals = g.fall(int(k[0]),int(k[1]),ref,P)
        for n,z in zip(values[k],intervals,strict=True):
            assert n < z.l*10**18 <= z.h*10**18 < n+1, (k,n)
    print('PASS | HTML. 10 Endpaare, 80 strikte Intervalle der Breite 1e-18.')


def node():
    # Separater optionaler Test der im HTML verwendeten JavaScript-Funktionen.
    code = text.split('<script id="math">',1)[1].split('</script>',1)[0]
    body = 'const document={getElementById:()=>({textContent:'+json.dumps(raw)+'})};\n'+code
    body += """
const out=[];
for (const a of keys)for(const b of keys)for (const r of compare(a,b))
    out.push([a,b,r.a,r.b,r.d,String(r.l),String(r.h)]);
console.log(JSON.stringify(out));
"""
    rows = json.loads(subprocess.check_output(['node','-e',body]))
    def val(s):
        return g.Q(s.replace('−','-').replace(',','.'))
    def diff(s):
        if s == '0':
            return g.Q(), g.Q()
        a,p = s.split(' · 10')
        k = int(p.translate(str.maketrans('⁻⁰¹²³⁴⁵⁶⁷⁸⁹','-0123456789')))
        return val(a)*g.Q(10)**k, g.Q(10)**(k-5)
    for row,(a,b,i) in zip(rows,product(keys,keys,range(8)),strict=True):
        k,l,x,y,z,low,high = row
        assert k == a and l == b
        u,v = values[a][i], values[b][i]
        assert int(low) == v-u-(a!=b) and int(high) == v-u+(a!=b)
        for value,n in ((x,u),(y,v)):
            assert max(abs(val(value)*10**18-n-j) for j in (0,1)) < 100
        d,e = diff(z)
        if a==b:
            assert d == e == 0
        else:
            assert max(abs(d*10**18-int(h)) for h in (low,high)) < e*10**18
    print('PASS | Node.js. 100 geordnete Vergleiche, 800 Differenzen und ihre Anzeige.')


if __name__ == '__main__':
    if sys.argv[1:] == ['--node']:
        node()
    elif not sys.argv[1:]:
        daten()
    else:
        raise SystemExit('Aufruf mit oder ohne --node')
