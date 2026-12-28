// SPDX-License-Identifier: Apache-2.0
// Strict numeric import and curated synthetic demonstrations for X6 Causal Lab.
(function (root, make) {
  'use strict';
  const api = make();
  if (typeof module === 'object' && module.exports) module.exports = api;
  if (root) root.X6IO = api;
})(typeof window === 'object' ? window : null, function () {
  'use strict';
  const formats = new Map([['single', null], ['csv', ','], ['semi', ';'], ['tab', '\t']]);
  const first = new Set(['zeit', 'time', 'index', 't', 'timestamp', 'zeitstempel', 'sample']);
  const last = new Set(['wert', 'value', 'signal', 'messwert', 'amplitude', 'y']);
  const limit = 100000;

  function numeric(raw, line, allowComma) {
    const normalized = allowComma ? raw.replace(',', '.') : raw;
    if (!/^[+-]?(?:[0-9]+(?:\.[0-9]+)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?$/.test(normalized)) {
      throw new Error('Zeile ' + line + ' enthält keine gültige Zahl. Bitte das gewählte Format prüfen.');
    }
    const v = Number(normalized);
    if (!Number.isFinite(v) || (v === 0 && /[1-9]/.test(normalized.split(/[eE]/)[0]))) {
      throw new Error('Zahl ausserhalb des darstellbaren Bereichs in Zeile ' + line + '.');
    }
    return v;
  }

  function checkTimes(t, offset) {
    if (t.length < 2) return;
    const step = (t[t.length - 1] - t[0]) / (t.length - 1);
    if (!(step > 0 && Number.isFinite(step))) {
      throw new Error('Die Zeitspanne ist numerisch nicht auswertbar.');
    }
    // Allow binary rounding of equally spaced decimal timestamps, capped at
    // 0.1% of a step even for timestamps with a large absolute origin.
    const magnitude = Math.max(Math.abs(t[0]), Math.abs(t[t.length - 1]));
    const tolerance = Math.min(step * 0.001, Math.max(1e-9 * step, 8 * Number.EPSILON * magnitude));
    for (let i = 1; i < t.length; ++i) {
      if (Math.abs(t[i] - t[i - 1] - step) > tolerance) {
        throw new Error('Ungleichmässige Zeitabstände. Bitte das Zeitraster prüfen, unter anderem bei Zeile ' + (i + offset) + '.');
      }
    }
  }

  function parse(text, format) {
    if (typeof text !== 'string') throw new Error('Bitte Text mit numerischen Messwerten wählen.');
    if (!formats.has(format)) throw new Error('Unbekanntes Datenformat.');
    const delimiter = formats.get(format);
    const rows = text.replace(/^\uFEFF/, '').split(/\r\n?|\n/, limit + 3);
    if (rows[rows.length - 1] === '') rows.pop();
    if (rows.length > limit + 1) throw new Error('Höchstens 100 000 Messwerte sind zulässig.');
    const values = [], times = delimiter === null ? null : [];
    let offset = 1;
    for (let j = 0; j < rows.length; ++j) {
      const row = rows[j];
      const parts = delimiter === null ? [row] : row.split(delimiter, 3);
      if (parts.length !== (times ? 2 : 1) || parts.some(p => /[^\S ]/u.test(p) || !p.trim())) {
        throw new Error('Leere Zeile, fehlendes Feld oder falsche Spaltenzahl in Zeile ' + (j + 1) + '.');
      }
      const cells = parts.map(p => p.trim());
      if (j === 0 && last.has(cells[cells.length - 1].toLowerCase()) &&
          (!times || first.has(cells[0].toLowerCase()))) {
        offset = 2;
        continue;
      }
      if (values.length >= limit) throw new Error('Höchstens 100 000 Messwerte sind zulässig.');
      if (times) {
        const t = numeric(cells[0], j + 1, format !== 'csv');
        if (times.length && t <= times[times.length - 1]) {
          throw new Error('Die Zeit muss streng ansteigen. Bitte Zeile ' + (j + 1) + ' prüfen.');
        }
        times.push(t);
      }
      values.push(numeric(cells[cells.length - 1], j + 1, format !== 'csv'));
    }
    if (!values.length) throw new Error('Es fehlen numerische Messwerte.');
    if (times) checkTimes(times, offset);
    return { values, times };
  }

  // Curated illustrations only. Same xorshift32 / Box-Muller innovations in
  // all three examples. Neither validation data nor performance evidence.
  // At B=128 the mix adds isolated impulses and a 160-sample mean shift.
  // The noise example should elicit abstention from the reference guard.
  function demo(kind) {
    if (!['mix', 'null', 'noise'].includes(kind)) throw new Error('Unbekannte Vorführung.');
    let state = 0x58464c41;
    function uniform() {
      state ^= state << 13;
      state ^= state >>> 17;
      state ^= state << 5;
      return ((state >>> 0) + 0.5) / 4294967296;
    }
    const y = [];
    for (let i = 0; i < 640; ++i) {
      const z = Math.sqrt(-2 * Math.log(uniform())) * Math.cos(2 * Math.PI * uniform());
      y.push(kind === 'noise' && i ? 0.8 * y[i - 1] + 0.6 * z : z);
    }
    if (kind === 'mix') {
      y[184] += 10;
      y[544] -= 10;
      for (let i = 280; i < 440; ++i) y[i] += 0.8;
    }
    return y;
  }
  return Object.freeze({ parse, demo });
});
