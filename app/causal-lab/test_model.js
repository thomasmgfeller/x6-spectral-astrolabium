// SPDX-License-Identifier: Apache-2.0
'use strict';
const assert = require('node:assert/strict');
const model = require('./model.js');

for (const bad of ['?', '????? ', '??????\n', '0x1000', 100101, null, ['101100']]) {
  assert.throws(() => model.solve(bad), TypeError);
  assert.throws(() => model.intervene(bad, 0, 1), TypeError);
}
for (const index of [-1, 6, 0.1, '0', undefined, NaN]) {
  assert.throws(() => model.intervene('??????', index, 0), RangeError);
  assert.throws(() => model.intervene('??????', 0, index), RangeError);
}
for (const bad of ['1??1??', '111111', '000000', '110100']) {
  assert.throws(() => model.peak(bad), TypeError);
}
assert.deepEqual(model.solve('1??1??'), {
  status: 'open', paths: ['100101', '101100'], stars: ['100110'],
  depth: 1, next: [4], conflict: []
});
model.solve('1??1??').next.length = 0;
assert.deepEqual(model.solve('1??1??').next, [4]);
assert.deepEqual(model.solve('11?1??').conflict, [0, 1, 3]);
assert.equal(model.solve('1??10?').status, 'pass');
assert.equal(model.solve('1??11?').status, 'fail');
assert.equal(model.intervene('1??1??', 4, 2).status, 'invalid');
assert.equal(model.intervene('1??11?', 4, 2).status, 'pass');
assert.equal(model.intervene('111111', 4, 2).status, 'conflict');

const all = {};
const counts = { pass: 0, fail: 0, open: 0, conflict: 0 };
for (let k = 0; k < 729; k++) {
  const state = k.toString(3).padStart(6, '0').replace(/2/g, '?');
  const decision = model.solve(state);
  counts[decision.status]++;
  const swaps = [];
  for (let i = 0; i < 6; i++) {
    for (let j = 0; j < 6; j++) {
      const swap = model.intervene(state, i, j);
      assert.equal(swap.rows.length, decision.paths.length + decision.stars.length);
      assert.equal(swap.valid + swap.invalid, swap.rows.length);
      for (const { before, after } of swap.rows) {
        if (after !== null) assert.equal(model.intervene(after, j, i).rows[0].after, before);
      }
      swaps.push(swap);
    }
  }
  all[state] = { decision, swaps };
}
assert.deepEqual(counts, { pass: 288, fail: 72, open: 163, conflict: 206 });
assert.equal(model.solve('??????').depth, 4);
assert.equal(model.trees.length, 16);
if (process.argv.includes('--json')) {
  const peaks = Object.fromEntries(model.trees.map(t => [t, model.peak(t)]));
  process.stdout.write(JSON.stringify({ edges: model.edges, peaks, all }));
} else {
  console.log('PASS model.js | 729 states | 26244 swaps incl. invalid and equal edges', counts);
}
