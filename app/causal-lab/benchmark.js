/* SPDX-License-Identifier: Apache-2.0
 * NS9 — internal synthetic test. Node.js, no dependencies.
 * Run with --plan before revealing the detector. Use --write to regenerate results.
 * No data from a measuring instrument are used.
 */
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const assert = require('node:assert/strict');
const sha = x => crypto.createHash('sha256').update(x).digest('hex');
const file = name => path.join(__dirname, name);
const seed = 0x32d17ab9;
const length = 1024, base = 128;
const design = {
  seed, length, base, rho: [0, 0.7], cases: ['null', 'loud', 'quiet', 'both'],
  scale: [0.0001, 1, 10000], impulseSD: [6.5, 10], impulseN: [1, 3],
  shiftSD: [0.5, 1, 1.5], shiftN: [96, 192], repetitions: 2
};
function rng(s) {
  let v = s >>> 0;
  return () => {
    v ^= v << 13;
    v ^= v >>> 17;
    v ^= v << 5;
    return ((v >>> 0) + 0.5) / 4294967296;
  };
}
function* cases() {
  const random = rng(seed);
  const normal = () => Math.sqrt(-2 * Math.log(random())) * Math.cos(2 * Math.PI * random());
  let id = 0;
  for (const rho of design.rho) for (const group of design.cases)
  for (const scale of design.scale) for (const a of design.impulseSD)
  for (const w of design.impulseN) for (const b of design.shiftSD)
  for (const d of design.shiftN) for (let rep = 0; rep < design.repetitions; rep++) {
    let n = normal();
    const noise = Array.from({length}, () => {
      n = rho * n + Math.sqrt(1 - rho * rho) * normal();
      return n;
    });
    const slots = [160 + Math.floor(171 * random()), 570 + Math.floor(211 * random())];
    if (random() < 0.5) slots.reverse();
    const gold = [];
    function inject(type, size, width, start) {
      const direction = random() < 0.5 ? -1 : 1;
      gold.push({type, size, start, end:start + width - 1, direction});
      for (let i = start; i < start + width; i++) noise[i] += direction * size;
    }
    if (group === 'loud' || group === 'both') inject('loud', a, w, slots[0]);
    if (group === 'quiet' || group === 'both') inject('quiet', b, d, slots[1]);
    const values = noise.map(x => scale * (Math.round(x * 1e9) / 1e9 + 2));
    assert(values.length === length && gold.every(g => g.start >= base && g.end < length));
    if (gold.length === 2) assert(gold[0].end < gold[1].start || gold[1].end < gold[0].start);
    yield {id:id++, rho, group, scale, values, gold};
  }
}
function median(xs) {
  const ys = xs.slice().sort((a, b) => a - b), h = Math.floor(ys.length / 2);
  return ys.length % 2 ? ys[h] : (ys[h - 1] + ys[h]) / 2;
}
// Two frozen baselines. One alarm per run of consecutive crossings in each channel.
function reference(values, moving) {
  const ref = values.slice(0, base);
  const m = median(ref);
  const s = 1.4826 * median(ref.map(x => Math.abs(x - m)));
  assert(s > 0);
  const z = values.map(x => (x - m) / s);
  const out = [];
  for (const width of (moving ? [1, 64] : [1])) {
    let active = false, sum = 0;
    for (let i = base; i < length; i++) {
      sum += z[i];
      if (i >= base + width) sum -= z[i - width];
      const hit = (i - base + 1 >= width) && Math.abs(sum) >= 5 * Math.sqrt(width);
      if (hit && !active) out.push({start:i, type:width === 1 ? 'loud' : 'quiet'});
      active = hit;
    }
  }
  return out;
}
const fresh = () => ({targets:0, hits:0, delays:[]});
const tally = () => ({
  records:0, nullRecords:0, nullWithAlarm:0, nullAlerts:0, alerts:0, backgroundN:0,
  outside:0, duplicates:0, loud:fresh(), quiet:fresh(), byStrength:{},
  byGroup:{}, byScale:{}
});
function count(stat, record, alarms) {
  const {group, gold, scale} = record;
  stat.records++;
  stat.alerts += alarms.length;
  stat.backgroundN += length - base - gold.reduce((n, t) => n + t.end - t.start + 1, 0);
  if (!gold.length) {
    stat.nullRecords++;
    stat.nullWithAlarm += Number(alarms.length > 0);
    stat.nullAlerts += alarms.length;
  }
  for (const h of alarms) {
    assert(['loud','quiet'].includes(h.type) && Number.isInteger(h.start) &&
           h.start >= base && h.start < length);
    if (!gold.some(t => t.start <= h.start && h.start <= t.end)) stat.outside++;
  }
  for (const t of gold) {
    const candidates = alarms.filter(h => h.start >= t.start && h.start <= t.end);
    const hits = candidates.filter(h => h.type === t.type);
    stat.duplicates += Math.max(0, candidates.length - 1);
    const strength = stat.byStrength[t.type + '_' + t.size] ??= [0,0];
    const subgroup = stat.byGroup[group + '_' + t.type] ??= [0,0];
    const gain = stat.byScale[scale + '_' + t.type] ??= [0,0];
    const bucket = stat[t.type];
    bucket.targets++;
    for (const pair of [strength, subgroup, gain]) pair[1]++;
    if (hits.length === 0) continue;
    bucket.hits++;
    bucket.delays.push(Math.min(...hits.map(h => h.start)) - t.start);
    for (const pair of [strength, subgroup, gain]) pair[0]++;
  }
}
function summaries(z) {
  for (const k of ['loud','quiet']) {
    const g = z[k], d = g.delays.sort((a,b) => a - b);
    g.delayMedian = d.length ? median(d) : null;
    g.delayP90 = d.length ? d[Math.ceil(d.length * 0.9) - 1] : null;
    delete g.delays;
  }
  z.wrongOnly = z.alerts - z.outside - z.duplicates - z.loud.hits - z.quiet.hits;
  assert(z.wrongOnly >= 0);
  z.outsidePer1000 = Math.round(z.outside * 1e6 / z.backgroundN) / 1000;
  assert(z.nullRecords === 144 && z.loud.targets === 288 && z.quiet.targets === 288);
  return z;
}
function run(planOnly) {
  const report = {planSHA256:sha(fs.readFileSync(__filename)), design};
  const fixture = crypto.createHash('sha256');
  const methods = {};
  if (!planOnly) {
    report.detectorSHA256 = sha(fs.readFileSync(file('signal.js')));
    const detect = require('./signal.js').detect;
    methods.point = x => reference(x, false);
    methods.point64 = x => reference(x, true);
    methods.x6 = x => detect(x, base).events;
  }
  const result = {};
  for (const rho of design.rho) {
    const table = result[rho] = {};
    for (const method of Object.keys(methods)) table[method] = tally();
  }
  let n = 0;
  for (const row of cases()) {
    fixture.update(JSON.stringify(row) + '\n');
    n++;
    for (const [key, method] of Object.entries(methods)) {
      count(result[row.rho][key], row, method(row.values.slice()));
    }
  }
  assert.equal(n,1152);
  report.records = n;
  report.fixtureSHA256 = fixture.digest('hex');
  if (planOnly) return report;
  for (const table of Object.values(result)) for (const t of Object.values(table)) summaries(t);
  report.result = result;
  return report;
}
const mode = process.argv[2];
if (mode === '--plan') {
  console.log(JSON.stringify(run(true), null, 2));
} else {
  const report = run(false);
  if (mode === '--write') fs.writeFileSync(file('results.json'), JSON.stringify(report, null, 2) + '\n');
  else assert.deepEqual(report, JSON.parse(fs.readFileSync(file('results.json'), 'utf8')));
  console.log('NS9 signal', mode === '--write' ? 'generated' : 'verified', report.records, report.fixtureSHA256);
  for (const [rho,table] of Object.entries(report.result)) {
    for (const [key,s] of Object.entries(table)) {
      console.log(rho, key, 'loud', s.loud.hits, 'quiet', s.quiet.hits,
        'nullWithAlarm', s.nullWithAlarm, 'outside', s.outside,
        'medianLatency', s.loud.delayMedian, s.quiet.delayMedian);
    }
  }
}
