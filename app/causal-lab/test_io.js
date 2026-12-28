// SPDX-License-Identifier: Apache-2.0
'use strict';
const assert = require('node:assert/strict');
const { parse, demo } = require('./io.js');
const { check } = require('./guard.js');
const { detect } = require('./signal.js');
const { readFileSync } = require('node:fs');
const { join } = require('node:path');
const { runInNewContext } = require('node:vm');

const expected = { times: [0, 0.1, 0.2], values: [-1, 0.02, 3.5] };
assert.deepEqual(parse('\uFEFF Signal\r\n -1 \r\n+2E-2\r\n3,5\r\n', 'single'), { ...expected, times: null });
assert.deepEqual(parse(' Zeit , Wert \n0,-1\n0.1,2e-2\n0.2,3.5', 'csv'), expected);
assert.deepEqual(parse('time,value\n0,-1\n.1,0.02\n.2,3.5', 'csv'), expected);
assert.deepEqual(parse('index;signal\r0;-1\r,1;0,02\r.2;3.5', 'semi'), expected);
assert.deepEqual(parse('0\t-1\n0,1\t0.02\n0.2\t3,5', 'tab'), expected);
assert.deepEqual(parse('1,23\n2.5', 'single'), { times: null, values: [1.23, 2.5] });
assert.deepEqual(parse('1,23\n2,25', 'csv'), { times: [1, 2], values: [23, 25] });
for (const [text, format] of [
  [null, 'single'], ['1', undefined], ['1', '__proto__'], ['1', 'auto'],
  ['', 'single'], ['\n', 'single'], ['signal', 'single'], ['rate\n1', 'single'],
  ['-1e500', 'single'], ['1e-400', 'single'], ['0x42', 'single'], ['12ms', 'single'],
  ['1\n\n3', 'single'], ['1\n2\n\n', 'single'], ['1\n2\t', 'single'], ['.e2', 'single'],
  ['1\n# foo\n2', 'single'], ['1\n=SUM(2)', 'single'], ['1\nNaN', 'single'],
  ['Infinity', 'single'], ['1,2.3', 'single'], ['3,4,5', 'single'], ['1,', 'single'],
  ['header,value\n0,1', 'csv'], ['01.01.2026,1', 'csv'], ['0,1,2', 'csv'], ['0,2\n2,3\n5,2', 'csv'],
  ['0,1\n0,2', 'csv'], ['0,1\n-1,2', 'csv'], ['0,1\ntime,value', 'csv'],
  ['-1e308,1\n1e308,2', 'csv'], ['1;', 'semi'], ['time;value\n0;1\n;5', 'semi'],
  ['\t1\t2', 'tab'], ['1\t2\t3', 'tab'], ['0\t1\n2\t', 'tab'],
  ['0,1\n1,2\n2.0001,3', 'csv'], ['1\n'.repeat(100001), 'single'],
  ['value\n' + '1\n'.repeat(100001), 'single']
]) assert.throws(() => parse(text, format), Error, String(format));

assert.equal(parse('Wert\n' + '1\n'.repeat(100000), 'single').values.length, 100000);
const timestamps = Array.from({ length: 640 }, (_, i) => (1700000000 + i / 1000) + ',1');
assert.equal(parse(timestamps.join('\n'), 'csv').times.length, timestamps.length);
timestamps.splice(22, 1);
assert.throws(() => parse(timestamps.join('\n'), 'csv'), /Zeitabstände/);

const fixtures = { mix: demo('mix'), null: demo('null'), noise: demo('noise') };
for (const [name, array] of Object.entries(fixtures)) {
  assert.equal(array.length, 640);
  assert.deepEqual(parse(array.join('\n'), 'single').values, array);
  assert.deepEqual(demo(name), array);
  assert.notEqual(demo(name), array);
}
assert.throws(() => demo('auto'));
assert.ok(check(fixtures.mix, 128).ok);
assert.ok(check(fixtures.null, 128).ok);
assert.ok(!check(fixtures.noise, 128).ok);
assert.deepEqual(detect(fixtures.null, 128).events, []);
assert.deepEqual(detect(fixtures.mix, 128).events.map(e => [e.kind, e.direction, e.start]), [
  ['impulse', 1, 184], ['level', 1, 314], ['impulse', -1, 544]
]);
for (let i = 0; i < 640; ++i) {
  const difference = i === 184 ? 10 : i === 544 ? -10 : i >= 280 && i < 440 ? 0.8 : 0;
  assert.equal(fixtures.mix[i], fixtures.null[i] + difference);
}
const browser = { window: {} };
runInNewContext(readFileSync(join(__dirname, 'io.js'), 'utf8'), browser);
assert.deepEqual(Array.from(browser.window.X6IO.demo('mix')), fixtures.mix);
assert.deepEqual(Array.from(browser.window.X6IO.parse('1,5', 'single').values), [1.5]);
console.log('PASS · four strict import formats, timestamp checks, sample limit, three curated demonstrations');
