// SPDX-License-Identifier: Apache-2.0
// Only accepts local little-endian float64 blocks, one per record. No labels.
'use strict';
const fs = require('node:fs');
const assert = require('node:assert/strict');
const crypto = require('node:crypto');
const guard = require('../guard.js');
const detector = require('../signal.js');
const ar = require('./ar.js');
const [block, baseline] = process.argv.slice(2).map(Number);
assert.equal(block, 16384);
assert.equal(baseline, 4096);
const raw = fs.readFileSync(0);
assert.equal(raw.length, 22*8*block);
function counts(events) {
  const total = events.length;
  const byKind = kind => events.filter(e=>e.kind === kind).length;
  const result = {total, impulse:byKind('impulse'), level:byKind('level'), spread:byKind('spread')};
  assert.equal(result.total, result.impulse + result.level + result.spread);
  return result;
}
const results = [];
for (let r=0;r<22;r++) {
  const bytes = raw.subarray(r*8*block, (r+1)*8*block);
  const values = Array.from({length:block}, (_,i)=>bytes.readDoubleLE(i*8));
  assert.ok(values.every(Number.isFinite));
  const quality = guard.check(values.slice(), baseline);
  const stress = counts(detector.detect(values.slice(), baseline).events);
  const next = ar.analyze(values.slice(), baseline);
  assert.equal(typeof next.ok, 'boolean');
  assert.equal(next.ok, next.reasons.length === 0);
  results.push({
    block_sha256:crypto.createHash('sha256').update(bytes).digest('hex'),
    v1:{ok:quality.ok, reasons:quality.reasons,lag1:quality.lag1,counts:quality.ok?stress:null},
    ar:{ok:next.ok,reasons:next.reasons,phi:next.phi,stopAt:next.stopAt,stopReason:next.stopReason,
        counts:next.ok?counts(next.events):null},
    unchecked:stress
  });
}
process.stdout.write(JSON.stringify(results));
