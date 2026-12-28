// SPDX-License-Identifier: Apache-2.0
// X6 Causal Lab · N262–264 · only the four-stem direct-bridge family.
(function (root) {
  'use strict';

  const edges = Object.freeze(['AB', 'AC', 'AD', 'BC', 'BD', 'CD']);
  const vertices = ['A', 'B', 'C', 'D'];
  const indices = edges.map((_, i) => i);

  function checkState(state) {
    if (typeof state !== 'string' || state.length !== 6 || /[^01?]/.test(state)) {
      throw new TypeError('Sechs Angaben aus 0, 1 oder ? in der Reihenfolge AB AC AD BC BD CD erwartet.');
    }
  }

  // Construct the model space from first principles, independently of the UI.
  function isTree(bits) {
    const contacts = edges.filter((_, i) => bits[i] === '1');
    if (contacts.length !== 3) return false;
    const reached = new Set(['A']);
    for (let layer = 0; layer < 3; layer++) {
      for (const [u, v] of contacts) {
        if (reached.has(u) || reached.has(v)) reached.add(u).add(v);
      }
    }
    return reached.size === vertices.length;
  }

  const trees = Object.freeze(Array.from({ length: 64 }, (_, i) =>
    i.toString(2).padStart(6, '0')).filter(isTree));

  // N263. The degree criterion is exact here. Rounded peaks are display data.
  const paths = new Set(trees.filter(tree =>
    vertices.every(v => edges.filter((e, i) => tree[i] === '1' && e.includes(v)).length <= 2)
  ));

  function peak(tree) {
    if (!trees.includes(tree)) throw new TypeError('Vollständiger Baum erwartet.');
    return paths.has(tree) ? 22324.012998342 : 30449.403203952;
  }

  function consistent(state) {
    return trees.filter(tree => indices.every(i => state[i] === '?' || state[i] === tree[i]));
  }

  function verdict(pathCount, starCount) {
    if (pathCount) return starCount ? 'open' : 'pass';
    return starCount ? 'fail' : 'conflict';
  }

  // Find one minimum-cardinality contradiction; no automatic input repair.
  function contradiction(state) {
    const supplied = indices.filter(i => state[i] !== '?');
    let best = supplied;
    for (let mask = 1; mask < (1 << supplied.length); mask++) {
      const subset = supplied.filter((_, j) => mask & (1 << j));
      if (subset.length >= best.length) continue;
      if (!trees.some(tree => subset.every(i => tree[i] === state[i]))) best = subset;
    }
    return best;
  }

  // Optimize the worst-case number of binary queries needed for the verdict,
  // not the number required to reconstruct a unique labelled tree.
  const cache = new Map();
  function plan(worlds) {
    const key = worlds.join(',');
    if (cache.has(key)) return cache.get(key);
    if (worlds.every(t => paths.has(t)) || worlds.every(t => !paths.has(t))) {
      return { depth: 0, next: [] };
    }
    let depth = Infinity, next = [];
    for (const i of indices) {
      const yes = worlds.filter(t => t[i] === '1');
      const no = worlds.filter(t => t[i] === '0');
      if (!yes.length || !no.length) continue;
      const cost = 1 + Math.max(plan(yes).depth, plan(no).depth);
      if (cost < depth) {
        next = [];
        depth = cost;
      }
      if (cost === depth) next.push(i);
    }
    const result = { depth, next };
    cache.set(key, result);
    return result;
  }

  function solve(state) {
    checkState(state);
    const worlds = consistent(state);
    const good = worlds.filter(t => paths.has(t));
    const bad = worlds.filter(t => !paths.has(t));
    const { depth, next } = plan(worlds);
    return {
      status: verdict(good.length, bad.length),
      paths: good, stars: bad, depth, next: next.slice(),
      conflict: worlds.length ? [] : contradiction(state)
    };
  }

  // Abduction by enumeration, one fixed intervention, then re-evaluation in
  // EVERY compatible world. Conditions on the old world do not fix changed edges.
  function intervene(state, removeIndex, addIndex) {
    checkState(state);
    if (!indices.includes(removeIndex) || !indices.includes(addIndex)) {
      throw new RangeError('Brückenindex von 0 bis 5 erwartet.');
    }
    const good = [], bad = [];
    const rows = consistent(state).map(before => {
      const invalid = reason => ({ before, after: null, status: 'invalid', reason });
      if (removeIndex === addIndex) return invalid('same');
      if (before[removeIndex] !== '1') return invalid('missing');
      if (before[addIndex] !== '0') return invalid('present');
      const changed = before.split('');
      changed[removeIndex] = '0';
      changed[addIndex] = '1';
      const after = changed.join('');
      if (!trees.includes(after)) return invalid('disconnected');
      const pass = paths.has(after);
      (pass ? good : bad).push(after);
      return { before, after, status: pass ? 'pass' : 'fail', reason: null };
    });
    const valid = good.length + bad.length;
    const invalid = rows.length - valid;
    return {
      status: invalid ? 'invalid' : verdict(good.length, bad.length),
      rows, valid, invalid, paths: good, stars: bad
    };
  }

  const api = Object.freeze({ edges, trees, solve, peak, intervene });
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.X6Model = api;
})(globalThis);
