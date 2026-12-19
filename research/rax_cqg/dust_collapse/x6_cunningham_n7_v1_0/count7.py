#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Independent N=7 enumeration of all 2^21 strict upper triangular matrices."""
from collections import Counter
from pathlib import Path
from hashlib import sha256
from runpy import run_path


def all_masks():
    # Matrix rows are seven-bit masks. First use 6 bits, then 5 and so on.
    # Every edge i->j requires successors(j) to be a subset of successors(i).
    for bits in range(1 << 21):
        rows = [(bits & 63) << 1, ((bits >> 6) & 31) << 2,
                ((bits >> 11) & 15) << 3, ((bits >> 15) & 7) << 4,
                ((bits >> 18) & 3) << 5, ((bits >> 20) & 1) << 6, 0]
        valid = True
        for row in rows:
            edges = row
            while edges:
                bit = edges & -edges
                if rows[bit.bit_length()-1] & ~row:
                    valid = False
                    break
                edges -= bit
            if not valid:
                break
        if valid:
            hist = [7] + [0]*6
            for i in range(6):
                for j in range(i+1,7):
                    if rows[i] & (1 << j):
                        count = sum((rows[i] >> k) & (rows[k] >> j) & 1 for k in range(i+1,j))
                        hist[count+1] += 1
            yield tuple(hist)


if __name__ == '__main__':
    first = run_path(str(Path(__file__).resolve().with_name('check_issue.py')))['extend']
    a = Counter(h for h in first() if len(h) == 7)
    b = Counter(all_masks())
    if not a or a != b:
        raise ValueError('Multisets differ')
    grouped = Counter()
    for h, count in b.items():
        grouped[h[1]] += count
    record = ''.join(' '.join(map(str, (*h,b[h])))+'\n' for h in sorted(b))
    print('PASS N7 two constructions, identical multisets of interval histograms')
    print('SHA-256 of sorted histogram and multiplicity rows', sha256(record.encode()).hexdigest())
    print('total',sum(grouped.values()),'exposed',sum(n for l,n in grouped.items() if l>7))
    print('links,orders')
    for links in sorted(grouped):
        print(f'{links},{grouped[links]}')
