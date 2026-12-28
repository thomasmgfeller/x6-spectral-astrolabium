// SPDX-License-Identifier: Apache-2.0
'use strict';
const assert = require('node:assert/strict');
const guard = require('./guard.js');
const detector = require('./signal.js');
const B = 128, N = 512, T = 256, L = 128;
const betas = [0, 0.7, -0.7, 0.3, -0.3];

const turns = Array.from({ length: B }, (_, i) => i % 2 ? 1 : -1);
for (const ref of [null, [], Array(128).fill(0), [null, ...turns], turns.slice(1), [NaN, ...turns]]) {
  const result = guard.check(ref);
  assert.equal(result.ok, false);
  assert.equal(result.lag1, null);
  assert.ok(result.reasons.length > 0);
}
assert.equal(guard.check(turns).ok, false);
assert.ok(Math.abs(guard.check(turns).lag1 + 127 / 128) < 1e-12);
assert.ok(guard.check(turns.map((x, i) => x + i / 5)).trend > 1.65);
assert.ok(guard.check(turns.map((x, i) => i < 64 ? x : x * 20)).spreadChange > 1.65);
assert.deepEqual(guard.check(turns.concat(NaN, 1e300)), guard.check(Float64Array.from(turns)));
assert.equal(guard.check(turns.concat(turns), 127).ok, false);
assert.equal(guard.check(turns, 129).ok, false);

// Mulberry32, open interval, one independent Box-Muller pair consumed per draw.
function gaussian(seed) {
  let state = seed >>> 0;
  function uniform() {
    state = (state + 0x6d2b79f5) >>> 0;
    let t = Math.imul(state ^ (state >>> 15), state | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return (((t ^ (t >>> 14)) >>> 0) + 0.5) / 4294967296;
  }
  return () => Math.sqrt(-2 * Math.log(uniform())) * Math.cos(2 * Math.PI * uniform());
}
function simulate(beta, j) {
  const row = { beta, total: N, abstain: 0, accepted: 0, nullAny: 0,
    nullLoud: 0, nullQuiet: 0, pulse: 0, step: 0, rawNull: 0 };
  for (let trial = 0; trial < N; ++trial) {
    const rand = gaussian(0x58464731 + N * j + trial);
    const x = [rand()];
    for (let i = 1; i < B + 3 * L; ++i) {
      x.push(beta * x[i - 1] + Math.sqrt(1 - beta * beta) * rand());
    }
    const quality = guard.check(x, B);
    assert.deepEqual(quality, guard.check(x.slice(0, B), B));
    const empty = detector.detect(x, B).events;
    if (empty.length) ++row.rawNull;
    if (!quality.ok) { ++row.abstain; continue; }
    ++row.accepted;
    if (empty.length) ++row.nullAny;
    if (empty.some(e => e.type === 'loud')) ++row.nullLoud;
    if (empty.some(e => e.type === 'quiet')) ++row.nullQuiet;
    const direction = trial % 2 ? -1 : 1;
    const pulse = x.slice();
    pulse[T] += 9 * direction;
    const step = x.slice();
    for (let i = T; i < T + L; ++i) step[i] += 0.8 * direction;
    const matchesPulse = e => e.kind === 'impulse' && e.direction === direction && e.start === T;
    const matchesStep = e => e.kind === 'level' && e.direction === direction && e.start >= T && e.start < T + L;
    if (!empty.some(matchesPulse) && detector.detect(pulse, B).events.some(matchesPulse)) ++row.pulse;
    if (!empty.some(matchesStep) && detector.detect(step, B).events.some(matchesStep)) ++row.step;
  }
  assert.equal(row.abstain + row.accepted, N);
  assert.ok(row.rawNull >= row.nullAny);
  return row;
}

const results = betas.map(simulate);
assert.deepEqual(results.map(r => [r.abstain, r.nullAny, r.pulse, r.step, r.rawNull]), [
  [5, 9, 503, 505, 9], [512, 0, 0, 0, 506], [512, 0, 0, 0, 150],
  [264, 86, 247, 223, 155], [301, 1, 209, 211, 18]
]);

// Post hoc stress case. Only the noise process changes after the reference.
function switchNoise() {
  const row = { beta: '0 to 0.7', total: N, abstain: 0, accepted: 0, alarms: 0 };
  for (let trial = 0; trial < N; ++trial) {
    const rand = gaussian(0x58464731 + N * betas.length + trial);
    const x = Array.from({ length: B }, rand);
    for (let i = B; i < B + 3 * L; ++i) x.push(0.7 * x[i - 1] + Math.sqrt(0.51) * rand());
    if (!guard.check(x, B).ok) { ++row.abstain; continue; }
    ++row.accepted;
    if (detector.detect(x, B).events.length) ++row.alarms;
  }
  return row;
}
const stress = switchNoise();
assert.deepEqual([stress.abstain, stress.accepted, stress.alarms], [8, 504, 491]);
console.log(JSON.stringify({ results, stress }, null, 2));
