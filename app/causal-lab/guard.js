// SPDX-License-Identifier: Apache-2.0
// Exploratory eligibility screen for the reference only. No access to later observations.
(function (root, make) {
  'use strict';
  const api = make();
  if (typeof module === 'object' && module.exports) module.exports = api;
  if (root) root.X6Guard = api;
})(typeof window === 'object' ? window : null, function () {
  'use strict';

  function median(a) {
    a.sort((p, q) => p - q);
    const k = a.length >> 1;
    return a.length % 2 ? a[k] : a[k - 1] / 2 + a[k] / 2;
  }

  function centre(input) {
    // Subtract the first observation first to keep constant sequences exactly zero.
    const d = input.map(x => x - input[0]);
    const mean = d.reduce((total, x) => total + x, 0) / d.length;
    let total = 0, peak = 0, energy = 0;
    for (let i = 0; i < d.length; ++i) {
      d[i] -= mean;
      total += d[i];
      peak = Math.max(peak, Math.abs(total));
      energy += d[i] * d[i];
    }
    return { d, energy, change: energy > 0 ? peak / Math.sqrt(energy) : 0 };
  }

  function check(values, baseline = 128) {
    const deny = reason => ({
      ok: false, reasons: [reason], lag1: null, maxLag: null,
      maxCorrelation: null, trend: null, spreadChange: null
    });
    if (!(Array.isArray(values) || (ArrayBuffer.isView(values) && !(values instanceof DataView)))) {
      return deny('Bitte eine eindimensionale Messreihe verwenden.');
    }
    if (!Number.isInteger(baseline) || baseline < 128 || baseline > values.length || baseline > 1000000) {
      return deny('Mindestens 128 vorhandene Referenzwerte sind für die Qualitätsprüfung nötig.');
    }
    const ref = Array.from(values.slice(0, baseline));
    if (ref.some(v => !Number.isFinite(v))) return deny('Die Referenz enthält ungültige Messwerte.');
    const m = median(ref.slice());
    const scale = 1.4826 * median(ref.map(v => Math.abs(v - m)));
    if (!Number.isFinite(scale) || scale <= 0) return deny('Die Referenz besitzt keine auswertbare robuste Streuung.');
    const y = ref.map(v => (v - m) / scale);
    if (y.some(v => !Number.isFinite(v))) return deny('Die Referenz überschreitet den Zahlenbereich.');
    const bounded = y.map(x => Math.max(-3, Math.min(3, x)));
    const { d, energy, change: trend } = centre(bounded);
    if (!(energy > 0)) return deny('Zu wenig Streuung in der Referenz.');
    const spreadChange = centre(bounded.map(Math.abs)).change;
    let lag1 = 0, maxCorrelation = 0, maxLag = 1;
    for (let lag = 1; lag <= 8; ++lag) {
      let s = 0;
      for (let i = lag; i < baseline; ++i) s += d[i] * d[i - lag];
      const r = s / energy;
      if (lag === 1) lag1 = r;
      if (Math.abs(r) > Math.abs(maxCorrelation)) { maxLag = lag; maxCorrelation = r; }
    }
    const reasons = [];
    if (Math.abs(maxCorrelation) > 3.3 / Math.sqrt(baseline)) {
      reasons.push('Zeitliche Abhängigkeit in der Referenz bei einem Abstand von ' + maxLag +
        (maxLag === 1 ? ' Abtastschritt.' : ' Abtastschritten.'));
    }
    if (trend > 1.65) reasons.push('Der mittlere Pegel der Referenz wirkt instabil.');
    if (spreadChange > 1.65) reasons.push('Die Ausschläge in der Referenz ändern sich systematisch.');
    return { ok: reasons.length === 0, reasons, lag1, maxLag, maxCorrelation, trend, spreadChange };
  }

  return Object.freeze({ check, version: '1.0.0' });
});
