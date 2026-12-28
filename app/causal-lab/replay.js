#!/usr/bin/env node
// SPDX-License-Identifier: Apache-2.0
// node replay.js X6-Signal.json   or   node replay.js X6-Bruecken.json
// Recomputes export consistency with the local v1 models, not origin or authenticity.
// Own input is already numeric. Raw file, sampling conditions and human confirmation
// cannot be verified independently. A coherent replacement can also pass.
'use strict';
const fs = require('node:fs');
const io = require('./io.js');
const guard = require('./guard.js');
const detector = require('./signal.js');
const model = require('./model.js');
const common = { schema: 'x6.causal-lab/1', version: '1.0.0' };
const floatKeys = new Set(['lag1', 'maxCorrelation', 'trend', 'spreadChange', 'score', 'scale', 'center']);
function ensure(ok, msg) {
  if (!ok) throw new Error(msg);
}

// Only computed real-valued fields and regenerated demo values tolerate rounding.
// Every decision, threshold, index, string, field set and array order must match.
function compare(actual, expected, path = 'Bericht', floating = false) {
  if (actual === expected) return;
  if (floating && Number.isFinite(actual) && Number.isFinite(expected)) {
    const floor = path.startsWith('Bericht.values.') ? 1 : 0;
    if (Math.abs(actual - expected) <= 1e-12 * Math.max(floor, Math.abs(actual), Math.abs(expected))) return;
  }
  const msg = 'Abweichung in ' + path;
  ensure(expected !== null && actual !== null && typeof expected === 'object' &&
    typeof actual === 'object' && Array.isArray(actual) === Array.isArray(expected), msg);
  const keys = Object.keys(expected);
  ensure(Object.keys(actual).length === keys.length, msg + ' (Feldzahl)');
  for (const k of keys) {
    ensure(Object.prototype.hasOwnProperty.call(actual, k), msg + '.' + k);
    compare(actual[k], expected[k], path + '.' + k, floatKeys.has(k) || path === 'Bericht.values');
  }
}

function signal(r) {
  const { source, values, times, baseline, conditionsConfirmed } = r;
  const own = source === 'own';
  ensure(Array.isArray(values) && values.length <= 100000 && values.every(Number.isFinite) &&
    Number.isInteger(baseline) && baseline >= 128 && baseline < values.length, 'Ungültige Messreihe oder Referenzlänge.');
  let lo = values[0], hi = values[0];
  for (const x of values) { lo = Math.min(lo, x); hi = Math.max(hi, x); }
  ensure(Number.isFinite(hi - lo), 'Ungültiger Wertebereich.');
  ensure(own ? typeof conditionsConfirmed === 'boolean' : conditionsConfirmed === null, 'Bestätigung ungültig.');
  if (times !== null) {
    ensure(own && Array.isArray(times) && times.length === values.length && times.every(Number.isFinite),
      'Ungültige Zeitachse.');
    io.parse(times.map((t, i) => t + ',' + values[i]).join('\n'), 'csv');
  }
  const quality = guard.check(values, baseline);
  const reasons = quality.reasons.slice();
  if (own && !conditionsConfirmed) reasons.push('Stabile Bedingungen und annähernd unabhängiges Rauschen sind ungeklärt.');
  const observation = reasons.length ? null : detector.detect(values, baseline);
  compare(r, {
    ...common, area: 'signal', source, baseline, values: own ? values : io.demo(source),
    times, conditionsConfirmed, guard: quality, reasons, observation,
    thresholds: detector.thresholds, windows: detector.windows,
    scope: 'Exploratory only. Indices start at 0. No causal attribution.'
  });
  return observation ? 'Signal · ' + observation.events.length + ' Abschnitte' : 'Signal · Enthaltung';
}

function bridges(r) {
  const { state, history } = r;
  const result = model.solve(state);
  const origin = r.origin === null ? null : require('./language.js').parse(r.origin.text);
  ensure(Array.isArray(history), 'Verlauf fehlt.');
  let first = state.split('');
  // The initial template is implicit. Undo each answer and verify the previous value.
  for (let j = history.length - 1; j >= 0; --j) {
    const { edge, from, to } = history[j];
    const i = model.edges.indexOf(edge);
    ensure(i >= 0 && ['?', '0', '1'].includes(from) && to === first[i], 'Unstimmiger Verlauf bei Schritt ' + (j + 1));
    compare(history[j], { edge, from, to }, 'Verlauf.' + j);
    first[i] = from;
  }
  first = first.join('');
  ensure(origin ? first === origin.state : ['1??1??', '001?1?', '1??11?', '11?1??', '??????'].includes(first),
    'Startzustand passt weder zur übernommenen Eingabe noch zur Vorlage.');
  let change = null;
  if (result.status !== 'conflict') {
    ensure(r.change && typeof r.change === 'object', 'Angaben zum Eingriff fehlen.');
    const { remove, add } = r.change;
    change = { remove, add, ...model.intervene(state, model.edges.indexOf(remove), model.edges.indexOf(add)) };
  }
  compare(r, {
    ...common, area: 'bridges', assumptions: 'N262–N264, 4 stems, 3 edges, connected, d=4.80, max |R| < 25000',
    edges: model.edges, state, origin, history, result, change
  });
  return 'Brücken · ' + result.status + (change ? ' · Eingriff ' + change.status : '');
}

function verify(report) {
  ensure(report && report.schema === common.schema && report.version === common.version, 'Unbekanntes Schema oder Version.');
  if (report.area === 'signal') return signal(report);
  if (report.area === 'bridges') return bridges(report);
  throw new Error('Unbekannter Prüfbereich.');
}
module.exports = { verify };
if (require.main === module) {
  try {
    ensure(process.argv.length === 3, 'Aufruf mit node replay.js PFAD');
    const input = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
    console.log('PASS · ' + verify(input) + ' · rechnerisch konsistent. Herkunft und Echtheit bleiben ungeprüft.');
  } catch (e) {
    console.error('FAIL · ' + e.message);
    process.exitCode = 1;
  }
}
