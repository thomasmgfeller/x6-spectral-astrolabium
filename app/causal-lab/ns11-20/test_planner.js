// SPDX-License-Identifier: Apache-2.0
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const planner = require('./planner.js');
const keys = ['raw', 'twin', 'source', 'blank', 'replay'];
const weight = [1, 2, 3, 2, 3];
const table = {
  source: '11100', local: '11000', sensor: '10000', cable: '10000',
  converter: '11010', processing: '00001', export: '00000'
};
const names = Object.keys(table);
const codes = Array.from(new Set(Object.values(table)));
const order = [0, 1, 2, 3, 4];

function subsets(list) {
  return list.reduce((acc, v) => acc.concat(acc.map(a => [...a, v])), [[]]);
}

function permutations(list) {
  return list.length ? list.flatMap(v => permutations(list.filter(j => j !== v)).map(a => [v, ...a])) : [[]];
}

function candidates(values, using = order) {
  return names.filter(key => !using.some(i => ['1', '0'].includes(values[i]) && values[i] !== table[key][i]));
}

function encode(values) {
  return Object.fromEntries(order.filter(i => values[i] !== '-').map(i => [keys[i], values[i]]));
}

function partitions(rows, i) {
  return ['1', '0'].map(bit => rows.filter(pattern => pattern[i] === bit));
}

// Independent budget feasibility on distinct visible signatures. Remove all
// unusable columns by projection, then test each possible integer budget.
function feasible(rows, budget) {
  if (budget < 0) return false;
  if (rows.length <= 1) return true;
  for (const i of order) {
    if (weight[i] > budget) continue;
    const parts = partitions(rows, i);
    if (parts[0].length && parts[1].length && parts.every(part => feasible(part, budget - weight[i]))) return true;
  }
  return false;
}

function minimum(rows) {
  for (let n = 0; n <= 11; n++) if (feasible(rows, n)) return n;
  throw Error('No finite budget');
}

function uniqueRows(ids, values) {
  return [...new Set(ids.map(name => order.map(i => values[i] === '-' ? table[name][i] : '0').join('')))];
}

function fixed(rows, sequence) {
  let worst = 0;
  for (const truth of rows) {
    let left = rows, cost = 0;
    for (const i of sequence) {
      const next = left.filter(t => t[i] === truth[i]);
      if (next.length < left.length) cost += weight[i];
      left = next;
    }
    assert.equal(left.length, 1);
    worst = Math.max(cost, worst);
  }
  return worst;
}

const staticRules = permutations(order);
assert.equal(staticRules.length, 120);
const staticScores = staticRules.map(p => fixed(codes, p));
console.log('Fixed start, best among 120, count of best',
  fixed(codes, order), Math.min(...staticScores), staticScores.filter(n => n === Math.min(...staticScores)).length);

