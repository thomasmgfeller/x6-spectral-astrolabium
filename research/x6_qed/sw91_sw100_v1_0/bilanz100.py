"""Collect the original step fields verbatim from all ten status documents."""
import json
from pathlib import Path
P = Path(__file__).resolve().parent
steps = {}
sources = []
for i in range(0,100,10):
    key = f'sw{i+1:02d}_sw{i+10}_v1_0'
    src = P.parent/key/'status.json'
    row = json.loads(src.read_bytes())
    sources.append(src.relative_to(P.parents[2]).as_posix())
    for k in range(i+1,i+11):
        label = f'SW{k:02d}'
        steps[label] = row[label]
gates = {s:[k for k,v in steps.items() if k.endswith('5') and v==s]
         for s in ('PASS','STOP')}
skips = [k for k,v in steps.items() if v=='NOT_RUN']
assert len(steps)==100 and gates['PASS']==['SW05','SW15','SW55','SW65']
assert gates['STOP']==['SW25','SW35','SW45','SW75','SW85','SW95']
assert skips==[f'SW{int(k[2:])+n}' for k in gates['STOP'] for n in range(1,5)]
print(json.dumps(dict(sources=sources,gates=gates,not_run=skips,steps=steps),
                 ensure_ascii=False,indent=2))
