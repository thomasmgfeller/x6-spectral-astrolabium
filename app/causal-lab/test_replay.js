// SPDX-License-Identifier: Apache-2.0
'use strict';
const assert = require('node:assert/strict');
const { verify } = require('./replay.js');
const io = require('./io.js');
const G = require('./guard.js');
const S = require('./signal.js');
const M = require('./model.js');
const L = require('./language.js');
const base = { schema: 'x6.causal-lab/1', version: '1.0.0' };
const clone = data => JSON.parse(JSON.stringify(data));
let rejected = 0;
function bad(data, change) {
  const r = clone(data);
  change(r);
  assert.throws(() => verify(r));
  ++rejected;
}
function fixture(source, confirmed = null) {
  const values = io.demo(source === 'own' ? 'mix' : source);
  const guard = G.check(values), reasons = guard.reasons.slice();
  if (confirmed === false) reasons.push('Stabile Bedingungen und annähernd unabhängiges Rauschen sind ungeklärt.');
  return clone({ ...base, area: 'signal', source, baseline: 128, values,
    times: source === 'own' ? values.map((_, i) => i / 10) : null, conditionsConfirmed: confirmed, guard, reasons,
    observation: reasons.length ? null : S.detect(values), thresholds: S.thresholds, windows: S.windows,
    scope: 'Exploratory only. Indices start at 0. No causal attribution.' });
}
const mix = fixture('mix'), noise = fixture('noise'), own = fixture('own', true), held = fixture('own', false);
for (const report of [mix, fixture('null'), noise, own, held]) verify(report);
assert.match(verify(noise), /Enthaltung/);
assert.match(verify(held), /Enthaltung/);
bad(mix, r => r.values[600] += 0.1);
bad(mix, r => r.guard.ok = false);
bad(mix, r => r.thresholds.level += 0.00001);
bad(mix, r => r.observation.events.pop());
bad(mix, r => r.observation.events[0].start += 1e-12);
bad(mix, r => r.observation.events[0].score += 0.1);
bad(mix, r => r.observation.events[1].direction *= -1);
bad(mix, r => r.scope = 'freigegeben');
bad(mix, r => r.version = '0.0.1');
bad(mix, r => r.extra = 1);
bad(own, r => r.values[1] = 77);
bad(own, r => r.times[99] += 0.1);
bad(own, r => r.conditionsConfirmed = false);
bad(held, r => r.observation = mix.observation);
bad(noise, r => r.reasons = []);
bad(noise, r => r.observation = mix.observation);
const rounded = clone(mix);
rounded.observation.events[0].score += 1e-13;
verify(rounded);

function bridges(state, origin = null, history = []) {
  const result = M.solve(state);
  return clone({ ...base, area: 'bridges', assumptions: 'N262–N264, 4 stems, 3 edges, connected, d=4.80, max |R| < 25000',
    edges: M.edges, state, origin, history, result,
    change: result.status === 'conflict' ? null : { remove: 'BD', add: 'AD', ...M.intervene(state, 4, 2) } });
}
const q = bridges('1??1??'), conflict = bridges('11?1??');
const origin = L.parse('A und B sind verbunden. B–C ist vorhanden. B–D ist unbekannt.');
const answered = bridges('1??11?', origin, [{ edge: 'BD', from: '?', to: '1' }]);
for (const r of [q, conflict, answered, bridges('??????'), bridges('001?1?')]) verify(r);
bad(q, r => r.result.status = 'pass');
bad(q, r => r.result.next = [1]);
bad(q, r => r.change.rows.pop());
bad(q, r => r.change.status = 'pass');
bad(q, r => r.edges.reverse());
bad(conflict, r => r.result.conflict = []);
bad(conflict, r => r.change = q.change);
bad(answered, r => r.history[0].from = '0');
bad(answered, r => r.history[0].to = '0');
bad(answered, r => r.origin.text = 'AB fehlt.');
bad(answered, r => r.origin.fields[1].value = '0');
bad(answered, r => r.change.rows[0].after = '111111');
bad(answered, r => r.assumptions = 'd=5');
console.log('PASS · replay · language, history, intervention, alarm, abstention · ' + rejected + ' altered reports rejected');
