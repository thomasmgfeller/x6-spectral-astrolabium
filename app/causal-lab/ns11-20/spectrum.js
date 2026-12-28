// SPDX-License-Identifier: Apache-2.0
// Independent replay of the two GWOSC H1 S6 hardware injections. See ARCHIVE.md.
(function (root, make) {
  'use strict';
  const api = make(typeof document === 'object' && document.currentScript
    ? document.currentScript.src : '');
  if (typeof module === 'object' && module.exports) module.exports = api;
  if (root) root.X6Spectrum = api;
})(typeof window === 'object' ? window : null, function (scriptURL) {
  'use strict';
  const pins = new Map([
    ['932197539.80', 'ab920af6cca3915ce2140805c75a1e126d5191f7633732c31cd9c80059a7c541'],
    ['932316845.40', '53c6a7df816789b25fcd2b42b239222d8a77803ff6c24f8da131844b9379a105']
  ]);
  const fs = 4096, size = 256, half = (size - 1) / 2;
  const shifts = [-2, -1.5, -1, -0.5, 0.5, 1];
  const cosine = new Float64Array(size), sine = new Float64Array(size);
  let weight = 0;
  for (let k = 0; k < size; k++) {
    const w = Math.sin(Math.PI * k / (size - 1)) ** 2;
    const angle = (2 * Math.PI * 235 / fs) * (k - half);
    cosine[k] = w * Math.cos(angle);
    sine[k] = w * Math.sin(angle);
    weight += w;
  }

  function check(ok, msg) {
    if (!ok) throw new Error(msg);
  }

  // Output in archive.json is rounded to 11 significant digits.
  function same(actual, recorded) {
    return Number.isFinite(actual) && Number.isFinite(recorded) &&
      Math.abs(actual - recorded) <= 1e-9 * Math.abs(actual);
  }

  function comparePeak(x, target, shift, result) {
    let best = -1, index = -1, count = 0;
    for (let j = 0; j <= x.length - size; j++) {
      const delta = (j + half) / fs - target - shift;
      if (delta < -0.125 || delta >= 0.125) continue;
      count++;
      let re = 0, im = 0;
      for (let k = 0; k < size; k++) {
        re += x[j + k] * cosine[k];
        im += x[j + k] * sine[k];
      }
      const amp = 2 * Math.hypot(re, im) / weight;
      if (amp > best) { best = amp; index = j; }
    }
    check(count === 1024 && result && shift === result.shift_s && index === result.index &&
      same((index + half) / fs - target, result.offset_s) && same(best, result.amplitude),
      'Das 235-Hz-Maximum weicht bei Versatz ' + shift + ' s vom Archiv ab.');
    return best;
  }

  async function verify(record) {
    check(record && pins.has(record.id) && record.file === 'H1-' + record.id + '.json' &&
      record.sha256 === pins.get(record.id), 'Unbekannte H1-Aufnahme.');
    check(globalThis.crypto && globalThis.crypto.subtle,
      'Die SHA-256-Prüfung benötigt HTTPS oder localhost.');
    const path = '../../causal-stability/hanford-data/' + record.file;
    const response = await fetch(scriptURL ? new URL(path, scriptURL).href : path);
    check(response.ok, 'Die H1-Aufnahme konnte nicht geladen werden.');
    const bytes = await response.arrayBuffer();
    const hash = new Uint8Array(await globalThis.crypto.subtle.digest('SHA-256', bytes));
    const hex = Array.from(hash, b => b.toString(16).padStart(2, '0')).join('');
    check(hex === pins.get(record.id), 'Die H1-Prüfsumme stimmt nicht überein.');
    const data = JSON.parse(new TextDecoder().decode(bytes));
    // Subtract whole seconds before adding fractions to preserve GPS precision.
    const [sec, fraction] = data.catalog.gps.split('.');
    const target = Number(sec) - data.window_gps_start + Number('0.' + fraction);
    check(data.catalog.gps === record.id && data.detector === 'H1' && data.run === 'S6' &&
      data.sample_rate_hz === fs && record.sample_rate_hz === fs && target === record.target_s &&
      data.strain.length === 16384 && data.strain.every(Number.isFinite) &&
      data.strain_sha256_float64_le === record.signal_sha256 && record.signal_sha256 === record.block_sha256,
      'Die H1-Metadaten stimmen nicht überein.');
    const s = record.spectrum;
    check(s && Array.isArray(s.controls) && s.controls.length === shifts.length,
      'Die Kontrollbereiche sind unvollständig.');
    const peak = comparePeak(data.strain, target, 0, s.target);
    const controls = shifts.map((shift, i) => comparePeak(data.strain, target, shift, s.controls[i]));
    check(same(peak / Math.max(...controls), s.ratio), 'Das Verhältnis weicht vom Archiv ab.');
    return true;
  }

  return Object.freeze({verify});
});
