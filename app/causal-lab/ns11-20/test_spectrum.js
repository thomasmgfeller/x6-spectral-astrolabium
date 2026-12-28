// SPDX-License-Identifier: Apache-2.0
// Offline checks for both module formats. Node 18+ supplies Web Crypto via node:crypto.
'use strict';
const assert = require('node:assert/strict');
const {webcrypto} = require('node:crypto');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const records = require('./archive.json').hanford;
const source = fs.readFileSync(require.resolve('./spectrum.js'), 'utf8');
const base = 'https://example.invalid/x6/app/';
const relative = '../../causal-stability/hanford-data/';
const absolute = base + 'causal-stability/hanford-data/';

async function run() {
  assert.deepEqual(records.map(r => r.id), ['932197539.80', '932316845.40']);
  let rejected = 0;
  async function deny(promise, reason) {
    await assert.rejects(promise, reason);
    rejected++;
  }
  for (const record of records) {
    const file = 'H1-' + record.id + '.json';
    const bytes = fs.readFileSync(path.resolve(__dirname, relative, file));
    function request(prefix) {
      return async url => {
        assert.equal(url, prefix + file);
        return {ok: true, arrayBuffer: async () => Uint8Array.from(bytes).buffer};
      };
    }
    const browser = {
      window: {}, document: {currentScript: {src: base + 'causal-lab/ns11-20/spectrum.js'}},
      URL, TextDecoder, crypto: webcrypto, fetch: request(absolute)
    };
    const node = {module: {exports: {}}, TextDecoder, crypto: webcrypto, fetch: request(relative)};
    vm.runInNewContext(source, browser);
    vm.runInNewContext(source, node);
    const {verify} = browser.window.X6Spectrum;
    const original = structuredClone(record);
    assert.equal(await verify(record), true);
    assert.equal(await node.module.exports.verify(record), true);
    assert.deepEqual(record, original);

    async function changed(mutate, reason) {
      const copy = structuredClone(record);
      mutate(copy);
      await deny(verify(copy), reason);
    }
    await changed(r => r.target_s += 0.001, /Metadaten/);
    await changed(r => r.block_sha256 = '0'.repeat(64), /Metadaten/);
    await changed(r => r.spectrum.target.amplitude *= 1.001, /235-Hz/);
    await changed(r => r.spectrum.target.index++, /235-Hz/);
    await changed(r => r.spectrum.target.offset_s = 0, /235-Hz/);
    await changed(r => r.spectrum.controls.pop(), /Kontrollbereiche/);
    await changed(r => r.spectrum.controls.reverse(), /235-Hz/);
    for (let i = 0; i < 6; i++) {
      await changed(r => r.spectrum.controls[i].amplitude *= 1.001, /235-Hz/);
    }
    await changed(r => r.spectrum.ratio *= 1.001, /Verhältnis/);

    // Appending one space preserves valid JSON but changes the original byte digest.
    browser.fetch = async () => ({ok: true, arrayBuffer: async () =>
      Uint8Array.from(Buffer.concat([bytes, Buffer.from(' ')])).buffer});
    await deny(verify(record), /Prüfsumme/);
    browser.fetch = async () => ({ok: false});
    await deny(verify(record), /geladen/);
    browser.fetch = async () => assert.fail('Invalid input must be rejected before fetch');
    await changed(r => r.file = '../other.json', /Unbekannte/);
    await changed(r => r.sha256 = '0'.repeat(64), /Unbekannte/);
    await changed(r => r.id = 'unknown', /Unbekannte/);
    browser.crypto = undefined;
    await deny(verify(record), /HTTPS/);
  }
  console.log('H1 spectrum verified in both module formats for 2 records,', rejected, 'negative checks passed.');
}

run().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
