// SPDX-License-Identifier: Apache-2.0
'use strict';
const assert = require('node:assert/strict');
const vm = require('node:vm');
const fs = require('node:fs');
const {generate} = require('./demo');
const {analyze} = require('./ar');
const browser = {};
vm.runInNewContext(fs.readFileSync(require.resolve('./demo'), 'utf8'), browser);

const results = {};
for (const kind of ['null', 'mix', 'switch', 'periodic']) {
  const values = generate(kind);
  assert.ok(Array.isArray(values) && values.every(Number.isFinite));
  assert.equal(values.length, 1536);
  assert.deepEqual(generate(kind), values);
  assert.deepEqual(Array.from(browser.X6Demo.generate(kind)), values);
  results[kind] = analyze(values, 512);
}
assert.throws(() => generate('unknown'), RangeError);

const noise = generate('null'), mix = generate('mix'), changed = generate('switch');
for (let i = 0; i < noise.length; i++) {
  const extra = i === 640 ? 10 : i === 1350 ? -10 : i >= 850 && i <= 1041 ? 0.8 : 0;
  assert.equal(mix[i], noise[i] + extra);
  // Recover common innovations independently from the two lag recursions.
  if (i === 0) assert.equal(noise[i], changed[i]);
  else {
    const z = (noise[i] - 0.3 * noise[i-1]) / Math.sqrt(0.91);
    const z2 = i < 512 ? changed[i] : (changed[i] - 0.7 * changed[i-1]) / Math.sqrt(0.51);
    assert.ok(Math.abs(z - z2) < 1e-12);
  }
}
for (const r of [results.null, results.mix]) {
  assert.equal(r.ok, true);
  assert.equal(r.stopAt, null);
}
assert.deepEqual(results.null.events, []);
assert.deepEqual(results.mix.events.map(e => [e.kind, e.direction, e.start, e.peak, e.end, e.window]), [
  ['impulse', 1, 640, 640, 640, 1],
  ['level', 1, 925, 1007, 1152, 128],
  ['impulse', -1, 1350, 1350, 1350, 1]
]);
assert.equal(results.switch.ok, true);
assert.equal(results.switch.stopAt, 639);
assert.match(results.switch.stopReason, /Restkorrelation/);
assert.deepEqual(results.switch.events, []);
assert.equal(results.periodic.ok, false);
assert.match(results.periodic.reasons.join(' '), /Abhängigkeit/);
assert.deepEqual(results.periodic.events, []);
console.log('X6Demo OK — 4 illustrative examples in Node and browser scope');
