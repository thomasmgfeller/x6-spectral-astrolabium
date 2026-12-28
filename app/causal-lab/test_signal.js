// SPDX-License-Identifier: Apache-2.0
'use strict';
const assert = require('node:assert/strict');
const { detect, version, thresholds, windows } = require('./signal.js');

const reference = Array.from({ length: 128 }, (_, i) => i % 2 ? 1 : -1);
const trace = (...parts) => reference.concat(...parts);
const shift = d => reference.map(x => x + d);
const amplify = a => reference.map(x => x * a);
const close = (a, b) => assert.ok(Math.abs(a - b) < 1e-8, a + ' / ' + b);

assert.equal(version, '1.0.0');
assert.deepEqual(windows, [24, 64, 128, 256]);
assert.deepEqual(thresholds, { impulse: 6, level: 3.8, spread: 4.4 });
const control = detect(trace(reference, reference, reference));
assert.deepEqual(control.events, []);
assert.equal(control.center, 0);
assert.equal(control.scale, 1.4826);
assert.equal(control.quietReady, true);
assert.equal(detect(trace(reference.slice(0, 23))).quietReady, false);
assert.equal(detect(trace(reference.slice(0, 24))).quietReady, true);
assert.equal(detect(reference.slice(0, 33), 32).quietReady, false);
assert.deepEqual(detect(Float64Array.from(trace(reference))), control);

for (const [values, baseline] of [
  [null, 32], ['1234', 32], [[], 32], [new DataView(new ArrayBuffer(128)), 32],
  [reference, 31], [reference, 33.5], [reference, 128], [reference, '64'],
  [Array(200).fill(9), 128], [new Float32Array(1000001), 32],
  [trace(Infinity), 128], [trace(null), 128], [trace(NaN), 128], [trace('2'), 128],
  [trace([[]]), 128], [trace(new Array(2)), 128], [trace(undefined), 128]
]) assert.throws(() => detect(values, baseline), Error);

for (const sign of [-1, 1]) {
  const pulse = detect(trace([sign * 9, sign * 20, -sign * 15]));
  assert.deepEqual(pulse.events.map(e => [e.type, e.direction, e.start, e.end, e.peak, e.hits]), [
    ['loud', sign, 128, 129, 129, 2], ['loud', -sign, 130, 130, 130, 1]
  ]);
  close(pulse.events[0].score, 20 / 1.4826);
  const level = detect(trace(shift(sign * 0.7)));
  assert.deepEqual(level.events.map(e => [e.type, e.kind, e.direction, e.start, e.firstWindow]), [
    ['quiet', 'level', sign, 191, 64]
  ]);
  const spread = detect(trace(amplify(sign === 1 ? 2 : 0.3)));
  assert.deepEqual(spread.events.map(e => [e.kind, e.direction, e.start]), [['spread', sign, 151]]);
}

const masked = shift(0.8);
masked[12] = -2000;
const both = detect(trace(masked)).events;
assert.deepEqual(both.map(e => [e.kind, e.direction]), [['impulse', -1], ['level', 1]]);
const constant = detect(trace(Array(32).fill(0)));
assert.equal(constant.events[0].kind, 'spread');
assert.ok(Number.isFinite(constant.events[0].score));

// Stable decisions under a sign flip, change of units and additive offset.
const recorded = Object.freeze(trace(reference, masked, shift(-0.9), amplify(0.2), reference, amplify(2)));
const result = detect(recorded);
for (const [a, b] of [[-100, 0], [1e-12, 0], [1e8, 0], [0.125, 42]]) {
  const changed = detect(recorded.map(x => a * x + b));
  assert.equal(changed.events.length, result.events.length);
  changed.events.forEach((e, i) => {
    const old = result.events[i];
    assert.equal(e.kind, old.kind);
    assert.equal(e.start, old.start);
    assert.equal(e.end, old.end);
    assert.equal(e.direction, old.direction * (e.kind === 'spread' ? 1 : Math.sign(a)));
    close(e.score, old.score);
  });
}

// Causality of first alerts. Only the running end, score, peak and hits may grow.
const initial = e => [e.kind, e.direction, e.start, e.firstWindow];
for (let n = 129; n <= recorded.length; ++n) {
  const prior = detect(recorded.slice(0, n));
  assert.deepEqual(prior.events.map(initial), result.events.filter(e => e.start < n).map(initial));
  for (const e of prior.events) {
    assert.ok(e.start >= prior.baseline + e.firstWindow - 1);
    assert.ok(e.start <= e.peak && e.peak <= e.end && e.end < n);
    assert.ok(e.hits >= 1 && e.hits <= e.end - e.start + 1);
    assert.ok(Number.isFinite(e.score) && e.score >= thresholds[e.kind]);
  }
}
console.log('PASS · signal.js v' + version + ' · boundary, polarity, overlap, scaling, ' +
            (recorded.length - 128) + ' causal prefixes');
