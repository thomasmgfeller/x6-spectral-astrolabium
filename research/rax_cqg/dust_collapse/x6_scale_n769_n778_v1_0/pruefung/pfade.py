# SPDX-License-Identifier: Apache-2.0
"""N771/772. All words, actual counter checks and canonical class sizes."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import permutations
import json

cells = range(9)  # 3 * left + right
letters = ['ABC'[i//3] + 'ABC'[i%3] for i in cells]
groups = ('pointwise','simultaneous','with_side_swap')
keys = ('words','ordered_blocks','unordered_blocks')
translations = [bytes.maketrans(bytes(cells), bytes(
    3*p[b if flip else a]+p[a if flip else b] for a,b in map(lambda i: divmod(i,3), cells)))
    for flip in (False,True) for p in permutations(range(3))]


def failure(w):
    left, right = [1]*3, [1]*3
    for step, i in enumerate(w,1):
        a,b = divmod(i,3)
        if left[a] != min(left) or right[b] != min(right):
            return step
        left[a] += 1
        right[b] += 1
    return 0


def blocks(w):
    return tuple(sum(1 << j for j in w[i:i+3]) for i in (0,3,6))


def classes(blocklist):
    sizes = {}
    for n,label in zip((1,6,12),groups):
        ordered, free = Counter(), Counter()
        for triple in blocklist:
            w = bytes(j for mask in triple for j in cells if mask >> j & 1)
            images = [blocks(w.translate(t)) for t in translations[:n]]
            ordered[min(images)] += blocklist[triple]
            free[min(tuple(sorted(v)) for v in images)] += blocklist[triple]
        sizes[label] = [ordered,free]
    return sizes


def swap(w,i):
    return w[:i] + w[i:i+2][::-1] + w[i+2:]


def components(words,whole):
    todo = set(words)
    hist = Counter()
    while todo:
        stack = [todo.pop()]
        size = 0
        while stack:
            w = stack.pop()
            size += 1
            nxt = [swap(w,i) for i in range(8)]
            if whole:
                nxt += [w[3:6]+w[:3]+w[6:],w[:3]+w[6:]+w[3:6]]
            for z in nxt:
                if z in todo:
                    todo.remove(z)
                    stack.append(z)
        hist[size] += 1
    return hist


def main():
    failed, good, all_blocks, ok_blocks = Counter(),set(),Counter(),Counter()
    # Distinct word representatives per group, sorted blocks encoded by bit sets.
    word_hist = [[Counter() for _ in groups] for _ in range(2)]
    cert = sha256()
    for seq in permutations(cells):
        w = bytes(seq)
        fail = failure(w)
        failed[fail] += 1
        images = [w.translate(t) for t in translations]
        labels = (w,min(images[:6]),min(images))
        triple = blocks(w)
        all_blocks[triple] += 1
        if not fail:
            good.add(w)
            ok_blocks[triple] += 1
        for i,rep in enumerate(labels):
            word_hist[0][i][rep] += 1
            if not fail:
                word_hist[1][i][rep] += 1
            cert.update(rep)
        cert.update(bytes([fail]))
    results = {}
    for phase,(label,counts) in enumerate((('all',all_blocks),('accepted',ok_blocks))):
        assert set(counts.values()) == {216}
        results[label] = {}
        sizes = classes(counts)
        for i,g in enumerate(groups):
            bags = [word_hist[phase][i]] + sizes[g]
            assert all(sum(bag.values()) == sum(counts.values()) for bag in bags)
            results[label][g] = {key:dict(Counter(bag.values())) for key,bag in zip(keys,bags)}
    x = bytes(letters.index(s) for s in 'AA BB CC AB BC CA AC BA CB'.split())
    y = swap(x,2)
    assert x in good and y not in good and failure(y)==3
    assert sorted(x[:4])==sorted(y[:4]) and x[4:]==y[4:]
    def doubles(w):
        return [len(set(w[:k]) & {0,4,8}) for k in range(1,5)]
    p = Fraction(1,3)*Fraction(2,3)**8
    results.update(first_rejection=failed, lost_by_swap=[
        sum(swap(w,i) not in good for w in good) for i in range(8)],
        adjacent=components(good,False), plus_block_moves=components(good,True),
        example=[[letters[j] for j in w] for w in (x,y)],
        double_pairs=[doubles(x),doubles(y)], proposal_one=str(p),
        four_immediate_single_successes=[str(p**4),'0'],
        word_certificate_sha256=cert.hexdigest())
    print(json.dumps(results,sort_keys=True,indent=2))


if __name__=='__main__':
    main()
