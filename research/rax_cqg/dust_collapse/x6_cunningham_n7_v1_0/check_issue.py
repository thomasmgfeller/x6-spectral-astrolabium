#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Check the exact snippet in wjcunningham7/causets#1. Offline, no header redistribution.
python3 -IBS check_issue.py <extracted X6 Poset Benchmark v1.0> <inc/Operations.h>
"""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import os, re, runpy, subprocess, sys, tempfile

HERE = Path(__file__).resolve().parent
HEADER = '013d7b7a19e8b39aee96051209ed67ad94a083be0fe44447278b37449d2c3e97'
HARNESS = '7e377689daa2e6f36cab42e40d857b8cc6ff78e9d02e4c5c987640ee46816a58'
SNIPPET = """const auto n = cardinalities[0], links = cardinalities[1];
const double delta = n >= links
    ? static_cast<double>(n - links)
    : -static_cast<double>(links - n);"""


def extend(pred=(0,), succ=(0,)):
    """Add one maximal event with an arbitrary downward-closed past."""
    n = len(pred)
    if n == 7:
        return
    for past in range(1 << n):
        if any(past >> j & 1 and pred[j] & ~past for j in range(n)):
            continue
        updated = tuple(mask | (1 << n) if past >> j & 1 else mask
                        for j, mask in enumerate(succ)) + (0,)
        previous = pred + (past,)
        h = [n + 1] + [0] * n
        for j, lower in enumerate(previous):
            while lower:
                bit = lower & -lower
                i = bit.bit_length() - 1
                h[1 + (updated[i] & previous[j]).bit_count()] += 1
                lower ^= bit
        yield tuple(h)
        yield from extend(previous, updated)


def checked(path, digest):
    b = path.read_bytes()
    if sha256(b).hexdigest() != digest:
        raise ValueError('Unexpected SHA-256 for ' + str(path))
    return b


def instrument(header, harness):
    lines = header.decode().splitlines(keepends=True)
    raw = ''.join(lines[1156:1217])
    token = 'cardinalities[0] - cardinalities[1]'
    if raw.count(token) != 2 or any(lines[i].count(token) != 1 for i in (1206, 1208)):
        raise ValueError('Source changed')
    for i in (1206,1208):
        lines[i] = lines[i].replace(token, 'delta')
    lines[1203] = SNIPPET + '\n' + lines[1203]
    fixed = ''.join(lines[1156:1217])
    return harness['PRELUDE'] + '\nnamespace before {\n' + raw + '\n}\nnamespace after {\n' + fixed + '\n}\n' + r"""
int main() {
    cout << setprecision(17);
    int n;
    while (cin >> n) {
        if (n < 5 || n > 26) return 11;
        vector<uint64_t> h(n);
        h[0] = n;
        for (int j = 1; j < n; ++j) if (!(cin >> h[j])) return 12;
        int b3x8, b4;
        if (!(cin >> b3x8 >> b4)) return 13;
        const bool exposed = h[0] < h[1];
        for (int d = 2; d <= 5; ++d) {
            if (before::calcAction(h.data(),d,0.5) != after::calcAction(h.data(),d,0.5)) return 14;
            const double oldv = before::calcAction(h.data(),d,1.);
            const double newv = after::calcAction(h.data(),d,1.);
            if (d == 2 || d == 5) {
                if (oldv != newv) return 15;
                continue;
            }
            const long double norm3 = powl(acosl(-1.L)/(3*sqrtl(2.L)),2.L/3.L)/tgammal(5.L/3.L);
            const long double ref = (d == 3) ? norm3 * (b3x8/8.L) : 4.L*b4/sqrtl(6.L);
            if (!(fabsl(newv-ref) <= 1.e-12L * (1 + fabsl(ref)))) return 16;
            if ((newv != oldv) != exposed) return 17;
            cout << (newv!=oldv) << ' ' << oldv << ' ' << newv << ' ';
        }
        cout << '\n';
    }
    return cin.eof() ? 0 : 18;
}
"""


def main():
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    study, header = map(Path, sys.argv[1:])
    checkpy = study / 'cpp/check_action.py'
    checked(checkpy, HARNESS)
    source = checked(header, HEADER)
    issue = (HERE / 'issue1.md').read_text(encoding='utf-8')
    snippets = re.findall(r'\x60{3}cpp\n(.*?)\n\x60{3}', issue, flags=re.S)
    if len(snippets) != 2 or snippets[1] != SNIPPET:
        raise ValueError('Snippet differs from reviewed code')
    harness = runpy.run_path(str(checkpy))
    for h in harness['X6']:
        if harness['from_csv'](study / f'x6/N{h[0]}_C.csv',h[0]) != h:
            raise ValueError('CSV histogram mismatch')
    orders = {i:[] for i in range(2,8)}
    for h in extend():
        orders[h[0]].append(h)
    for n in (5,6):
        if Counter(orders[n]) != Counter(harness['histograms'](n)):
            raise ValueError('Independent enumeration mismatch')
    print('N5/N6 interval histograms and multiplicities match the full relation enumeration.')
    datasets = [('archive',list(harness['cases']())),('N7',orders[7])]
    compiler = os.environ.get('CXX','c++')
    print(subprocess.check_output([compiler,'--version'],text=True).splitlines()[0])
    print('Original header SHA-256', HEADER)
    print('Issue snippet SHA-256 (no trailing LF)',sha256(SNIPPET.encode()).hexdigest())
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp)/'audit.cpp'
        exe = Path(tmp)/'audit'
        path.write_text(instrument(source,harness),encoding='utf-8')
        for opt in ['-O0','-O2']:
            subprocess.run([compiler,'-std=c++17',opt,'-Wall','-Wextra','-pedantic',str(path),'-o',str(exe)],check=True)
            for name,ds in datasets:
                rows = []
                for h in ds:
                    n,l,k,m,r = h[:5]
                    rows.append(' '.join(map(str,(*h,8*(n-l)+27*k-18*m,n-l+9*k-16*m+8*r))))
                stdout = subprocess.run([str(exe)],input='\n'.join(rows)+'\n',text=True,capture_output=True,check=True).stdout
                lines = stdout.splitlines()
                if len(lines) != len(ds):
                    raise ValueError('Missing output')
                changed = [0,0]
                seen = set()
                for h,line in zip(ds,lines,strict=True):
                    c3,o3,y3,c4,o4,y4 = line.split()
                    changed[0] += int(c3)
                    changed[1] += int(c4)
                    if h in [(5,6,0,0,0),*harness['X6']] and h not in seen:
                        print(f'N={h[0]} links={h[1]} d3={o3}->{y3} d4={o4}->{y4}')
                        seen.add(h)
                exposed = sum(h[1] > h[0] for h in ds)
                if changed != [exposed,exposed]:
                    raise ValueError('Unexpected change count')
                print(opt,name,'rows',len(ds),'links>N',exposed,'changed 3D/4D',*changed,
                      'unchanged in each',len(ds)-exposed,'max links',max(h[1] for h in ds))
                print('PASS signed reference, exposure equivalence and 2D/5D and epsilon=0.5 controls')
    if header.read_bytes() != source:
        raise ValueError('Header changed')
    print('PASS isolated function only. Input unchanged.')


if __name__ == '__main__':
    main()
