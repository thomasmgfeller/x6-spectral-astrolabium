// SPDX-License-Identifier: Apache-2.0
// Browser export and deterministic Node replay share the same calculation.
(function (root, factory) {
  'use strict';
  if (typeof module !== 'object' || !module.exports) {
    root.X6Report = factory(root.X6IO, root.X6AR, root.X6Caution, root.X6Plan);
    return;
  }
  const {create} = factory(require('../io.js'), require('./ar.js'), require('./caution.js'), require('./planner.js'));
  const {deepStrictEqual} = require('node:assert/strict');
  function verify(report) {
    if (!report || report.schema !== 'x6.ns20/1') throw new Error('Unbekanntes Berichtsschema.');
    const expected = create(report.input, report.selected, report.answers);
    // JSON represents -0 as 0. Compare exactly at the serialization boundary.
    deepStrictEqual(report, JSON.parse(JSON.stringify(expected)), 'Abweichung bei der Neuberechnung.');
  }
  module.exports = Object.freeze({create, verify});
  if (require.main === module) {
    if (process.argv.length !== 3) {
      console.error('Aufruf mit node replay.js DATEI.json');
      process.exitCode = 1;
      return;
    }
    try {
      verify(JSON.parse(require('node:fs').readFileSync(process.argv[2], 'utf8')));
      console.log('PASS · Bericht rechnerisch konsistent. Herkunft und Echtheit bleiben ungeprüft.');
    } catch {
      // Never print input, parser snippets, assertion diffs or file paths.
      console.error('FAIL · Bericht unlesbar, ungültig oder abweichend von der Neuberechnung.');
      process.exitCode = 1;
    }
  }
})(globalThis, function (io, ar, cautionModel, planner) {
  'use strict';
  const record = value => Object.prototype.toString.call(value) === '[object Object]';
  function create(input, selected = null, answers = {}) {
    if (!record(input) || Object.keys(input).length !== 3 ||
        !['text','format','baseline'].every(key => Object.prototype.hasOwnProperty.call(input, key)) ||
        typeof input.text !== 'string' || !['single','csv','semi','tab'].includes(input.format) ||
        !Number.isFinite(input.baseline)) throw new Error('Ungültige Eingabefelder.');
    if (!record(answers)) throw new Error('Ungültiges Antwortformat.');
    const {text, format, baseline} = input;
    const {values} = io.parse(text, format);
    const analysis = ar.analyze(values, baseline);
    const caution = cautionModel.check(values, baseline, analysis);
    let plan = null;
    if (selected === null) {
      if (Object.keys(answers).length) throw new Error('Antworten brauchen eine ausgewählte Meldung.');
    } else {
      if (!analysis.ok || analysis.stopAt !== null || !Number.isInteger(selected) ||
          selected < 0 || selected >= analysis.events.length) throw new Error('Meldung nicht auswählbar.');
      plan = planner.solve(analysis.events[selected].kind, answers);
    }
    return {schema:'x6.ns20/1', input:{text, format, baseline}, analysis, caution, selected, answers:{...answers}, plan};
  }
  return Object.freeze({create});
});
