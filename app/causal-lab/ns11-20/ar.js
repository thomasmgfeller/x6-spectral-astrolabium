// SPDX-License-Identifier: Apache-2.0
// Exploratory AR(1) diagnostics. Frozen before the separate evaluation.
(function(root) {
  'use strict';
  const windows = Object.freeze([24, 64, 128, 256]);
  const version = '1.0.0';
  const cut = x => Math.max(-3.5, Math.min(3.5, x));
  function summarize(a) {
    const avg = a.reduce((s,v) => s + v, 0) / a.length;
    const v = a.map(x => x - avg);
    let sum = 0, squares = 0, biggest = 0;
    for (const x of v) {
      sum += x;
      biggest = Math.max(biggest, Math.abs(sum));
      squares += x*x;
    }
    return { avg, v, squares, cusum:squares ? biggest / Math.sqrt(squares) : null };
  }
  // Within-block centering reduces the effect of slow level changes on lag one.
  function localLag(a, end) {
    let den = 0, num = 0;
    for (let k = end - 128; k < end; k += 16) {
      let m = 0;
      for (let j = k; j < k+16; j++) m += a[j] / 16;
      for (let j = k; j < k+16; j++) {
        const v = a[j] - m;
        den += v*v;
        if (j > k) num += v*(a[j-1] - m);
      }
    }
    return den > 0 ? num/den : null;
  }
  function analyze(values, baseline=512) {
    const r = { version, baseline, ok:false, reasons:[], center:null, scale:null, phi:null,
      innovationScale:null, diagnostics:null, events:[], stopAt:null, stopReason:null };
    function reject(message) { r.reasons.push(message); return r; }
    if (!(Array.isArray(values) || (ArrayBuffer.isView(values) && !(values instanceof DataView))) ||
        !Number.isInteger(baseline) || baseline < 512 || values.length < baseline+128 || values.length > 100000) {
      return reject('Erforderlich sind mindestens 512 Referenzwerte, 128 Prüfwerte und höchstens 100 000 Werte insgesamt.');
    }
    let unit = 0;
    for (let i = 0; i < values.length; i++) {
      if (!Number.isFinite(values[i])) return reject('Ungültiger Messwert am Index ' + i + '.');
      if (i < baseline) unit = Math.max(unit, Math.abs(values[i]));
    }
    if (!unit) return reject('Keine Streuung in der Referenz.');
    const b = baseline, n = b-1, initial = values[0] / unit;
    const ref = summarize(Float64Array.from(values.slice(0, b), x => x/unit - initial));
    const sd = Math.sqrt(ref.squares/n);
    if (!(sd > 0 && sd*unit > 0 && Number.isFinite(sd*unit))) return reject('Referenzstreuung ist null oder numerisch nicht auswertbar.');
    const center = (initial+ref.avg)*unit;
    if (!Number.isFinite(center)) return reject('Referenzmittel ausserhalb des Zahlenbereichs.');
    r.center = center; r.scale = sd*unit;
    const x = ref.v.map(v => v/sd);
    let lhs = 0, rhs = 0;
    for (let i = 1; i < b; i++) {
      lhs += x[i]*x[i-1]; rhs += x[i-1]*x[i-1];
    }
    if (!(rhs > 0 && Number.isFinite(lhs/rhs))) return reject('AR-Koeffizient unbestimmt.');
    const phi = r.phi = lhs/rhs;
    if (Math.abs(phi) > 0.90) return reject('Abhängigkeit zu stark für diese AR(1)-Prüfung.');
    const eps = new Float64Array(n);
    let energy = 0;
    for (let j = 0; j < n; j++) {
      eps[j] = x[j+1] - phi*x[j];
      energy += eps[j]**2;
    }
    const tau = Math.sqrt(energy/(n-1));
    if (!(tau > 0 && r.scale*tau > 0 && Number.isFinite(r.scale*tau))) return reject('Innovationsstreuung ist nicht auswertbar.');
    r.innovationScale = r.scale*tau;
    let maxAbs = 0;
    for (let j = 0; j < n; j++) {
      maxAbs = Math.max(maxAbs, Math.abs(eps[j]/tau));
      eps[j] = cut(eps[j]/tau);
    }
    const fit = summarize(eps), mag = summarize(eps.map(Math.abs));
    if (!fit.squares || !mag.squares) return reject('Referenz enthält zu wenig Variation der Innovationen.');
    let lag = 0, correlation = 0;
    for (let k = 1; k <= 10; k++) {
      let s = 0;
      for (let j = k; j < n; j++) s += fit.v[j]*fit.v[j-k];
      const c = s/fit.squares;
      if (Math.abs(c) > Math.abs(correlation)) { lag = k; correlation = c; }
    }
    r.diagnostics = { lag, correlation, meanChange:fit.cusum, magnitudeChange:mag.cusum, maxAbs };
    if (maxAbs > 6) reject('Extremwert in den Referenzinnovationen.');
    if (Math.abs(correlation) > 3.5/Math.sqrt(n)) reject('Restkorrelation in der Referenz bei Abstand ' + lag + '.');
    if (fit.cusum > 1.7 || mag.cusum > 1.7) reject('Änderung von Lage oder Betrag in der Referenz.');
    if (r.reasons.length) return r;
    r.ok = true;
    const current = Object.create(null);
    function emit(kind,i,score,w) {
      const value = Math.abs(score), direction = Math.sign(score);
      const old = current[kind];
      if (!old || old.direction !== direction || i-old.end > (kind==='level' ? 9 : 1)) {
        current[kind] = {kind,direction,start:i,end:i,peak:i,score:value,window:w};
        r.events.push(current[kind]);
      } else {
        old.end = i;
        if (value > old.score) { old.score = value; old.peak = i; old.window = w; }
      }
    }
    const running = windows.map(w => ({ w, sum:0, norm:Math.sqrt(w + w*w/n) }));
    const z = new Float64Array(values.length - b);
    let prev = x[b-1];
    for (let i = b; i < values.length; i++) {
      const j = i-b, obs = (values[i]/unit-initial-ref.avg)/sd;
      const pred = phi*prev, score = (obs-pred)/tau;
      if (!Number.isFinite(score)) {
        r.stopAt = i; r.stopReason = 'Numerischer Überlauf. Messreihe umskalieren.'; break;
      }
      const penalty = 4*Math.log(1+Math.floor(j/1024));
      const pulse = Math.abs(score) >= Math.sqrt(5.6**2 + penalty);
      prev = pulse ? pred : obs;
      z[j] = pulse ? 0 : cut(score);
      if (j >= 127 && (j+1)%32 === 0) {
        const c = localLag(z,j+1);
        if (c===null || Math.abs(c) > 0.45) {
          r.stopAt = i;
          r.stopReason = c===null ? 'Keine lokale Restvariation.' : 'Neue Restkorrelation in den letzten 128 Werten.';
          break;
        }
      }
      if (pulse) emit('impulse',i,score,1);
      let best = 0, w = 0;
      for (const box of running) {
        box.sum += z[j] - (j >= box.w ? z[j-box.w] : 0);
        if (j+1 < box.w) continue;
        const a = (box.sum - box.w*fit.avg) / box.norm;
        if (Math.abs(a) > Math.abs(best)) { best = a; w = box.w; }
      }
      if (Math.abs(best) >= Math.sqrt(4.55**2 + penalty)) emit('level',i,best,w);
    }
    return r;
  }
  const api = Object.freeze({ analyze, version, windows });
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.X6AR = api;
})(globalThis);
