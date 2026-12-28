// SPDX-License-Identifier: Apache-2.0
// X6 Causal Lab / NS · explicit reference, causal trailing windows, no external dependencies.
(function (root, make) {
  'use strict';
  const api = make();
  if (typeof module === 'object' && module.exports) module.exports = api;
  if (root) root.X6Signal = api;
})(typeof window === 'object' ? window : null, function () {
  'use strict';

  const version = '1.0.0';
  const windows = Object.freeze([24, 64, 128, 256]);
  const thresholds = Object.freeze({ impulse: 6, level: 3.8, spread: 4.4 });
  const clip = z => Math.max(-3, Math.min(3, z));

  function median(array) {
    array.sort((a, b) => a - b);
    const i = array.length >> 1;
    return array.length % 2 ? array[i] : array[i - 1] / 2 + array[i] / 2;
  }

  function sd(sum, squares, n) {
    return Math.sqrt(Math.max(0, (squares - sum * sum / n) / (n - 1)));
  }

  function detect(values, baseline = 128) {
    if (!(Array.isArray(values) || (ArrayBuffer.isView(values) && !(values instanceof DataView)))) {
      throw new Error('Ein eindimensionales Feld mit Zahlen wird benötigt.');
    }
    const n = values.length;
    if (!Number.isInteger(n) || n > 1000000) {
      throw new Error('Bitte höchstens 1 000 000 Messwerte pro Reihe verwenden.');
    }
    if (!Number.isInteger(baseline) || baseline < 32 || baseline >= n) {
      throw new Error('Mindestens 32 Referenzwerte und ein weiterer Prüfwert sind nötig. Die Referenzlänge muss ganzzahlig sein.');
    }
    for (let i = 0; i < n; ++i) {
      if (!Number.isFinite(values[i])) {
        throw new Error('Fehlender oder ungültiger Messwert am Index ' + i + '.');
      }
    }
    const reference = Array.from(values.slice(0, baseline));
    const center = median(reference);
    const scale = 1.4826 * median(reference.map(v => Math.abs(v - center)));
    if (!(scale > 0 && Number.isFinite(scale))) {
      throw new Error('Die Referenzstreuung ist null oder numerisch unbrauchbar. Bitte eine geeignete Referenz wählen.');
    }
    function normal(v) {
      const z = (v - center) / scale;
      if (!Number.isFinite(z)) throw new Error('Zahlenbereich überschritten. Bitte die Messwerte gemeinsam umskalieren.');
      return z;
    }
    let sum = 0, squares = 0;
    for (let i = 0; i < baseline; ++i) {
      const x = clip(normal(values[i]));
      sum += x;
      squares += x * x;
    }
    const refMean = sum / baseline;
    const refSd = sd(sum, squares, baseline);
    if (!(refSd > 0)) throw new Error('Die Referenz ist numerisch nicht auswertbar.');

    const events = [];
    const recent = Object.create(null);
    function alarm(kind, index, signedScore, width) {
      const score = Math.abs(signedScore);
      if (score < thresholds[kind]) return;
      const direction = Math.sign(signedScore);
      const loud = kind === 'impulse';
      const last = recent[kind];
      if (!last || last.direction !== direction || index - last.end > (loud ? 1 : 9)) {
        const event = {
          type: loud ? 'loud' : 'quiet', kind, direction,
          start: index, end: index, peak: index, score, window: width, firstWindow: width, hits: 1
        };
        events.push(event);
        recent[kind] = event;
      } else {
        last.end = index;
        ++last.hits;
        if (score > last.score) {
          last.peak = index;
          last.score = score;
          last.window = width;
        }
      }
    }

    const rings = windows.map(w => ({
      w, sum: 0, squares: 0,
      levelFactor: 1 / (Math.max(0.75, refSd) * Math.sqrt(1 / w + 1 / baseline)),
      spreadFactor: Math.sqrt(2 / (1 / (w - 1) + 1 / (baseline - 1)))
    }));
    // 257 slots guarantee that a write cannot overwrite the oldest required sample.
    const ring = new Float64Array(windows[windows.length - 1] + 1);
    for (let i = baseline; i < n; ++i) {
      const z = normal(values[i]), x = clip(z);
      alarm('impulse', i, z, 1);
      ring[i % ring.length] = x;
      let level = 0, spread = 0, lw = 0, sw = 0;
      for (const item of rings) {
        const w = item.w;
        const old = i - w >= baseline ? ring[(i - w) % ring.length] : 0;
        item.sum += x - old;
        item.squares += x * x - old * old;
        if (i - baseline + 1 < w) continue;
        const m = (item.sum / w - refMean) * item.levelFactor;
        const ratio = sd(item.sum, item.squares, w) / refSd;
        const s = Math.log(Math.max(0.01, ratio)) * item.spreadFactor;
        if (Math.abs(m) > Math.abs(level)) { level = m; lw = w; }
        if (Math.abs(s) > Math.abs(spread)) { spread = s; sw = w; }
      }
      alarm('level', i, level, lw);
      alarm('spread', i, spread, sw);
    }
    return { version, baseline, center, scale, quietReady: n - baseline >= windows[0], events };
  }

  return Object.freeze({ detect, version, windows, thresholds });
});
