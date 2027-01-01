"""SW84. Two early captures of the public SW69 sequences."""
from pathlib import Path
import sys
from hashlib import sha256
import json

sys.path.insert(0, str(Path(__file__).resolve().parent))
import register83 as r
import blind69 as b
import system74 as f
import zeit82 as z

N = b.N


def simulate(lines, sign):
    lanes = []
    for line in lines:
        row = bytearray(80*N+60)
        for base, pulse in b.trio.sw42.chunks(line):
            for up, down in f.edges(pulse):
                for k in range(up//f.NS, down//f.NS+1):
                    i = base+20+k
                    # Common phase and opposite local errors.
                    t = k*f.NS + 750_000_000 + z.error_as(i) - (1-sign)*11_000_000
                    if up <= t < down:
                        row[i] = 1
        lanes.append(bytes(row))
    return tuple(lanes)


def evaluate(run, banks, raw, rows, aborts, truth, labels):
    marks = int(rows[0][1]), int(rows[-1][1])
    other = (*raw[:6], raw[7], b.trio.monitor(N, marks=marks))
    values = r.read(run, N, other, banks, rows, aborts)
    recovered = b.deck.reveal(run, *labels)
    score = b.trio.old.statistik.score(recovered, values)
    assert len(values) == N and list(values) == list(truth)
    bounds, check = b.bounds(recovered, truth)
    assert bounds == {k:v['bound_numerator'] for k,v in score['arms'].items()}
    assert check is score['pass']
    return dict(ids=len(values), bounds=bounds, SW16=check,
                C_bits=sum(map(len,banks[0])), sha256=sha256(b''.join(banks[0])).hexdigest())


def trial(run, profile, expected):
    key = b.deck.key_for(run)
    labels = (b.deck.pack(run,key),key)
    wave,truth = b.deck.fixture(run,profile,key)
    lines,aborts = b.drive(wave)
    raw = b.trio.acquire(N,lines)
    p,q = simulate(lines,1), simulate(lines,-1)
    rows = z.reports(N)
    banks = r.capture(p,q)
    result = evaluate(run,banks,raw,rows,aborts,truth,labels)
    assert p == q == raw[6] == b.predict_c(wave) == banks[0]
    assert result['SW16'] is expected
    tests = {}
    if run == 6901:
        zeros = [(k,0,0,1000,False) for k in range(len(rows))]
        lost = r.capture(p,q,(0,25))
        assert p[0][25] == 1 and lost[0][0][25] == 0
        for tag,data,reports in [('P25',lost,zeros),('no_end',banks,rows[:-1])]:
            try:
                evaluate(run,data,raw,reports,aborts,truth,labels)
            except ValueError as err:
                tests[tag] = str(err)
        assert tests == {'P25':'P/Q','no_end':'reference'}
        # Additional regression. Same deck and ports, first START at 4.56 ns.
        modified = ((4.56,*lines[0][1:]),*lines[1:])
        changed = b.trio.acquire(N,modified)
        cq = changed[6]
        cp = (r.sample(4.56,24,4)[:80]+cq[0][80:],*cq[1:])
        assert cq[0][:80] == r.sample(4.56,24,0)[:80]
        assert cp[0][24] == 1 and cq[0][24] == 0
        outcome = r.capture(cp,cq,(0,24))
        assert outcome == (cq,cq)
        tests['modified_first_START_4560ps_P24'] = evaluate(
            run,outcome,changed,zeros,aborts,truth,labels)
    return dict(run=run, profile=profile, markers=len(rows), controls=tests, **result)


if __name__ == '__main__':
    print(json.dumps([trial(*args) for args in b.PLAN],indent=2,sort_keys=True))