assert.equal(fixed(codes, order), 8);
assert.equal(Math.min(...staticScores), 7);
assert.equal(staticScores.filter(n => n === 7).length, 24);
const browser = {};
vm.runInNewContext(fs.readFileSync(require.resolve('./planner.js'), 'utf8'), browser);
for (const kind of ['level', 'impulse']) {
  const { tests, hypotheses } = planner.catalog(kind);
  assert.deepEqual(tests.map(t => t.id), keys);
  assert.deepEqual(tests.map(t => t.cost), weight);
  assert.deepEqual(Object.fromEntries(hypotheses.map(h => [h.id,h.pattern])), table);
  assert.deepEqual(JSON.parse(JSON.stringify(browser.X6Plan.solve(kind))), planner.solve(kind));
  const solve = x => planner.solve(kind, x);
  assert.equal(solve().next, 'twin');
  assert.equal(solve().cost, 7);
  assert.equal(solve().depth, 3);
  function forcedFirst(known) {
    return tests.map(t => t.id in known ? null :
      t.cost + Math.max(...['0','1'].map(bit => solve({...known,[t.id]:bit}).cost)));
  }
  assert.deepEqual(forcedFirst({}), [8,7,8,8,10]);
  assert.deepEqual(forcedFirst({source:'0'}), [5,6,null,6,7]);
  assert.equal(solve({source:'0'}).next, 'raw');
  assert.equal(solve({raw:'1', twin:'0'}).status, 'tied');
  assert.equal(solve({raw:'0', source:'1'}).status, 'conflict');
  assert.equal(solve({raw:'0', replay:'?'}).status, 'blocked');
  assert.deepEqual(solve({twin:'1', source:'1'}).candidates, ['source']);
  assert.deepEqual(solve(encode('11000')).candidates, ['local']);
  const allOptimal = staticRules.slice();
  let counts = {}, saved = 0, gain = 0, bestStaticGap = 0, usable = 0;
  for (let n = 0; n < 4**5; n++) {
    const values = order.map(i => '-?01'[(n >> (2*i)) & 3]);
    const args = Object.freeze(encode(values));
    const answer = solve(args);
    const ids = candidates(values);
    const rows = uniqueRows(ids, values);
    const expected = !ids.length ? 'conflict' : ids.length === 1 ? 'single' :
      rows.length > 1 ? 'open' : new Set(ids.map(key => table[key])).size === 1 ? 'tied' : 'blocked';
    assert.equal(answer.status, expected);
    assert.deepEqual(answer.candidates, ids);
    assert.equal(answer.cost, minimum(rows));
    counts[expected] = 1 + (counts[expected] || 0);
    if (expected === 'conflict') {
      const conflict = answer.conflict.map(id => keys.indexOf(id));
      const given = order.filter(i => ['0', '1'].includes(values[i]));
      assert.ok(conflict.every(i => given.includes(i)) && !candidates(values, conflict).length);
      const all = subsets(given).filter(s => !candidates(values, s).length);
      assert.equal(conflict.length, Math.min(...all.map(s => s.length)));
    } else assert.deepEqual(answer.conflict, []);
    if (expected !== 'open') {
      assert.equal(answer.next, null);
      assert.equal(answer.branches, null);
      assert.equal(answer.depth, 0);
      continue;
    }
    const i = keys.indexOf(answer.next);
    assert.equal(values[i], '-');
    const yes = solve({...args,[answer.next]:'1'}), no = solve({...args,[answer.next]:'0'});
    assert.deepEqual(answer.branches, {yes:yes.candidates,no:no.candidates});
    assert.ok(yes.candidates.length && no.candidates.length);
    assert.deepEqual(solve({...args,[answer.next]:'?'}).candidates, ids);
    assert.equal(answer.cost, weight[i] + Math.max(yes.cost, no.cost));
    assert.equal(answer.depth, 1 + Math.max(yes.depth, no.depth));
    for (let p = allOptimal.length - 1; p >= 0; p--) {
      if (fixed(rows, allOptimal[p]) !== answer.cost) allOptimal.splice(p, 1);
    }
    const fixedCost = fixed(rows, order);
    const bestFixed = Math.min(...staticRules.map(p => fixed(rows, p)));
    assert.ok(answer.cost <= bestFixed && bestFixed <= fixedCost);
    if (answer.cost < fixedCost) {saved++; gain += fixedCost - answer.cost;}
    if (answer.cost < bestFixed) bestStaticGap++;
    usable++;
  }
  console.log(kind, {counts, usable, saved, gain, bestStaticGap});
  assert.deepEqual(counts, {open:250, single:279, tied:27, blocked:92, conflict:376});
  assert.deepEqual([usable, saved, gain, bestStaticGap, allOptimal.length], [250,11,11,0,0]);
  console.log('Number of static orders optimal from every partial state', allOptimal.length);
  // Full signature, one answer flipped. Counts are by signature and column.
  const flips = {};
  for (const truth of codes) for (const i of order) {
    const changed = truth.split('');
    changed[i] = changed[i] === '1' ? '0' : '1';
    const outcome = solve(encode(changed));
    assert.ok(!outcome.candidates.some(h => table[h] === truth));
    flips[outcome.status] = (flips[outcome.status] || 0) + 1;
  }
  assert.deepEqual(flips, {conflict:20, single:8, tied:2});
  console.log(kind, 'one false answer', flips);
}
for (const kind of ['spread','loud','quiet',undefined,'constructor','toString']) {
  assert.throws(() => planner.solve(kind), TypeError);
}
for (const bad of [null,0,'',[],{x:'1'},{source:1},{source:true},{twin:'yes'},
  {blank:'x'},{raw:null}, JSON.parse('{"__proto__":"1"}'),new Map()]) {
  assert.throws(() => planner.solve('impulse', bad), TypeError);
}
console.log('PASS NS16–NS18');
