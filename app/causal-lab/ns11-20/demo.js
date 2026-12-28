// SPDX-License-Identifier: Apache-2.0
// Illustrative examples, selected for teaching and excluded from the benchmark.
// All four share seed 0x4e533230 ("NS20") and the same Gaussian innovations.
// Zero-based indices, reference [0, 512), monitoring [512, 1536).
(function(root) {
  'use strict';
  function generate(kind) {
    if (!['null', 'mix', 'switch', 'periodic'].includes(kind)) {
      throw new RangeError('Unbekanntes Beispiel.');
    }
    let seed = 0x4e533230;
    function uniform() {
      seed ^= seed << 13;
      seed ^= seed >>> 17;
      seed ^= seed << 5;
      return ((seed >>> 0) + 0.5) / 4294967296;
    }
    let x = 0;
    return Array.from({length:1536}, (_, i) => {
      // Box–Muller, unit marginal variance including the initial draw.
      const z = Math.sqrt(-2 * Math.log(uniform())) * Math.cos(2 * Math.PI * uniform());
      const phi = i === 0 ? 0 : kind === 'switch' ? (i < 512 ? 0 : 0.7) : 0.3;
      x = phi * x + Math.sqrt(1 - phi * phi) * z;
      if (kind === 'periodic') return Math.sin(2 * Math.PI * i / 16) + 0.05 * x;
      // Add to observations only. The latent process stays paired with 'null'.
      if (kind === 'mix') {
        if (i === 640) return x + 10;
        if (i === 1350) return x - 10;
        if (i >= 850 && i < 1042) return x + 0.8; // 192 samples, last index 1041.
      }
      return x;
    });
  }
  const api = Object.freeze({generate});
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.X6Demo = api;
})(globalThis);
