#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""NS29. Repeat NS14 eligibility on exactly the previous archive blocks."""
from hashlib import sha256
from pathlib import Path
import json
import subprocess
import sys

HERE = Path(__file__).resolve().parent
OLD = HERE.parent/'ns11-20'
sys.path.insert(0,str(OLD))
import archive  # noqa: E402

# Keep the detector blind to identifiers, status and labels.
RUNNER = """
const input=require('node:fs').readFileSync(0), block=16384, b=4096;
if(input.length!==22*block*8) throw new Error('Unexpected archive block count');
const f=require('./adaptive.js'), rows=[];
for(let k=0;k<22;k++){
  const raw=input.subarray(k*block*8,(k+1)*block*8);
  const values=Array.from({length:block},(_,i)=>raw.readDoubleLE(i*8));
  const r=f.analyze(values,b);
  rows.push({sha256:require('node:crypto').createHash('sha256').update(raw).digest('hex'),
    ok:r.ok,reasons:r.reasons,stopAt:r.stopAt,events:r.ok?r.events.length:null,
    masks:r.ok?r.masks.length:null});
}
console.log(JSON.stringify(rows));
"""

def check():
    raw=(OLD/'archive.json').read_bytes()
    if sha256(raw).hexdigest()!='06c111ecdd8aa9efa01561bb55a6af12683e900782abdbec621557eedbd435ce':
        raise ValueError('Prior results changed')
    reference=json.loads(raw)
    for name,digest in reference['source_sha256'].items():
        archive.checked(archive.ROOT/name,digest)
    prior=reference['bearings']+reference['hanford']
    rows=[archive.bearing(item) for item in json.loads((archive.BEARINGS/'manifest.json').read_bytes())['records']]
    rows.extend(archive.hanford(item) for item in json.loads((archive.H1/'index.json').read_bytes())['records'])
    inputs=b''.join(block for _,block in rows)
    result=json.loads(subprocess.check_output(['node','-e',RUNNER],cwd=HERE,input=inputs))
    for old,(record,block),new in zip(prior,rows,result,strict=True):
        if old['id']!=record['id'] or old['block_sha256']!=new['sha256'] or new['sha256']!=sha256(block).hexdigest():
            raise ValueError('Unexpected measurement')
        new.update(id=record['id'],ar_ok=old['ar']['ok'])
    return {'schema':'x6.ns29-archive/1','block':archive.BLOCK,'baseline':archive.BASE,
            'previous_sha256':sha256(raw).hexdigest(),
            'adaptive_sha256':sha256((HERE/'adaptive.js').read_bytes()).hexdigest(),
            'admitted':sum(row['ok'] for row in result),'records':result}

if __name__=='__main__':
    report=check()
    out=HERE/'applicability.json'
    if sys.argv[1:]==['--write']:
        out.write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    elif len(sys.argv)!=1 or report!=json.loads(out.read_bytes()):
        raise SystemExit('Results mismatch or unexpected arguments')
    print('NS29 archive, admitted',report['admitted'],'of',len(report['records']))
