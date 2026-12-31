/* Browser acceptance for the static hub; no scientific or device qualification. */
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const http = require('node:http');
const {chromium} = require('playwright');
const root = path.resolve(__dirname, '..');
const siteRoot = process.env.X6_HUB_SITE_ROOT ? path.resolve(process.env.X6_HUB_SITE_ROOT) : root;
const prefix = '/x6-spectral-astrolabium/';
const mime = {'.webp':'image/webp','.png':'image/png','.html':'text/html; charset=utf-8','.css':'text/css; charset=utf-8','.js':'application/javascript; charset=utf-8','.mjs':'application/javascript; charset=utf-8','.json':'application/json','.xml':'application/xml','.md':'text/plain; charset=utf-8','.txt':'text/plain; charset=utf-8'};
async function main() {
  const output = process.argv[2];
  assert(output, 'Usage: node tools/check_hub_browser.cjs NEW_OUTPUT_DIRECTORY');
  fs.mkdirSync(output, {recursive: false});
  const server = http.createServer((req,res) => {
    const url = new URL(req.url, 'http://localhost');
    if (!url.pathname.startsWith(prefix)) { res.writeHead(404).end(); return; }
    let file = path.resolve(siteRoot, decodeURIComponent(url.pathname.slice(prefix.length)) || 'index.html');
    if (!file.startsWith(siteRoot + path.sep)) { res.writeHead(403).end(); return; }
    if (fs.existsSync(file) && fs.statSync(file).isDirectory()) file = path.join(file, 'index.html');
    if (!fs.existsSync(file)) { res.writeHead(404).end(); return; }
    res.setHeader('Content-Type', mime[path.extname(file)] || 'application/octet-stream');
    fs.createReadStream(file).pipe(res);
  });
  await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
  const base = `http://127.0.0.1:${server.address().port}${prefix}`;
  let browser;
  const checks = [], errors = [], badResponses = [];
  try {
    browser = await chromium.launch({headless:true,args:['--no-sandbox'],...(process.env.X6_CHROMIUM_EXECUTABLE ? {executablePath:process.env.X6_CHROMIUM_EXECUTABLE} : {})});
    const page = await browser.newPage({viewport:{width:1440,height:1040}});
    page.on('pageerror', e=>errors.push(e.message));
    page.on('response', r=>{if(r.status()>=400)badResponses.push({url:r.url(),status:r.status()});});
    await page.goto(base);
    assert.equal(await page.locator('html').getAttribute('lang'),'en');
    assert.equal(await page.locator('.path-grid article').count(),3);
    await page.screenshot({path:path.join(output,'overview-desktop.png'),fullPage:true});
    await page.keyboard.press('Tab');
    assert.equal(await page.evaluate(()=>document.activeElement.className),'skip');
    await page.keyboard.press('Enter');
    await page.waitForURL(url=>url.hash==='#main');
    assert.equal(new URL(page.url()).hash,'#main');
    checks.push('English entry has three routes and a keyboard-accessible skip link');
    for (const lang of ['', 'de/']) {
      await page.goto(base + lang);
      const reactions = page.locator('article[aria-labelledby="dust-reactions-title"]');
      const published = '2026-12-18';
      const dec31 = '2026-12-31', dec31Label = lang ? '31. Dezember 2026' : '31 December 2026';
      const dec30 = '2026-12-30', dec30Label = lang ? '30. Dezember 2026' : '30 December 2026';
      const dec29 = '2026-12-29', dec29Label = lang ? '29. Dezember 2026' : '29 December 2026';
      const dec28 = '2026-12-28', dec28Label = lang ? '28. Dezember 2026' : '28 December 2026';
      const today = '2026-12-27', todayLabel = lang ? '27. Dezember 2026' : '27 December 2026';
      const release = '2026-12-26', releaseLabel = lang ? '26. Dezember 2026' : '26 December 2026';
      const latest = '2026-12-25', dec24 = '2026-12-24';
      const latestLabel = lang ? '25. Dezember 2026' : '25 December 2026';
      const dec24Label = lang ? '24. Dezember 2026' : '24 December 2026';
      const dec23 = '2026-12-23';
      const dec23Label = lang ? '23. Dezember 2026' : '23 December 2026';
      const previous = '2026-12-22';
      const previousLabel = lang ? '22. Dezember 2026' : '22 December 2026';
      const reserveExit = page.locator('article[aria-labelledby="dust-reserve-exit-title"]');
      const update = page.locator('.hub-update');
      assert.equal(await update.locator('time').getAttribute('datetime'), dec31);
      assert.equal(await update.locator('time').innerText(), dec31Label);
      const scaleN = base + 'research/rax_cqg/dust_collapse/x6_scale_n1_n6_v1_0/';
      const scaleN12 = base + 'research/rax_cqg/dust_collapse/x6_scale_n7_n12_v1_0/';
      const scaleN18 = base + 'research/rax_cqg/dust_collapse/x6_scale_n13_n18_v1_0/';
      const scaleN24 = base + 'research/rax_cqg/dust_collapse/x6_scale_n19_n24_v1_0/';
      const scaleN40 = base + 'research/rax_cqg/dust_collapse/x6_scale_n36_n40_v1_0/';
      const scaleN45 = base + 'research/rax_cqg/dust_collapse/x6_scale_n41_n45_v1_0/';
      const scaleN50 = base + 'research/rax_cqg/dust_collapse/x6_scale_n46_n50_v1_0/';
      const scaleN55 = base + 'research/rax_cqg/dust_collapse/x6_scale_n51_n55_v1_0/';
      const scaleN60 = base + 'research/rax_cqg/dust_collapse/x6_scale_n56_n60_v1_0/';
      const scaleN65 = base + 'research/rax_cqg/dust_collapse/x6_scale_n61_n65_v1_0/';
      const scaleN968 = base + 'research/rax_cqg/dust_collapse/x6_scale_n959_n968_v1_0/';
      const tipCard968 = page.locator('article.dust-case').first();
      assert.equal(await tipCard968.getAttribute('aria-labelledby'), 'dust-scale-n968-title');
      assert.equal(await tipCard968.locator('time').innerText(), dec31Label);
      assert.match(await tipCard968.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard968.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN968 + 'index.html', scaleN968 + 'index.html#rechner']);
      const scaleN958 = base + 'research/rax_cqg/dust_collapse/x6_scale_n949_n958_v1_0/';
      const tipCard958 = page.locator('article.dust-case').nth(1);
      assert.equal(await tipCard958.getAttribute('aria-labelledby'), 'dust-scale-n958-title');
      assert.equal(await tipCard958.locator('time').innerText(), dec31Label);
      assert.match(await tipCard958.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard958.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN958 + 'index.html', scaleN958 + 'index.html#rechner']);
      const scaleN948 = base + 'research/rax_cqg/dust_collapse/x6_scale_n939_n948_v1_0/';
      const tipCard948 = page.locator('article.dust-case').nth(2);
      assert.equal(await tipCard948.getAttribute('aria-labelledby'), 'dust-scale-n948-title');
      assert.equal(await tipCard948.locator('time').innerText(), dec31Label);
      assert.match(await tipCard948.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard948.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN948 + 'index.html', scaleN948 + 'index.html#rechner']);
      const scaleN938 = base + 'research/rax_cqg/dust_collapse/x6_scale_n929_n938_v1_0/';
      const tipCard938 = page.locator('article.dust-case').nth(3);
      assert.equal(await tipCard938.getAttribute('aria-labelledby'), 'dust-scale-n938-title');
      assert.equal(await tipCard938.locator('time').innerText(), dec30Label);
      assert.match(await tipCard938.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard938.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN938 + 'index.html', scaleN938 + 'index.html#rechner']);
      const scaleN928 = base + 'research/rax_cqg/dust_collapse/x6_scale_n919_n928_v1_0/';
      const tipCard928 = page.locator('article.dust-case').nth(4);
      assert.equal(await tipCard928.getAttribute('aria-labelledby'), 'dust-scale-n928-title');
      assert.equal(await tipCard928.locator('time').innerText(), dec30Label);
      assert.match(await tipCard928.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard928.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN928 + 'index.html', scaleN928 + 'index.html#rechner']);
      const scaleN918 = base + 'research/rax_cqg/dust_collapse/x6_scale_n909_n918_v1_0/';
      const tipCard918 = page.locator('article.dust-case').nth(5);
      assert.equal(await tipCard918.getAttribute('aria-labelledby'), 'dust-scale-n918-title');
      assert.equal(await tipCard918.locator('time').innerText(), dec30Label);
      assert.match(await tipCard918.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard918.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN918 + 'index.html', scaleN918 + 'index.html#rechner']);
      const scaleN908 = base + 'research/rax_cqg/dust_collapse/x6_scale_n899_n908_v1_0/';
      const tipCard908 = page.locator('article.dust-case').nth(6);
      assert.equal(await tipCard908.getAttribute('aria-labelledby'), 'dust-scale-n908-title');
      assert.equal(await tipCard908.locator('time').innerText(), dec30Label);
      assert.match(await tipCard908.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard908.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN908 + 'index.html', scaleN908 + 'index.html#rechner']);
      const scaleN898 = base + 'research/rax_cqg/dust_collapse/x6_scale_n889_n898_v1_0/';
      const tipCard898 = page.locator('article.dust-case').nth(7);
      assert.equal(await tipCard898.getAttribute('aria-labelledby'), 'dust-scale-n898-title');
      assert.equal(await tipCard898.locator('time').innerText(), dec30Label);
      assert.match(await tipCard898.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard898.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN898 + 'index.html', scaleN898 + 'index.html#rechner']);
      const scaleN888 = base + 'research/rax_cqg/dust_collapse/x6_scale_n879_n888_v1_0/';
      const tipCard888 = page.locator('article.dust-case').nth(8);
      assert.equal(await tipCard888.getAttribute('aria-labelledby'), 'dust-scale-n888-title');
      assert.equal(await tipCard888.locator('time').innerText(), dec30Label);
      assert.match(await tipCard888.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard888.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN888 + 'index.html', scaleN888 + 'index.html#rechner']);
      const scaleN878 = base + 'research/rax_cqg/dust_collapse/x6_scale_n869_n878_v1_0/';
      const tipCard878 = page.locator('article.dust-case').nth(9);
      assert.equal(await tipCard878.getAttribute('aria-labelledby'), 'dust-scale-n878-title');
      assert.equal(await tipCard878.locator('time').innerText(), dec30Label);
      assert.match(await tipCard878.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard878.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN878 + 'index.html', scaleN878 + 'index.html#rechner']);
      const scaleN868 = base + 'research/rax_cqg/dust_collapse/x6_scale_n859_n868_v1_0/';
      const tipCard868 = page.locator('article.dust-case').nth(10);
      assert.equal(await tipCard868.getAttribute('aria-labelledby'), 'dust-scale-n868-title');
      assert.equal(await tipCard868.locator('time').innerText(), dec30Label);
      assert.match(await tipCard868.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard868.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN868 + 'index.html', scaleN868 + 'index.html#rechner']);
      const scaleN858 = base + 'research/rax_cqg/dust_collapse/x6_scale_n849_n858_v1_0/';
      const tipCard858 = page.locator('article.dust-case').nth(11);
      assert.equal(await tipCard858.getAttribute('aria-labelledby'), 'dust-scale-n858-title');
      assert.equal(await tipCard858.locator('time').innerText(), dec30Label);
      assert.match(await tipCard858.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard858.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN858 + 'index.html', scaleN858 + 'index.html#rechner']);
      const scaleN848 = base + 'research/rax_cqg/dust_collapse/x6_scale_n839_n848_v1_0/';
      const tipCard848 = page.locator('article.dust-case').nth(12);
      assert.equal(await tipCard848.getAttribute('aria-labelledby'), 'dust-scale-n848-title');
      assert.equal(await tipCard848.locator('time').innerText(), dec30Label);
      assert.match(await tipCard848.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard848.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN848 + 'index.html', scaleN848 + 'index.html#rechner']);
      const scaleN838 = base + 'research/rax_cqg/dust_collapse/x6_scale_n829_n838_v1_0/';
      const tipCard838 = page.locator('article.dust-case').nth(13);
      assert.equal(await tipCard838.getAttribute('aria-labelledby'), 'dust-scale-n838-title');
      assert.equal(await tipCard838.locator('time').innerText(), dec30Label);
      assert.match(await tipCard838.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard838.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN838 + 'index.html', scaleN838 + 'index.html#rechner']);
      const scaleN828 = base + 'research/rax_cqg/dust_collapse/x6_scale_n819_n828_v1_0/';
      const tipCard828 = page.locator('article.dust-case').nth(14);
      assert.equal(await tipCard828.getAttribute('aria-labelledby'), 'dust-scale-n828-title');
      assert.equal(await tipCard828.locator('time').innerText(), dec30Label);
      assert.match(await tipCard828.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard828.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN828 + 'index.html', scaleN828 + 'index.html#rechner']);
      const scaleN818 = base + 'research/rax_cqg/dust_collapse/x6_scale_n809_n818_v1_0/';
      const tipCard818 = page.locator('article.dust-case').nth(15);
      assert.equal(await tipCard818.getAttribute('aria-labelledby'), 'dust-scale-n818-title');
      assert.equal(await tipCard818.locator('time').innerText(), dec30Label);
      assert.match(await tipCard818.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard818.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN818 + 'index.html', scaleN818 + 'index.html#rechner']);
      const scaleN808 = base + 'research/rax_cqg/dust_collapse/x6_scale_n799_n808_v1_0/';
      const tipCard808 = page.locator('article.dust-case').nth(16);
      assert.equal(await tipCard808.getAttribute('aria-labelledby'), 'dust-scale-n808-title');
      assert.equal(await tipCard808.locator('time').innerText(), dec29Label);
      assert.match(await tipCard808.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard808.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN808 + 'index.html', scaleN808 + 'index.html#rechner']);
      const scaleN798 = base + 'research/rax_cqg/dust_collapse/x6_scale_n789_n798_v1_0/';
      const tipCard798 = page.locator('article.dust-case').nth(17);
      assert.equal(await tipCard798.getAttribute('aria-labelledby'), 'dust-scale-n798-title');
      assert.equal(await tipCard798.locator('time').innerText(), dec29Label);
      assert.match(await tipCard798.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard798.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN798 + 'index.html', scaleN798 + 'index.html#rechner']);
      const scaleN788 = base + 'research/rax_cqg/dust_collapse/x6_scale_n779_n788_v1_0/';
      const tipCard788 = page.locator('article.dust-case').nth(18);
      assert.equal(await tipCard788.getAttribute('aria-labelledby'), 'dust-scale-n788-title');
      assert.equal(await tipCard788.locator('time').innerText(), dec29Label);
      assert.match(await tipCard788.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard788.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN788 + 'index.html', scaleN788 + 'index.html#rechner']);
      const scaleN778 = base + 'research/rax_cqg/dust_collapse/x6_scale_n769_n778_v1_0/';
      const tipCard778 = page.locator('article.dust-case').nth(19);
      assert.equal(await tipCard778.getAttribute('aria-labelledby'), 'dust-scale-n778-title');
      assert.equal(await tipCard778.locator('time').innerText(), dec29Label);
      assert.match(await tipCard778.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard778.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN778 + 'index.html', scaleN778 + 'index.html#rechner']);
      const scaleN768 = base + 'research/rax_cqg/dust_collapse/x6_scale_n759_n768_v1_0/';
      const tipCard768 = page.locator('article.dust-case').nth(20);
      assert.equal(await tipCard768.getAttribute('aria-labelledby'), 'dust-scale-n768-title');
      assert.equal(await tipCard768.locator('time').innerText(), dec29Label);
      assert.match(await tipCard768.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard768.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN768 + 'index.html', scaleN768 + 'index.html#rechner']);
      const scaleN758 = base + 'research/rax_cqg/dust_collapse/x6_scale_n749_n758_v1_0/';
      const tipCard758 = page.locator('article.dust-case').nth(21);
      assert.equal(await tipCard758.getAttribute('aria-labelledby'), 'dust-scale-n758-title');
      assert.equal(await tipCard758.locator('time').innerText(), dec29Label);
      assert.match(await tipCard758.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard758.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN758 + 'index.html', scaleN758 + 'index.html#rechner']);
      const scaleN748 = base + 'research/rax_cqg/dust_collapse/x6_scale_n739_n748_v1_0/';
      const tipCard748 = page.locator('article.dust-case').nth(22);
      assert.equal(await tipCard748.getAttribute('aria-labelledby'), 'dust-scale-n748-title');
      assert.equal(await tipCard748.locator('time').innerText(), dec29Label);
      assert.match(await tipCard748.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard748.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN748 + 'index.html', scaleN748 + 'index.html#rechner']);
      const scaleN738 = base + 'research/rax_cqg/dust_collapse/x6_scale_n699_n738_v1_0/';
      const tipCard738 = page.locator('article.dust-case').nth(23);
      assert.equal(await tipCard738.getAttribute('aria-labelledby'), 'dust-scale-n738-title');
      assert.equal(await tipCard738.locator('time').innerText(), dec29Label);
      assert.match(await tipCard738.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard738.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN738 + 'index.html', scaleN738 + 'index.html#rechner']);
      const scaleN698 = base + 'research/rax_cqg/dust_collapse/x6_scale_n659_n698_v1_0/';
      const tipCard698 = page.locator('article.dust-case').nth(24);
      assert.equal(await tipCard698.getAttribute('aria-labelledby'), 'dust-scale-n698-title');
      assert.equal(await tipCard698.locator('time').innerText(), dec29Label);
      assert.match(await tipCard698.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard698.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN698 + 'index.html', scaleN698 + 'index.html#rechner']);
      const scaleN658 = base + 'research/rax_cqg/dust_collapse/x6_scale_n619_n658_v1_0/';
      const tipCard658 = page.locator('article.dust-case').nth(25);
      assert.equal(await tipCard658.getAttribute('aria-labelledby'), 'dust-scale-n658-title');
      assert.equal(await tipCard658.locator('time').innerText(), dec29Label);
      assert.match(await tipCard658.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard658.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN658 + 'index.html', scaleN658 + 'index.html#rechner']);
      const scaleN618 = base + 'research/rax_cqg/dust_collapse/x6_scale_n579_n618_v1_0/';
      const tipCard618 = page.locator('article.dust-case').nth(26);
      assert.equal(await tipCard618.getAttribute('aria-labelledby'), 'dust-scale-n618-title');
      assert.equal(await tipCard618.locator('time').innerText(), dec29Label);
      assert.match(await tipCard618.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard618.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN618 + 'index.html', scaleN618 + 'index.html#rechner']);
      const scaleN578 = base + 'research/rax_cqg/dust_collapse/x6_scale_n539_n578_v1_0/';
      const tipCard578 = page.locator('article.dust-case').nth(27);
      assert.equal(await tipCard578.getAttribute('aria-labelledby'), 'dust-scale-n578-title');
      assert.equal(await tipCard578.locator('time').innerText(), dec29Label);
      assert.match(await tipCard578.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard578.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN578 + 'index.html', scaleN578 + 'index.html#rechner']);
      const scaleN538 = base + 'research/rax_cqg/dust_collapse/x6_scale_n499_n538_v1_0/';
      const tipCard538 = page.locator('article.dust-case').nth(28);
      assert.equal(await tipCard538.getAttribute('aria-labelledby'), 'dust-scale-n538-title');
      assert.equal(await tipCard538.locator('time').innerText(), dec29Label);
      assert.match(await tipCard538.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard538.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN538 + 'index.html', scaleN538 + 'index.html#rechner']);
      const scaleN498 = base + 'research/rax_cqg/dust_collapse/x6_scale_n459_n498_v1_0/';
      const tipCard498 = page.locator('article.dust-case').nth(29);
      assert.equal(await tipCard498.getAttribute('aria-labelledby'), 'dust-scale-n498-title');
      assert.equal(await tipCard498.locator('time').innerText(), dec29Label);
      assert.match(await tipCard498.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard498.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN498 + 'index.html', scaleN498 + 'index.html#rechner']);
      const scaleN458 = base + 'research/rax_cqg/dust_collapse/x6_scale_n419_n458_v1_0/';
      const tipCard458 = page.locator('article.dust-case').nth(30);
      assert.equal(await tipCard458.getAttribute('aria-labelledby'), 'dust-scale-n458-title');
      assert.equal(await tipCard458.locator('time').innerText(), dec28Label);
      assert.match(await tipCard458.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard458.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN458 + 'index.html', scaleN458 + 'index.html#rechner']);
      const scaleN418 = base + 'research/rax_cqg/dust_collapse/x6_scale_n379_n418_v1_0/';
      const tipCard418 = page.locator('article.dust-case').nth(31);
      assert.equal(await tipCard418.getAttribute('aria-labelledby'), 'dust-scale-n418-title');
      assert.equal(await tipCard418.locator('time').innerText(), dec28Label);
      assert.match(await tipCard418.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard418.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN418 + 'index.html', scaleN418 + 'index.html#rechner']);
      const scaleN378 = base + 'research/rax_cqg/dust_collapse/x6_scale_n339_n378_v1_0/';
      const tipCard378 = page.locator('article.dust-case').nth(32);
      assert.equal(await tipCard378.getAttribute('aria-labelledby'), 'dust-scale-n378-title');
      assert.equal(await tipCard378.locator('time').innerText(), dec28Label);
      assert.match(await tipCard378.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard378.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN378 + 'index.html', scaleN378 + 'index.html#rechner']);
      const scaleN338 = base + 'research/rax_cqg/dust_collapse/x6_scale_n299_n338_v1_0/';
      const tipCard338 = page.locator('article.dust-case').nth(33);
      assert.equal(await tipCard338.getAttribute('aria-labelledby'), 'dust-scale-n338-title');
      assert.equal(await tipCard338.locator('time').innerText(), dec28Label);
      assert.match(await tipCard338.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard338.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN338 + 'index.html', scaleN338 + 'index.html#rechner']);
      const scaleN298 = base + 'research/rax_cqg/dust_collapse/x6_scale_n259_n298_v1_0/';
      const tipCard298 = page.locator('article.dust-case').nth(34);
      assert.equal(await tipCard298.getAttribute('aria-labelledby'), 'dust-scale-n298-title');
      assert.equal(await tipCard298.locator('time').innerText(), dec28Label);
      assert.match(await tipCard298.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard298.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN298 + 'index.html', scaleN298 + 'index.html#rechner']);
      const scaleN258 = base + 'research/rax_cqg/dust_collapse/x6_scale_n239_n258_v1_0/';
      const tipCard258 = page.locator('article.dust-case').nth(35);
      assert.equal(await tipCard258.getAttribute('aria-labelledby'), 'dust-scale-n258-title');
      assert.equal(await tipCard258.locator('time').innerText(), dec28Label);
      assert.match(await tipCard258.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard258.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN258 + 'index.html', scaleN258 + 'index.html#rechner']);
      const scaleN238 = base + 'research/rax_cqg/dust_collapse/x6_scale_n229_n238_v1_0/';
      const tipCard238 = page.locator('article.dust-case').nth(36);
      assert.equal(await tipCard238.getAttribute('aria-labelledby'), 'dust-scale-n238-title');
      assert.equal(await tipCard238.locator('time').innerText(), dec28Label);
      assert.match(await tipCard238.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard238.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN238 + 'index.html', scaleN238 + 'index.html#rechner']);
      const scaleN228 = base + 'research/rax_cqg/dust_collapse/x6_scale_n219_n228_v1_0/';
      const tipCard228 = page.locator('article.dust-case').nth(37);
      assert.equal(await tipCard228.getAttribute('aria-labelledby'), 'dust-scale-n228-title');
      assert.equal(await tipCard228.locator('time').innerText(), dec28Label);
      assert.match(await tipCard228.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard228.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN228 + 'index.html', scaleN228 + 'index.html#rechner']);
      const scaleN218 = base + 'research/rax_cqg/dust_collapse/x6_scale_n209_n218_v1_0/';
      const tipCard218 = page.locator('article.dust-case').nth(38);
      assert.equal(await tipCard218.getAttribute('aria-labelledby'), 'dust-scale-n218-title');
      assert.equal(await tipCard218.locator('time').innerText(), dec28Label);
      assert.match(await tipCard218.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard218.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN218 + 'index.html', scaleN218 + 'index.html#rechner']);
      const scaleN208 = base + 'research/rax_cqg/dust_collapse/x6_scale_n199_n208_v1_0/';
      const tipCard208 = page.locator('article.dust-case').nth(39);
      assert.equal(await tipCard208.getAttribute('aria-labelledby'), 'dust-scale-n208-title');
      assert.equal(await tipCard208.locator('time').innerText(), dec28Label);
      assert.match(await tipCard208.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard208.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN208 + 'index.html', scaleN208 + 'index.html#rechner']);
      const scaleN198 = base + 'research/rax_cqg/dust_collapse/x6_scale_n189_n198_v1_0/';
      const tipCard198 = page.locator('article.dust-case').nth(40);
      assert.equal(await tipCard198.getAttribute('aria-labelledby'), 'dust-scale-n198-title');
      assert.equal(await tipCard198.locator('time').innerText(), dec28Label);
      assert.match(await tipCard198.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard198.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN198 + 'index.html', scaleN198 + 'index.html#rechner']);
      const scaleN188 = base + 'research/rax_cqg/dust_collapse/x6_scale_n179_n188_v1_0/';
      const tipCard188 = page.locator('article.dust-case').nth(41);
      assert.equal(await tipCard188.getAttribute('aria-labelledby'), 'dust-scale-n188-title');
      assert.equal(await tipCard188.locator('time').innerText(), dec28Label);
      assert.match(await tipCard188.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard188.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN188 + 'index.html', scaleN188 + 'index.html#rechner']);
      const scaleN178 = base + 'research/rax_cqg/dust_collapse/x6_scale_n169_n178_v1_0/';
      const tipCard178 = page.locator('article.dust-case').nth(42);
      assert.equal(await tipCard178.getAttribute('aria-labelledby'), 'dust-scale-n178-title');
      assert.equal(await tipCard178.locator('time').innerText(), dec28Label);
      assert.match(await tipCard178.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard178.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN178 + 'index.html', scaleN178 + 'index.html#rechner']);
      const scaleN168 = base + 'research/rax_cqg/dust_collapse/x6_scale_n159_n168_v1_0/';
      const tipCard168 = page.locator('article.dust-case').nth(43);
      assert.equal(await tipCard168.getAttribute('aria-labelledby'), 'dust-scale-n168-title');
      assert.equal(await tipCard168.locator('time').innerText(), dec28Label);
      assert.match(await tipCard168.innerText(), /P3 HOLD/);
      assert.deepEqual(await tipCard168.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN168 + 'index.html', scaleN168 + 'index.html#rechner']);
      const scaleN158 = base + 'research/rax_cqg/dust_collapse/x6_scale_n149_n158_v1_0/';
      const clockCard158 = page.locator('article.dust-case').nth(44);
      assert.equal(await clockCard158.getAttribute('aria-labelledby'), 'dust-scale-n158-title');
      assert.equal(await clockCard158.locator('time').innerText(), todayLabel);
      assert.match(await clockCard158.innerText(), /P3 HOLD/);
      assert.deepEqual(await clockCard158.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN158 + 'index.html', scaleN158 + 'index.html#rechner']);
      const scaleN148 = base + 'research/rax_cqg/dust_collapse/x6_scale_n139_n148_v1_0/';
      const note148 = base + 'research/rax_cqg/dust_collapse/x6_scale_n148_nachtrag_v1_0/';
      const orderCard148 = page.locator('article.dust-case').nth(45);
      assert.equal(await orderCard148.getAttribute('aria-labelledby'), 'dust-scale-n148-title');
      assert.equal(await orderCard148.locator('time').innerText(), todayLabel);
      assert.match(await orderCard148.innerText(), /P3 HOLD/);
      assert.deepEqual(await orderCard148.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN148 + 'index.html', scaleN148 + 'index.html#rechner', note148 + 'index.html']);
      const scaleN138 = base + 'research/rax_cqg/dust_collapse/x6_scale_n129_n138_v1_0/';
      const energyCard = page.locator('article.dust-case').nth(46);
      assert.equal(await energyCard.getAttribute('aria-labelledby'), 'dust-scale-n138-title');
      assert.equal(await energyCard.locator('time').innerText(), todayLabel);
      assert.match(await energyCard.innerText(), /P3 HOLD/);
      assert.deepEqual(await energyCard.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN138 + 'index.html', scaleN138 + 'index.html#rechner']);
      const scaleN128 = base + 'research/rax_cqg/dust_collapse/x6_scale_n119_n128_v1_0/';
      const regulatorCard = page.locator('article.dust-case').nth(47);
      assert.equal(await regulatorCard.getAttribute('aria-labelledby'), 'dust-scale-n128-title');
      assert.equal(await regulatorCard.locator('time').innerText(), todayLabel);
      assert.match(await regulatorCard.innerText(), /P3 HOLD/);
      assert.deepEqual(await regulatorCard.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN128 + 'index.html', scaleN128 + 'index.html#rechner']);
      const scaleN118 = base + 'research/rax_cqg/dust_collapse/x6_scale_n109_n118_v1_0/';
      const loadCard = page.locator('article.dust-case').nth(48);
      assert.equal(await loadCard.getAttribute('aria-labelledby'), 'dust-scale-n118-title');
      assert.equal(await loadCard.locator('time').innerText(), todayLabel);
      assert.match(await loadCard.innerText(), /P3 HOLD/);
      assert.deepEqual(await loadCard.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN118 + 'index.html', scaleN118 + 'index.html#rechner']);
      const scaleN108 = base + 'research/rax_cqg/dust_collapse/x6_scale_n99_n108_v1_0/';
      const countCard = page.locator('article.dust-case').nth(49);
      assert.equal(await countCard.getAttribute('aria-labelledby'), 'dust-scale-n108-title');
      assert.equal(await countCard.locator('time').innerText(), todayLabel);
      assert.match(await countCard.innerText(), /P3 HOLD/);
      assert.deepEqual(await countCard.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN108 + 'index.html', scaleN108 + 'index.html#rechner']);
      const scaleN98 = base + 'research/rax_cqg/dust_collapse/x6_scale_n89_n98_v1_0/';
      const pulseCard = page.locator('article.dust-case').nth(50);
      assert.equal(await pulseCard.getAttribute('aria-labelledby'), 'dust-scale-n98-title');
      assert.equal(await pulseCard.locator('time').innerText(), todayLabel);
      assert.match(await pulseCard.innerText(), /P3 HOLD/);
      assert.deepEqual(await pulseCard.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN98 + 'index.html', scaleN98 + 'index.html#rechner']);
      const scaleN88 = base + 'research/rax_cqg/dust_collapse/x6_scale_n80_n88_v1_0/';
      const birthCard = page.locator('article.dust-case').nth(51);
      assert.equal(await birthCard.getAttribute('aria-labelledby'), 'dust-scale-n88-title');
      assert.equal(await birthCard.locator('time').innerText(), todayLabel);
      assert.match(await birthCard.innerText(), /P3 HOLD/);
      assert.deepEqual(await birthCard.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN88 + 'index.html', scaleN88 + 'index.html#rechner']);
      const scaleN79 = base + 'research/rax_cqg/dust_collapse/x6_scale_n73_n79_v1_0/';
      const dustFork = page.locator('article.dust-case').nth(52);
      assert.equal(await dustFork.getAttribute('aria-labelledby'), 'dust-scale-n79-title');
      assert.equal(await dustFork.locator('time').innerText(), todayLabel);
      assert.match(await dustFork.innerText(), /P3 HOLD/);
      assert.deepEqual(await dustFork.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN79 + 'index.html', scaleN79 + 'index.html#distanz']);
      const scaleN72 = base + 'research/rax_cqg/dust_collapse/x6_scale_n66_n72_v1_0/';
      const chainCard = page.locator('article.dust-case').nth(53);
      assert.equal(await chainCard.getAttribute('aria-labelledby'), 'dust-scale-n72-title');
      assert.equal(await chainCard.locator('time').innerText(), todayLabel);
      assert.match(await chainCard.innerText(), /P3 HOLD/);
      assert.deepEqual(await chainCard.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN72 + 'index.html', scaleN72 + 'index.html#sonde']);
      const invariantCard = page.locator('article.dust-case').nth(54);
      assert.equal(await invariantCard.getAttribute('aria-labelledby'), 'dust-scale-n65-title');
      assert.equal(await invariantCard.locator('time').innerText(), todayLabel);
      assert.match(await invariantCard.innerText(), /P3 HOLD/);
      assert.deepEqual(await invariantCard.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN65 + 'index.html', scaleN65 + 'index.html#karte']);
      const collectiveCard = page.locator('article.dust-case').nth(55);
      assert.equal(await collectiveCard.getAttribute('aria-labelledby'), 'dust-scale-n60-title');
      assert.equal(await collectiveCard.locator('time').innerText(), releaseLabel);
      assert.match(await collectiveCard.innerText(), /P3 HOLD/);
      assert.deepEqual(await collectiveCard.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN60 + 'index.html', scaleN60 + 'index.html#vergleich']);
      const growthCard = page.locator('article.dust-case').nth(56);
      assert.equal(await growthCard.getAttribute('aria-labelledby'), 'dust-scale-n55-title');
      assert.equal(await growthCard.locator('time').innerText(), releaseLabel);
      assert.match(await growthCard.innerText(), /P3 HOLD/);
      assert.deepEqual(await growthCard.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN55 + 'index.html', scaleN55 + 'index.html#zeit']);
      const geometryCard = page.locator('article.dust-case').nth(57);
      assert.equal(await geometryCard.getAttribute('aria-labelledby'), 'dust-scale-n50-title');
      assert.equal(await geometryCard.locator('time').innerText(), releaseLabel);
      assert.match(await geometryCard.innerText(), /P3 HOLD/);
      assert.deepEqual(await geometryCard.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN50 + 'index.html', scaleN50 + 'index.html#probe']);
      const clocks = page.locator('article.dust-case').nth(58);
      assert.equal(await clocks.getAttribute('aria-labelledby'), 'dust-scale-n45-title');
      assert.equal(await clocks.locator('time').innerText(), releaseLabel);
      assert.match(await clocks.innerText(), /P3 HOLD/);
      assert.deepEqual(await clocks.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN45 + 'index.html', scaleN45 + 'index.html#vergleich']);
      const openBoundary = page.locator('article.dust-case').nth(59);
      assert.equal(await openBoundary.getAttribute('aria-labelledby'), 'dust-scale-n40-title');
      assert.equal(await openBoundary.locator('time').innerText(), releaseLabel);
      assert.match(await openBoundary.innerText(), /P3 HOLD/);
      assert.deepEqual(await openBoundary.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN40 + 'index.html', scaleN40 + 'index.html#rechner']);
      const scaleN35 = base + 'research/rax_cqg/dust_collapse/x6_scale_n31_n35_v1_0/';
      const leadStudy = page.locator('article.dust-case').nth(60);
      assert.equal(await leadStudy.getAttribute('aria-labelledby'), 'dust-scale-n35-title');
      assert.equal(await leadStudy.locator('time').innerText(), releaseLabel);
      assert.match(await leadStudy.innerText(), /P3 HOLD/);
      assert.deepEqual(await leadStudy.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN35 + 'index.html', scaleN35 + 'index.html#rechner']);
      const scaleN30 = base + 'research/rax_cqg/dust_collapse/x6_scale_n25_n30_v1_0/';
      const cover = page.locator('article.dust-case').nth(61);
      assert.equal(await cover.getAttribute('aria-labelledby'), 'dust-scale-n30-title');
      assert.equal(await cover.locator('time').innerText(), releaseLabel);
      assert.match(await cover.innerText(), /P3 HOLD/);
      assert.deepEqual(await cover.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN30 + 'index.html', scaleN30 + 'index.html#rechner']);
      const topStudy = page.locator('article.dust-case').nth(62);
      assert.equal(await topStudy.getAttribute('aria-labelledby'), 'dust-scale-n24-title');
      assert.equal(await topStudy.locator('time').innerText(), latestLabel);
      assert.match(await topStudy.innerText(), /P3 HOLD/);
      assert.deepEqual(await topStudy.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN24 + 'index.html', scaleN24 + 'index.html#rechner']);
      const currentStudy = page.locator('article.dust-case').nth(63);
      assert.equal(await currentStudy.getAttribute('aria-labelledby'), 'dust-scale-n18-title');
      assert.equal(await currentStudy.locator('time').innerText(), latestLabel);
      assert.match(await currentStudy.innerText(), /P3 HOLD/);
      assert.deepEqual(await currentStudy.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN18 + 'index.html', scaleN18 + 'index.html#rechner']);
      const newest = page.locator('article.dust-case').nth(64);
      assert.equal(await newest.getAttribute('aria-labelledby'), 'dust-scale-n12-title');
      assert.match(await newest.innerText(), /P3 HOLD/);
      assert.deepEqual(await newest.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN12 + 'index.html', scaleN12 + 'index.html#rechner']);
      const firstStudy = page.locator('article.dust-case').nth(65);
      assert.equal(await firstStudy.getAttribute('aria-labelledby'), 'dust-scale-n-title');
      assert.match(await firstStudy.innerText(), /P3 HOLD/);
      assert.deepEqual(await firstStudy.locator('a').evaluateAll(links => links.map(a => a.href)),
                       [scaleN + 'index.html', scaleN + 'index.html#rechner']);
      const series = [40, 39, 38, 37, 36, 35, 34, 33, 32, 31, 30, 29, 28, 27, 26, 25, 24].map((step, index) => {
        const heading = 'dust-i1-' + step + '-title';
        const card = page.locator('article.dust-case[aria-labelledby="' + heading + '"]');
        const folder = base + 'research/rax_cqg/dust_collapse/x6_scale_i1_' + step + '_v1_0/';
        const view = folder + 'X6_SCALE_I1_' + step + '.html#rechner';
        return [index, card, heading, folder, view];
      });
      const i1Handover = page.locator('article.dust-case[aria-labelledby="dust-i1-handover-title"]');
      const handoverBase = base + 'research/rax_cqg/dust_collapse/x6_scale_i1_uebergabe_1_2_v1_0/';
      const handoverView = handoverBase + 'X6_SCALE_I1_23.html#rechner';
      const i1Carrier = page.locator('article.dust-case[aria-labelledby="dust-i1-carrier-title"]');
      const carrierBase = base + 'research/rax_cqg/dust_collapse/x6_scale_i1_traeger_0_1_v1_0/';
      const carrierView = carrierBase + 'X6_SCALE_I1_22.html#rechner';
      const i1Relay3 = page.locator('article.dust-case[aria-labelledby="dust-i1-relay3-title"]');
      const relay3Base = base + 'research/rax_cqg/dust_collapse/x6_scale_i1_quelleninformation_0_3_v1_0/';
      const relay3View = relay3Base + 'X6_SCALE_I1_21.html#rechner';
      const i1Sum3 = page.locator('article.dust-case[aria-labelledby="dust-i1-sum3-title"]');
      const sum3Base = base + 'research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/';
      const sum3View = sum3Base + 'X6_SCALE_I1_20.html#rechner';
      const i1Clock3 = page.locator('article.dust-case[aria-labelledby="dust-i1-clock3-title"]');
      const clock3Base = base + 'research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/';
      const clock3View = clock3Base + 'X6_SCALE_I1_19.html';
      const i1GrowthDelta = page.locator('article.dust-case[aria-labelledby="dust-i1-growth-delta-title"]');
      const i1Siblings = page.locator('article.dust-case[aria-labelledby="dust-i1-siblings-title"]');
      const i1Reactions = page.locator('article.dust-case[aria-labelledby="dust-i1-reactions-title"]');
      const i1Autonomy = page.locator('article.dust-case[aria-labelledby="dust-i1-autonomy-title"]');
      const i1Weight21 = page.locator('article.dust-case[aria-labelledby="dust-i1-weight21-title"]');
      const i1Balance = page.locator('article.dust-case[aria-labelledby="dust-i1-balance-title"]');
      const i1Channel = page.locator('article.dust-case[aria-labelledby="dust-i1-channel-title"]');
      const i1Boundary = page.locator('article.dust-case[aria-labelledby="dust-i1-boundary-title"]');
      const i1Preservation = page.locator('article.dust-case[aria-labelledby="dust-i1-preservation-title"]');
      const i1Retention = page.locator('article.dust-case[aria-labelledby="dust-i1-retention-title"]');
      const i1Decision = page.locator('article.dust-case[aria-labelledby="dust-i1-decision-title"]');
      const i1Transfer = page.locator('article.dust-case[aria-labelledby="dust-i1-transfer-title"]');
      const growthDeltaBase = base + 'research/rax_cqg/dust_collapse/x6_scale_i1_wachstum_2_delta_v1_0/';
      const growthDeltaView = growthDeltaBase + 'X6_SCALE_I1_18.html';
      const siblingsBase = base + 'research/rax_cqg/dust_collapse/x6_scale_i1_geschwister_4_5_6_v1_0/';
      const siblingsView = siblingsBase + 'X6_SCALE_I1_17.html';
      const reactionsBase = base + 'research/rax_cqg/dust_collapse/x6_scale_i1_reaktionen_6_7_v1_0/';
      const reactionsView = reactionsBase + 'X6_SCALE_I1_16.html';
      const autonomyBase = base + 'research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/';
      const autonomyView = autonomyBase + 'X6_SCALE_I1_15.html';
      const weight21Base = base + 'research/rax_cqg/dust_collapse/x6_scale_i1_gewicht_21_v1_0/';
      const weight21View = weight21Base + 'X6_SCALE_I1_14.html';
      const balanceBase = base + 'research/rax_cqg/dust_collapse/x6_scale_i1_schnittbilanzen_v1_0/';
      const balanceView = balanceBase + 'X6_SCALE_I1_13.html';
      const channelBase = base + 'research/rax_cqg/dust_collapse/x6_scale_i1_reaktionskanal_v1_0/';
      const channelView = channelBase + 'X6_SCALE_I1_Reaktionskanal.html';
      const boundaryBase = base + 'research/rax_cqg/dust_collapse/x6_scale_i1_randdynamik_v1_0/';
      const boundaryView = boundaryBase + 'X6_SCALE_I1_Randdynamik.html';
      const preservationBase = base + 'research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/';
      const preservationView = preservationBase + 'X6_SCALE_I1_Kausale_Erhaltung.html';
      const retentionBase = base + 'research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/';
      const retentionView = retentionBase + 'X6_SCALE_I1_Erhaltungsbedingungen.html';
      const decisionBase = base + 'research/rax_cqg/dust_collapse/x6_scale_i1_endentscheidung_v1_0/';
      const transferBase = base + 'research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/';
      const decisionView = decisionBase + 'X6_SCALE_I1_Endentscheidung.html';
      const transferView = transferBase + 'X6_SCALE_I1_Transfer.html';
      for (const [position, card, heading, folder, view] of [
        ...series,
        [17, i1Handover, 'dust-i1-handover-title', handoverBase, handoverView],
        [18, i1Carrier, 'dust-i1-carrier-title', carrierBase, carrierView],
        [19, i1Relay3, 'dust-i1-relay3-title', relay3Base, relay3View],
        [20, i1Sum3, 'dust-i1-sum3-title', sum3Base, sum3View],
        [21, i1Clock3, 'dust-i1-clock3-title', clock3Base, clock3View + '#s4'],
        [22, i1GrowthDelta, 'dust-i1-growth-delta-title', growthDeltaBase, growthDeltaView],
        [23, i1Siblings, 'dust-i1-siblings-title', siblingsBase, siblingsView],
        [24, i1Reactions, 'dust-i1-reactions-title', reactionsBase, reactionsView],
        [25, i1Autonomy, 'dust-i1-autonomy-title', autonomyBase, autonomyView],
        [26, i1Weight21, 'dust-i1-weight21-title', weight21Base, weight21View],
        [27, i1Balance, 'dust-i1-balance-title', balanceBase, balanceView],
        [28, i1Channel, 'dust-i1-channel-title', channelBase, channelView],
        [29, i1Boundary, 'dust-i1-boundary-title', boundaryBase, boundaryView],
        [30, i1Preservation, 'dust-i1-preservation-title', preservationBase, preservationView],
        [31, i1Retention, 'dust-i1-retention-title', retentionBase, retentionView],
        [32, i1Decision, 'dust-i1-decision-title', decisionBase, decisionView],
        [33, i1Transfer, 'dust-i1-transfer-title', transferBase, transferView]
      ]) {
        assert.equal(await page.locator('article.dust-case').nth(position + 66).getAttribute('aria-labelledby'), heading);
        assert.equal(await card.locator('time').getAttribute('datetime'), position <= 18 ? latest : position <= 21 ? dec24 : position <= 26 ? dec23 : previous);
        assert.equal(await card.locator('time').innerText(),
                     position <= 18 ? latestLabel : position <= 21 ? dec24Label : position <= 26 ? dec23Label : previousLabel);
        assert.match(await card.innerText(), /P3 HOLD/);
        assert.equal(await card.locator('a').count(), 2);
        assert.equal(await card.locator('a').first().evaluate(a => a.href), folder + 'index.html');
        assert.equal(await card.locator('a').last().evaluate(a => a.href), view);
      }
      const checkDownloads = async (folder, downloads) => {
        for (const [name, digest] of downloads) {
          const url = await page.locator('a[href$="' + name + '"]').first().evaluate(a => a.href);
          assert.equal(url, folder + name);
          const response = await page.request.get(url);
          assert.equal(response.status(), 200);
          assert.equal(require('node:crypto').createHash('sha256').update(await response.body()).digest('hex'), digest, name);
        }
      };
      const checkStudy = async (folder, downloads, date = previous) => {
        await page.waitForURL(folder + 'index.html', {waitUntil: 'domcontentloaded'});
        assert.equal(page.url(), folder + 'index.html');
        assert.ok(await page.locator('time[datetime="' + date + '"]').count() > 0);
        assert.ok(await page.locator('#ergebnis').isVisible());
        assert.ok(await page.locator('table').first().isVisible());
        await checkDownloads(folder, downloads);
      };
      assert.match(await i1GrowthDelta.locator('#dust-i1-growth-delta-title').innerText(), /\bI1\.18\b/);
      const qgcBase = base + 'research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/';
      const qgcCard = page.locator('#x6-qgc-01');
      const qgcFiles = [
        ['X6_QGC_Pruefung.html', '6b49ddc58578a069d615787d358627c62fa2ac4107a19a18dbe173f7c18703be'],
        ['X6_QGC_Pruefung.pdf', '469bfac7d3c287cfc48b40bb631f2eba8930c2e59c98d69aed5fdf0c04e798cd'],
        ['X6_QGC_Pruefung.zip', '206b9cb2db68078eab952ff04e66562c0ee9c181a8b0951b1fd0dc8a1b6655b7'],
        ['pruefung/Lauf.txt', '2cf2476571019b0c860654cc54e1c4f986e1e1f64dbc8cf856a4d8c3d4df3f30'],
        ['pruefung/review/Numerik.txt', '10c817ce85291d316286a78a12b9b87a4bcbd245a1d59cb84b47bd42981d125c'],
        ['pruefung/SHA256SUMS', 'de48e80de565e0f6e18d9a29d817f18352411767a9d031929c4d74d27ae3b301']
      ];
      const mtp = [
        ['mtp-p0/X6_QGC_01_MTP_P0.html', '7e061afe525d29ea9710e90eb3e9324a5510fb27af37d9e3216356ce5fedd23b'],
        ['mtp-p0/X6_QGC_01_MTP_P0.pdf', '33a4da23eea8aceae2a971a61f5a794916e40f3a061d45d7dca76364d025b394'],
        ['X6_QGC_01_MTP_P0.zip', 'c83d47513df4da7bf548eb2eeb97c6eeffd67aba557a0c1afddf13db31a30a6b'],
        ['mtp-p0/SHA256SUMS', '4482849d76f42c6088319a9b2f97fd6df157279e1c0369f801d03d2988755e2d'],
        ['mtp-p0/Stellungen.csv', 'e9e139f6013c5e3730d577963dedd67a66ee190451bbc9b0e5123002566de3ae'],
        ['mtp-p0/Messplan.json', '90554590f2208514261cfd7f8b05f284cdc21a0e317e1b868d9297d4c75bd391']
      ];
      const designBase = base + 'research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/';
      const design = page.locator('#x6-qgc-02');
      const designFiles = [
        ['pruefung/X6_QGC_02.html', '6054305cc54acc40917d5e6d4fae006ba99758507c5f5cf0f52d16ad8fae207d'],
        ['pruefung/X6_QGC_02.pdf', 'e538cef9575619a5b0171995b826379f62a560ccbde9058f980c322b39e4ddfd'],
        ['X6_QGC_02.zip', 'f4e1d6eb3511ee9812bda83a1321a104add01d935f2a8df51cb95b0e3ba4e9d1'],
        ['pruefung/X6_QGC_02_Stellprobe.pdf', 'fbcd6b3879df07565c76768a6fe1747fac32811cd3dfb649741abcb0c5014a54'],
        ['pruefung/SHA256SUMS', 'ed9128d12ffee1b2f9f5eae6680de05e1b0b29769d3a7a221485f70cfd7d989f'],
        ['pruefung/Winkel.csv', '99c9fa4f88096b14b9427169a5959365ce169ac17a8fff338a74246f39fbbb64'],
        ['pruefung/Pruefplan.json', 'f33fa74e6e719d547b8b7dcde9e03a0c7ef338e18b32bd6a7885df6af6bd3d64'],
        ['pruefung/Stueckliste.json', '1e820bae5f6d4ee02ced0f310ac89936cdb5e81360ded0dd2dcb57297eea3868'],
        ['pruefung/Optik.txt', '8c574fd8d6b839dd836d6f2ef54a05d55efe66c3daf6a30acd6366747c3bcaba'],
        ['pruefung/Budget.txt', 'e7104437e89378276564507b1351834d1e7755c4beaec8ec1969ee5d509c1012'],
        ['pruefung/Kontrast.txt', 'ef6f2ccd1e544156539d621cb085e7e8bc222a57b776018efe4f610174c3ebac'],
        ['pruefung/Oeffnung.txt', '63eb3312e65fa50e01cc6ef295c993333b2a72dc7f672aa3d63dd33f751c2faa']
      ];
      const testBase = base + 'research/rax_cqg/dust_collapse/x6_qgc_03_v0_1/';
      const testCard = page.locator('#x6-qgc-03');
      const testFiles = [
        ['pruefung/X6_QGC_03.html', '8f585941c8d63aee4b845e33d57313703b3db20ef9294bac9c3a5dbfcc9a43b0'],
        ['pruefung/X6_QGC_03.pdf', '62c99b9661ed276b5b3cfc2f8f30f6365ffa47a787bc15c7f1c5b58fc5b05167'],
        ['X6_QGC_03.zip', '97e3a259ef4d6a98612aae006c2f08a79a208af3a4e072dbacc44fe5069ac737'],
        ['pruefung/Analyse.txt', 'dc5fa96bc0f30c2ff242ed5c3f99e1852f204a1211fbb225764a31e446d8d81b'],
        ['pruefung/Pruefplan.json', 'a3a8a54d06cc0c0cb0b6e490652fe81d1e05b9b6b0ca77fd24b0e5741ed82223'],
        ['pruefung/SHA256SUMS', 'df871c038d7d25cc8c139b8e3e32c6b00ba0fd18246d6acebe983b6f85f5b28f'],
        ['pruefung/Stellungen.csv', '994a90960a91d6356ec725a092a2b6786009d44e089f6c224bc308b0fd081380'],
        ['pruefung/Zeuge.txt', '192809d5b0c9c03585722dadebf15781413a339c9f0608f7a9b69869806f6aab'],
        ['pruefung/q03_halter/Lauf.txt', '222dd642a9a0fa1a27cb3c60e0bf8b066702615e5f9cf11a09fb51e5a8caac33'],
        ['pruefung/q03_kontrolle/Lauf.txt', '1295f05c3ae76d267e69321ac55ae01ce4c798e98642cf37899d9e010703b3ad'],
        ['pruefung/q03_optik/Grenzen.txt', '0935db5eb72364aec04c9017d6e1fd35d47b6212934bcf96f7d48145c06c7528'],
        ['pruefung/q03_spektrum/Lauf.txt', '987ad11daa7a125a3588d80630128b59d1c5c34d0e90b341fc7232fba9b43ba0'],
        ['pruefung/q03_test/Lauf.txt', 'ef3b2c5e50ec98240e60ce04e620aca07c67e3d24e60a50fd74cd5c8beab5347']
      ];
      const integrationBase = base + 'research/rax_cqg/dust_collapse/x6_qgc_04_v0_1/';
      const integrationCard = page.locator('#x6-qgc-04');
      const integrationFiles = [
        ['pruefung/X6_QGC_04.html', '0d6cdbb67e0e5206ea8ab657c4b94ceb1179bd23b45b7b5cbd37885864bf90da'],
        ['pruefung/X6_QGC_04_Stellprobe.pdf', 'f08e5d7b6c2d0f93398b31dda02cdea55fa223da143559d974c6fc7fc910057e'],
        ['pruefung/X6_QGC_04.pdf', '7475a557aabac769973509656b4a47e4d509848370daa450818e53f3e72ef8fd'],
        ['X6_QGC_04.zip', '07834cd91dba49b0a5b3fb3c1f8f1b74e531e1965b246b31dd583ac7796d9982'],
        ['pruefung/SHA256SUMS', '41cd487d44a79e219fd67e02a4682151167d22ffad8ee999aa73545a2a2b2395'],
        ['pruefung/Pruefplan.json', 'd19f663d605ef3c99fc68d34e993e64fa7bdf4bd50dc7977ebfad31bacacc61a'],
        ['pruefung/M2.csv', '4e66e0fb47cd320c144fdb837c71f1b21e540d085c4aa97af45d47bc919197d3'],
        ['pruefung/q04_ort/Folge.csv', 'a2c4a7d4a2efe6289972bcdc3cf0cad5b321ef24b3e7b0e84a168b672647075b'],
        ['pruefung/Gruppen.csv', '59cd7b97da45dc39429352aa8f3efaeb1984757d21e9cb486941ce20111febf5'],
        ['pruefung/Proben.csv', 'c230d5fe61a684ea5fb67aedebfee0535e545520c2fdbd43d81a5654fe83abc7'],
        ['pruefung/Messbogen.json', '46b29f1b5145b82bf6b23f6e22d4a66b8c36ee750df57e0e31ffec4282fbc2f0'],
        ['pruefung/Moden.txt', 'e77ecb5a24d42c3d99ed8577a0ca3da2f764da76b9ce0369eb25abbcf498ee8c']
      ];
      assert.match(await update.locator('a').innerText(), /X6-SCALE N959–N968\b/);
      assert.match(await i1Relay3.locator('#dust-i1-relay3-title').innerText(), /\bI1\.21\b/);
      assert.match(await i1Sum3.locator('#dust-i1-sum3-title').innerText(), /\bI1\.20\b/);
      assert.match(await i1Clock3.locator('#dust-i1-clock3-title').innerText(), /\bI1\.19\b/);
      assert.equal(await update.locator('a').evaluate(a => a.href), scaleN968 + 'index.html');
      assert.match(await integrationCard.innerText(), /X6-QGC-04/);
      assert.equal(await integrationCard.locator('a').first().evaluate(a => a.href), integrationBase + 'index.html');
      assert.match(await integrationCard.innerText(), /Hardware NOT_RUN · P3 HOLD/);
      assert.deepEqual(await integrationCard.locator('a').evaluateAll(links => links.map(a => a.href)),
                       ['index.html', integrationFiles[0][0] + '#s10', integrationFiles[1][0],
                        integrationFiles[2][0], integrationFiles[3][0]].map(name => integrationBase + name));
      assert.match(await testCard.innerText(), /Hardware NOT_RUN · P3 HOLD/);
      assert.deepEqual(await testCard.locator('a').evaluateAll(links => links.map(a => a.href)),
                       ['index.html', testFiles[0][0] + '#s6', testFiles[0][0] + '#s10',
                        testFiles[1][0], testFiles[2][0]].map(name => testBase + name));
      assert.match(await design.innerText(), /Hardware NOT_RUN · P3 HOLD/);
      assert.deepEqual(await design.locator('a').evaluateAll(links => links.map(a => a.href)),
                       ['index.html', designFiles[0][0] + '#weg', designFiles[1][0], designFiles[2][0]].map(name => designBase + name));
      assert.match(await qgcCard.innerText(), /Hardware NOT_RUN · P3 HOLD/);
      assert.deepEqual(await qgcCard.locator('a').evaluateAll(links => links.map(a => a.href)),
                       ['index.html', mtp[0][0] + '#s5', mtp[1][0], mtp[2][0]].map(name => qgcBase + name));
      const atlasPdf = 'X6_QGC_01_Bildatlas.pdf';
      const atlasZip = 'X6_QGC_01_Visualisierungen.zip';
      const previews = page.locator('.hero-visual .qgc-preview a');
      const originals = ['01_X6_QGC_01_Labor', '02_QDM_01', '07_QGC_01_Auslese'];
      assert.deepEqual(await previews.evaluateAll(links => links.map(a => a.href)),
                       originals.map(id => qgcBase + 'bilder/' + id + '.png'));
      assert.deepEqual(await previews.locator('img').evaluateAll(images =>
        images.map(img => [img.currentSrc, img.naturalWidth > 0, !!img.alt])),
        originals.map(id => [qgcBase + 'bilder/' + id + '.webp', true, true]));
      assert.equal(await page.locator('.atlas-links a').first().evaluate(a => a.href), qgcBase + 'index.html#bildatlas');
      assert.equal(await page.locator('.atlas-links a').last().evaluate(a => a.href), qgcBase + atlasPdf);
      assert.equal(await page.locator('.atlas-package a').evaluate(a => a.href),
                   'https://thomasmgfeller.github.io/x6-spectral-astrolabium/' + qgcBase.slice(base.length) + atlasZip);
      await update.locator('a').click();
      await checkStudy(scaleN968, [
        ['SHA256SUMS', '4ebc0b0cf3a186655edf46f7ad55a2a1d80420ceeb06788a21a4da7842163f7b'],
        ['X6_SCALE_N959_N968.pdf', '486adbe456883d5511b84015d7eaf89995d3022c6f313b0c406250a7885cab26'],
        ['X6_SCALE_N959_N968_Pruefpaket.zip', 'd9d8364a121b526a82ad3457bf3f7943b19b26290eea246fbd840028a6f7ee89'],
      ], dec31);
      for (const id of ['#en', '#de']) {
        await page.locator(id).click();
        assert.equal((await page.locator('#verdict').innerText()).trim(), 'STOP');
        assert.equal(await page.locator('html').getAttribute('lang'), id.slice(1));
      }
      await page.locator('#err').focus();
      await page.keyboard.press('End');
      assert.match(await page.locator('#read').innerText(), /0,00477/);
      checks.push((lang || 'en') + ' N959–N968 internal force, decision and downloads');
      await page.goto(scaleN958 + 'index.html');
      await checkStudy(scaleN958, [
        ['SHA256SUMS', '2156b1331ffe51414848a5f1dbcebc0e787c8e14f63e40d03b1b4a5c4da4d25c'],
        ['X6_SCALE_N949_N958.pdf', '1ec69a308f8acc0767781ced2ccc90b207b9bfe41a4623a7e34d7de68dc991e3'],
        ['X6_SCALE_N949_N958_Pruefpaket.zip', 'd4168fe01b6e42f68f757d8aebb8e80fa85a7e695df315f03342d80857155e6e'],
      ], dec31);
      for (const id of ['#en', '#de']) {
        await page.locator(id).click();
        assert.equal((await page.locator('#verdict').innerText()).trim(), 'STOP');
        assert.equal(await page.locator('html').getAttribute('lang'), id.slice(1));
      }
      await page.locator('#err').focus();
      await page.keyboard.press('End');
      assert.match(await page.locator('#read').innerText(), /3,2523/);
      checks.push((lang || 'en') + ' N949–N958 moving reference, decision and downloads');
      await page.goto(scaleN948 + 'index.html');
      await checkStudy(scaleN948, [
        ['SHA256SUMS', 'd12c7fc086e165d4e525deb1524fe0af3859b43d807197e50c8770222338a2d4'],
        ['X6_SCALE_N939_N948.pdf', '54da01aa21d7bc5326bdcf5130e2adc4e684d51c282654202f5a9a11aa361977'],
        ['X6_SCALE_N939_N948_Pruefpaket.zip', 'b7cbc3fdf3ed2865ef1675f2f3ff8972976f491abf66c32803e53fd29b1d17dc'],
      ], dec31);
      for (const id of ['#en', '#de']) {
        await page.locator(id).click();
        assert.equal((await page.locator('#verdict').innerText()).trim(), 'STOP');
        assert.equal(await page.locator('html').getAttribute('lang'), id.slice(1));
      }
      checks.push((lang || 'en') + ' N939–N948 passive return, decision and downloads');
      await page.goto(scaleN938 + 'index.html');
      await checkStudy(scaleN938, [
        ['SHA256SUMS', '156247cdcc773aa71bafde4ad2c55b463645091a4ab8078630b0259770a46134'],
        ['X6_SCALE_N929_N938.pdf', 'e662d9d0fb077c704733051e2dc43bae0879641c6f228bfeba50096cc144ff22'],
        ['X6_SCALE_N929_N938_Pruefpaket.zip', '26f02ad25f3f96548b245d843fa39a653aa37340f2b3deda7dc440305544731b']
      ], dec30);
      await page.locator('#en').click();
      assert.equal(await page.locator('#verdict').innerText(), 'Certified');
      await page.locator('#early').click();
      assert.equal(await page.locator('#verdict').innerText(), 'Too early');
      await page.locator('#late').click();
      assert.equal(await page.locator('#verdict').innerText(), 'Too late');
      await page.locator('#de').click();
      await page.locator('#reset').click();
      assert.equal(await page.locator('#verdict').innerText(), 'Nachgewiesen');
      checks.push((lang || 'en') + ' N929–N938 elastic storage, controls and downloads');
      await page.goto(scaleN928 + 'index.html');
      await checkStudy(scaleN928, [
        ['SHA256SUMS', '18f55a3372dac9cc10cbde225850c4e7c214d652d8cb39e0e13e973c687dc131'],
        ['X6_SCALE_N919_N928.pdf', '8417fb4cf12779ad881707c8941afd027eed78616895bba0165791b04b88a56a'],
        ['X6_SCALE_N919_N928_Pruefpaket.zip', '0ad9dff5fcd60750cfcabefe024160c70198223f68f41ed5447dcb0c076279cf']
      ], dec30);
      await page.locator('#en').click();
      assert.equal(await page.locator('#verdict').innerText(), 'Positive');
      await page.locator('#open').click();
      assert.equal(await page.locator('#verdict').innerText(), 'Neutral');
      await page.locator('#cross').click();
      assert.equal(await page.locator('#verdict').innerText(), 'Negative');
      await page.locator('#de').click();
      await page.locator('#zero').click();
      assert.equal(await page.locator('#verdict').innerText(), 'Neutral');
      checks.push((lang || 'en') + ' N919–N928 loaded transfer, controls and downloads');
      await page.goto(scaleN918 + 'index.html');
      await checkStudy(scaleN918, [
        ['SHA256SUMS', 'f12bbabae554381639f6d30cc974d8611c43821b05bd5ef5b4f3dac6f075fa81'],
        ['X6_SCALE_N909_N918.pdf', '8e150597ba7ef94b9f29765ec02d7a92273d1f6ede8b751c68137ed4f6e0ee42'],
        ['X6_SCALE_N909_N918_Pruefpaket.zip', '93d8fc9f40c349fd12ef944e8b0a124392b355ea5a033693728b97c398033485']
      ], dec30);
      await page.locator('#en').click();
      assert.equal(await page.locator('#verdict').innerText(), 'Within bounds');
      await page.locator('#factor').fill('35');
      assert.equal(await page.locator('#verdict').innerText(), 'Outside guarantee');
      await page.locator('#de').click();
      await page.locator('#reset').click();
      assert.equal(await page.locator('#verdict').innerText(), 'Im sicheren Bereich');
      checks.push((lang || 'en') + ' N909–N918 phase, common threshold and downloads');
      await page.goto(scaleN908 + 'index.html');
      await checkStudy(scaleN908, [
        ['SHA256SUMS', '40db2cb2e4d35f6514a88cff8fb5f00858f6c499a970ab9f29b62d08c9495098'],
        ['X6_SCALE_N899_N908.pdf', '3c08b5d01b3d813a39ea2abdcb2ea38f744d46b009b859ead23d4aa6afb2b56c'],
        ['X6_SCALE_N899_N908_Pruefpaket.zip', '88c6fcd4dd1e84b57d123a26cd1eae8e61c43a1bee7c09126191276d46a1640e']
      ], dec30);
      assert.equal(await page.locator('#reading').innerText(), '23.016');
      await page.locator('#Y').click();
      assert.equal(await page.locator('#reading').innerText(), '23.852');
      await page.locator('#en').click();
      await page.locator('#L').click();
      assert.equal(await page.locator('#verdict').innerText(), 'False signal');
      await page.locator('#W').click();
      assert.equal(await page.locator('#verdict').innerText(), 'Neutral');
      checks.push((lang || 'en') + ' N899–N908 margins, third stage and downloads');
      await page.goto(scaleN898 + 'index.html');
      await checkStudy(scaleN898, [
        ['SHA256SUMS', '84dc3386b503c9a4f6ded37e2d763847d5f3f8402920340fd8f38c3a793b786b'],
        ['X6_SCALE_N889_N898.pdf', '372210b4af8fb4e48cf22e072cfb97a26faed060870e19c3eca3b232227bf968'],
        ['X6_SCALE_N889_N898_Pruefpaket.zip', 'e8af4c042d2fa199ea8b144fba86e0c0d4d307d4dbff271e679602a5bcc445c7']
      ], dec30);
      assert.equal(await page.locator('#verdict').innerText(), 'Fehlsignal');
      for (const mode of ['nom','both']) {
        await page.locator('#' + mode).click();
        assert.equal(await page.locator('#verdict').innerText(), 'Neutral');
        assert.equal(await page.locator('#reading').innerText(), '0');
      }
      await page.locator('#en').click();
      await page.locator('#one').click();
      assert.equal(await page.locator('#reading').innerText(), '−0.399685');
      assert.equal(await page.locator('#verdict').innerText(), 'False signal');
      checks.push((lang || 'en') + ' N889–N898 null, common and independent starts, downloads');
      await page.goto(scaleN888 + 'index.html');
      await checkStudy(scaleN888, [
        ['SHA256SUMS', '5ed51f7d01a6d431b9820c103f889884592bd7ab1da7c430e879d8f71d130bd7'],
        ['X6_SCALE_N879_N888.pdf', '2c8436ebea2e2360230e7c5d1602a6d940dfe6ba4dbaa6c17473275813506ae3'],
        ['X6_SCALE_N879_N888_Pruefpaket.zip', '4fd0356605026c5bf5233872f3be9ca6fff1012bc133ecb72c16da3678fe9ead']
      ], dec30);
      assert.equal(await page.locator('#verdict').innerText(), 'Nein');
      await page.locator('#minus').click();
      assert.equal(await page.locator('#verdict').innerText(), 'Ja');
      await page.locator('#zero').click();
      assert.equal(await page.locator('#verdict').innerText(), 'Offen');
      await page.locator('#en').click();
      assert.equal(await page.locator('#verdict').innerText(), 'Open');
      await page.locator('#plus').click();
      assert.equal(await page.locator('#verdict').innerText(), 'No');
      await page.locator('#delta').fill('-3000');
      assert.equal(await page.locator('#verdict').innerText(), 'Yes');
      checks.push((lang || 'en') + ' N879–N888 regeneration, zero and downloads');
      await page.goto(scaleN878 + 'index.html');
      await checkStudy(scaleN878, [
        ['SHA256SUMS', 'fd9c1267653358980dab38c37b0f35bb5ef82d50857213aacdd08945c9b832b8'],
        ['X6_SCALE_N869_N878.pdf', '315e69fe1b5d5fabf6fc939759c562bd62b6b65eff71933a5d4d4455c36d1fd3'],
        ['X6_SCALE_N869_N878_Pruefpaket.zip', 'e1d3320bc35abf370151b5490bd8039c9fa5613e526e486cadacaa16082ba341']
      ], dec30);
      assert.equal(await page.locator('#verdict').innerText(), 'Nein');
      await page.locator('#minus').click();
      assert.equal(await page.locator('#verdict').innerText(), 'Ja');
      await page.locator('#zero').click();
      assert.equal(await page.locator('#verdict').innerText(), 'Offen');
      await page.locator('#en').click();
      assert.equal(await page.locator('#verdict').innerText(), 'Open');
      await page.locator('#plus').click();
      assert.equal(await page.locator('#verdict').innerText(), 'No');
      await page.locator('#delta').fill('-3000');
      assert.equal(await page.locator('#verdict').innerText(), 'Yes');
      checks.push((lang || 'en') + ' N869–N878 split clock, zero and downloads');
      await page.goto(scaleN868 + 'index.html');
      await checkStudy(scaleN868, [
        ['SHA256SUMS', 'ea83d61f5d62944bf5a7118f8c78d8ce44e4501b7ff145038f51d98b89160add'],
        ['X6_SCALE_N859_N868.pdf', 'bc643f608a7f4221f1a293970affbde2271a548be3ff306aac1bc9abdf32b15a'],
        ['X6_SCALE_N859_N868_Pruefpaket.zip', '80ea8db9c84f499e568ae164e8174ff898d32b5870afff47cb113fa27d20097e']
      ], dec30);
      assert.equal(await page.locator('#verdict').innerText(), 'Nein');
      await page.locator('#minus').click();
      assert.equal(await page.locator('#verdict').innerText(), 'Ja');
      await page.locator('#zero').click();
      assert.equal(await page.locator('#verdict').innerText(), 'Offen');
      await page.locator('#en').click();
      assert.equal(await page.locator('#verdict').innerText(), 'Open');
      await page.locator('#plus').click();
      assert.equal(await page.locator('#verdict').innerText(), 'No');
      await page.locator('#delta').fill('-3000');
      assert.equal(await page.locator('#verdict').innerText(), 'Yes');
      checks.push((lang || 'en') + ' N859–N868 clock change, zero and downloads');
      await page.goto(scaleN858 + 'index.html');
      await checkStudy(scaleN858, [
        ['SHA256SUMS', 'b151f960e3ab5c2ae718686ec1372d29395c8ee5ed6b1d3c6489a106e38e9fea'],
        ['X6_SCALE_N849_N858.pdf', '848485bed2c1851371d931ed28715a4615aa4aa363eb545aa69ede18ba85f10b'],
        ['X6_SCALE_N849_N858_Pruefpaket.zip', '7c14be2d41a42698b51a79442e2044a5b6c181af0780d8fffae7bccee48be663']
      ], dec30);
      assert.equal(await page.locator('#verdict').innerText(), 'Nein');
      await page.locator('#plus').click();
      assert.equal(await page.locator('#verdict').innerText(), 'Ja');
      await page.locator('#zero').click();
      assert.equal(await page.locator('#verdict').innerText(), 'Offen');
      await page.locator('#en').click();
      assert.equal(await page.locator('#verdict').innerText(), 'Open');
      await page.locator('#minus').click();
      assert.equal(await page.locator('#verdict').innerText(), 'No');
      await page.locator('#delta').fill('3000');
      assert.equal(await page.locator('#verdict').innerText(), 'Yes');
      checks.push((lang || 'en') + ' N849–N858 clock change, zero and downloads');
      await page.goto(scaleN848 + 'index.html');
      await checkStudy(scaleN848, [
        ['SHA256SUMS', 'b0cfaaf8ad89652aad632482bb5b134964b66dce331b48cd60b2295b79b158b8'],
        ['X6_SCALE_N839_N848.pdf', '2200c186f0680fbe41b6c7500c48df25863f5beacc2fc0910ffb79d73e124055'],
        ['X6_SCALE_N839_N848_Pruefpaket.zip', '4e49cd598e0fc74854ce226cd5726afcedaae7b6c72e6e2c88f7484806efb27a']
      ], dec30);
      assert.equal(await page.locator('#verdict').innerText(), 'Nein');
      await page.locator('#sample1').click();
      assert.equal(await page.locator('#verdict').innerText(), 'Ja');
      await page.locator('#en').click();
      assert.equal(await page.locator('#verdict').innerText(), 'Yes');
      await page.locator('#clock').fill('3.3');
      assert.equal(await page.locator('#verdict').innerText(), 'Open');
      await page.locator('#sample0').click();
      assert.equal(await page.locator('#verdict').innerText(), 'No');
      await page.locator('#weight').fill('0.04');
      assert.equal(await page.locator('#verdict').innerText(), 'Open');
      checks.push((lang || 'en') + ' N839–N848 local readout, abstention and downloads');
      await page.goto(scaleN838 + 'index.html');
      await checkStudy(scaleN838, [
        ['SHA256SUMS', 'e86189eaee35b035173aa01d0762c54c7214e236499370299057a93a0132af4c'],
        ['X6_SCALE_N829_N838.pdf', '7efb05a01580eaf96dc0e6a391c209d6f1527e8516a906f7b1cd42714287c8db'],
        ['X6_SCALE_N829_N838_Pruefpaket.zip', 'a32ce1d15bd1cf15f239491a99c7948e485d6a0b6293a451aaa08e70034d06c0']
      ], dec30);
      for (const mode of ['A','B']) {
        await page.locator('#'+mode).click();
        for (const s of [0,1,2]) {
          await page.locator('#s'+s).click();
          const last = mode === 'A' && s === 2;
          assert.equal(await page.locator('#verdict').innerText(), 'Widerspruch an ' + (last ? 'V' : 'U'));
          assert.equal(await page.locator('circle.fail').getAttribute('id'), last ? 'V' : 'U');
          assert.ok((await page.locator('#bound').innerText()).includes('−'+(mode === 'A' ? [34,8,15][s] : 17)+'('));
        }
      }
      await page.locator('#en').click();
      assert.equal(await page.locator('#verdict').innerText(), 'Contradiction at U');
      checks.push((lang || 'en') + ' N829–N838 circuits, six sign bounds and downloads');
      await page.goto(scaleN828 + 'index.html');
      await checkStudy(scaleN828, [
        ['SHA256SUMS', '23854f7151aacbbacf93d92d213518a8271cac8296c33ce6d370a88756e24a65'],
        ['X6_SCALE_N819_N828.pdf', '8997cbe18aa9c92492b2d7d557df04446f879f300106230e5bcea7e476126379'],
        ['X6_SCALE_N819_N828_Pruefpaket.zip', 'c42906a1dc011be33f0aa44f3ed86f38474902de73080be0768b7c1a421fc0cd']
      ], dec30);
      for (const [id, answer] of [['twoR','Zulässig'],['threeR','Zulässig'],['s0','Nicht anwendbar'],['twoQ','Überlast'],['none','Keine Lösung']]) {
        await page.locator('#'+id).click();
        assert.equal(await page.locator('#verdict').innerText(),answer);
        assert.equal(await page.locator('#'+id).getAttribute('aria-pressed'),'true');
      }
      checks.push((lang || 'en') + ' N819–N828 joint reader, load and downloads');
      await page.goto(scaleN818 + 'index.html');
      await checkStudy(scaleN818, [
        ['SHA256SUMS', '4ba0239d191a782c8c539ddc2e482ac67e4d78b8bc0e253154852680a9597e1e'],
        ['X6_SCALE_N809_N818.pdf', '0858a8a2b645b2e136be70061190e479206d57335c30681bc3d7a3a2fdb6d03d'],
        ['X6_SCALE_N809_N818_Pruefpaket.zip', 'ea5495c6d49aa4a3c277353d92a15e87bf5149161ba5815ee6833944689a214f']
      ], dec30);
      for (const [id, answer] of [['pair','1 von 9'],['triple','3 von 9'],['all','9 von 9']]) {
        await page.locator('#'+id).click();
        assert.equal(await page.locator('#verdict').innerText(),answer);
        assert.equal(await page.locator('#'+id).getAttribute('aria-pressed'),'true');
      }
      checks.push((lang || 'en') + ' N809–N818 clock response, causal access and downloads');
      await page.goto(scaleN808 + 'index.html');
      await checkStudy(scaleN808, [
        ['SHA256SUMS', '8def7dc3151c0a2703f21c8ebfb108ae07fb0d9dbaad70d80426b04ec9f457f0'],
        ['X6_SCALE_N799_N808.pdf', '8aebff8ddf85a079aaf8d6cad46dfae95dfa04531567905fac30095fa250a8cd'],
        ['X6_SCALE_N799_N808_Pruefpaket.zip', 'b5e2f5b632a55212c668731baa64ff232474f60fe6f2c0841749d4e89b499a84']
      ], dec29);
      for (const [id, answer] of [['cc','AB erlaubt'],['aa','AB abgelehnt']]) {
        await page.locator('#'+id).click();
        assert.equal(await page.locator('#verdict').innerText(),answer);
        assert.equal(await page.locator('#'+id).getAttribute('aria-pressed'),'true');
      }
      checks.push((lang || 'en') + ' N799–N808 energy, causal availability and downloads');
      await page.goto(scaleN798 + 'index.html');
      await checkStudy(scaleN798, [
        ['SHA256SUMS', '2a4f72a44951e58851d653668187e171b40c219696d95d82a873ea97de173efb'],
        ['X6_SCALE_N789_N798.pdf', 'a9aa23e7ce542933be2634c0d8074d7aedaff6de26b39935cdf84e2c6f73c798'],
        ['X6_SCALE_N789_N798_Pruefpaket.zip', '1c0c9433e70b32590e96bca3594822e88e388ea81643b9b1599c3fe7d5225f7c']
      ], dec29);
      for (const [id, answer] of [['csg','12,16 %'],['x6','5,56 %']]) {
        await page.locator('#'+id).click();
        assert.equal(await page.locator('#verdict').innerText(),answer);
        assert.equal(await page.locator('#'+id).getAttribute('aria-pressed'),'true');
      }
      checks.push((lang || 'en') + ' N789–N798 unmarked orders, full interleavings and downloads');
      await page.goto(scaleN788 + 'index.html');
      await checkStudy(scaleN788, [
        ['SHA256SUMS', 'b27f43cbcad91d8933baba0a8f72fa03de5a22e9254ed86834ca5f5542f0245d'],
        ['X6_SCALE_N779_N788.pdf', 'ac049824c4f7fd2feb1985567d21d70c8d3f891f1f22e7dfe3faf8ce12f62675'],
        ['X6_SCALE_N779_N788_Pruefpaket.zip', '69b9f74143adde4b4495ffd411cd6e030c8bd12b83fb0868b56bb5002b0fdb47']
      ], dec29);
      for (const [id, answer] of [['csg','4/45'],['x6','1/18']]) {
        await page.locator('#'+id).click();
        assert.equal(await page.locator('#verdict').innerText(),answer);
        assert.equal(await page.locator('#'+id).getAttribute('aria-pressed'),'true');
      }
      checks.push((lang || 'en') + ' N779–N788 conditional endpoint laws and downloads');
      await page.goto(scaleN778 + 'index.html');
      await checkStudy(scaleN778, [
        ['SHA256SUMS', '650d0bf5bbdf306558442b8e5662c95fbe57b800b9a6a0bc512d9a056610f651'],
        ['X6_SCALE_N769_N778.pdf', '774b9f9a2d19ef1d7eca373699a17b8d050811fdba45f5ad6f72a7a486d56281'],
        ['X6_SCALE_N769_N778_Pruefpaket.zip', '29bd44f43e1974fed0b470c2c4235256d116a2264ba57f57548b3af6c4bcb5c9']
      ], dec29);
      for (const [id, answer] of [['tausch','Stopp bei AB'],['original','Vier Erfolge']]) {
        await page.locator('#'+id).click();
        assert.equal(await page.locator('#verdict').innerText(),answer);
        assert.equal(await page.locator('#'+id).getAttribute('aria-pressed'),'true');
      }
      checks.push((lang || 'en') + ' N769–N778 path covariance, swap and downloads');
      await page.goto(scaleN768 + 'index.html');
      await checkStudy(scaleN768, [
        ['SHA256SUMS', '08da2a1e33047a06776f7c2f1c9b21f053bdf38f64ab51ac54cbd10ece8e5ddd'],
        ['X6_SCALE_N759_N768.pdf', '973f5f7ff4cea3230843ccd8e9659defb6d148203bd7174b6db8e1da99015011'],
        ['X6_SCALE_N759_N768_Pruefpaket.zip', 'd900ebc6cd33baab6a9c6a3b11a4fc838cd5ddd52989de8603f6bf177d5c789a']
      ], dec29);
      for (const [id, answer] of [['past','0'],['self','1'],['clock','0 oder 9'],['frame','3']]) {
        await page.locator('#'+id).click();
        assert.equal(await page.locator('#count').innerText(),answer);
        assert.equal(await page.locator('#verdict').innerText(), id==='frame'?'Nur mit Vorgabe':'Keine Trennung');
        assert.equal(await page.locator('#'+id).getAttribute('aria-pressed'),'true');
      }
      checks.push((lang || 'en') + ' N759–N768 causal access, clock, external snapshot and downloads');
      await page.goto(scaleN758 + 'index.html');
      await checkStudy(scaleN758, [
        ['SHA256SUMS', '6a6cba67ad8d3c258cb497587e053df485a0b96315f93de125da227589082677'],
        ['X6_SCALE_N749_N758.pdf', 'f9363261fb6dbf3fa75ec2ad973434009f33e6a3b368d7edbffb97f258feeff4'],
        ['X6_SCALE_N749_N758_Pruefpaket.zip', 'd640cf4376d9476006c5aa6ec1bfedca2fa2c81c2ce5f954980c1fb2311f0c8c']
      ], dec29);
      for (const [id, matrix] of [['pos','200020002'],['neg','200011011']]) {
        await page.locator('#'+id).click();
        await page.locator('#k3').click();
        assert.equal((await page.locator('#matrix b').allTextContents()).join(''), matrix);
        assert.equal(await page.locator('#verdict').innerText(),'Unterscheidbar');
        for(let k=0;k<=9;k++){
          await page.locator('#k'+k).click();
          assert.equal(await page.locator('#verdict').innerText(), k>=2 && k<=7?'Unterscheidbar':'Mehrdeutig');
        }
        assert.equal((await page.locator('#matrix b').allTextContents()).join(''), '211121112');
      }
      checks.push((lang || 'en') + ' N749–N758 both groupings, ten cuts and downloads');
      await page.goto(scaleN748 + 'index.html');
      await checkStudy(scaleN748, [
        ['SHA256SUMS', '1c9e02f767371d2d875083c711aa39bd9bbb4b64bdc29b8c79da3f1daac806a4'],
        ['X6_SCALE_N739_N748.pdf', 'b8e1b18b8ed353ebb0d58f7a2f99112f776e331bd634e62cd96e505b8481953a'],
        ['X6_SCALE_N739_N748_Pruefpaket.zip', 'baaa3dc23feac1e70d2f2ab5d544b13ad6128e77ff21d26cbd778c8f3a652f07']
      ], dec29);
      for (const [option, left, right, total, added] of [
        ['x','310121013','310121013','7 / 7','5 / 5'],
        ['y','310022112','310112022','7 / 7','6 / 6'],
        ['ci','310022112','310022112','7 / 7','6 / 6'],
        ['ss','310022112','220211013','7 / 7','6 / 3']]) {
        await page.locator('#all').click();
        await page.locator('#'+option).click();
        assert.equal((await page.locator('#ma b').allTextContents()).join(''), left);
        assert.equal((await page.locator('#mb b').allTextContents()).join(''), right);
        assert.equal(await page.locator('#counts').innerText(),total);
        await page.locator('#delta').click();
        assert.equal(await page.locator('#counts').innerText(),added);
      }
      checks.push((lang || 'en') + ' N739–N748 four paths, past boundary and downloads');
      await page.goto(scaleN738 + 'index.html');
      await checkStudy(scaleN738, [
        ['SHA256SUMS', 'f64f296cb4e36f0562af5241080ece5e4106ddc4f936a79769fbf5d0726544b0'],
        ['X6_SCALE_N699_N738.pdf', '5833748e84bd372f7eaf49ef946a89de2f4f13eb5aaf94099c9585b9efc562dd'],
        ['X6_SCALE_N699_N738_Pruefpaket.zip', '1d318988e08a9743765dd372000e52402ea64aa48b338c77d427fb121378104b']
      ], dec29);
      for (const [angle, value] of [[0,'100'],[90,'50'],[180,'0'],[270,'50']]) {
        await page.locator('#phase' + angle).click();
        assert.equal(await page.locator('#px').innerText(), value);
        assert.equal(await page.locator('#mix').innerText(), '50');
      }
      await page.locator('#lost').click();
      assert.equal(await page.locator('#finish').innerText(), '10,86');
      checks.push((lang || 'en') + ' N699–N738 phase, lost receipt and downloads');
      await page.goto(scaleN698 + 'index.html');
      await checkStudy(scaleN698, [
        ['SHA256SUMS', 'd0ae606e8556b93b5ef68255e0ee0cd29c3deb532bb198fdc0a179b63f11f6e4'],
        ['X6_SCALE_N659_N698.pdf', '4cac89b90e9e0287800004aed64d832932b35de5a54c3b127eeddcb33aa18370'],
        ['X6_SCALE_N659_N698_Pruefpaket.zip', '5c8cb45f007b8729116ee20841aa5794420baae3c92270193080b9af8c8555c4']
      ], dec29);
      for (const [mode, count] of [['repeat','1'], ['split','0'], ['cycle','1'], ['next','0']]) {
        await page.locator('#' + mode).click();
        assert.equal(await page.locator('#count').innerText(), count);
      }
      checks.push((lang || 'en') + ' N659–N698 invariant choices and downloads');
      await page.goto(scaleN658 + 'index.html');
      await checkStudy(scaleN658, [
        ['SHA256SUMS', 'b0c7437de545c52428f6c0e494707665f63c0f8200e5bc69ad022ca042fd5593'],
        ['X6_SCALE_N619_N658.pdf', '05c936cfa058413404c60159ca63368f0169f7284894297a44d7d59b506be942'],
        ['X6_SCALE_N619_N658_Pruefpaket.zip', '8d0be9558906e04689ef45441cde122c72410cbe7876b44411faab10cb0e9192']
      ], dec29);
      assert.equal(await page.locator('#four').innerText(), 'BB annehmen');
      assert.equal(await page.locator('#five').innerText(), 'BB ablehnen');
      for (const [pair, vote] of [['AA','ablehnen'], ['CC','annehmen']]) {
        await page.getByRole('button', {name:pair, exact:true}).click();
        for (const id of ['#four','#five']) assert.equal(await page.locator(id).innerText(), pair + ' ' + vote);
      }
      checks.push((lang || 'en') + ' N619–N658 causal memory and downloads');
      await page.goto(scaleN618 + 'index.html');
      await checkStudy(scaleN618, [
        ['SHA256SUMS', 'f782bc0744d26765e23c07d57d3a4cc9d8c286f2b32e571f8eb632768a19d855'],
        ['X6_SCALE_N579_N618.pdf', '3469af658a4c2ed16d72fdeecfd0df82efec8f3265049a2e2ddc2a219bf1bda9'],
        ['X6_SCALE_N579_N618_Pruefpaket.zip', 'c813c85f440448fab976be05a91def152746a01cd425ef55217324804ac39c48']
      ], dec29);
      assert.equal(await page.locator('#count').innerText(), '37');
      assert.equal(await page.locator('#load').innerText(), '24 689,41 · zulässig');
      await page.locator('#n').press('ArrowRight');
      assert.equal(await page.locator('#load').innerText(), '25 391,49 · über der Grenze');
      checks.push((lang || 'en') + ' N579–N618 branch capacity and downloads');
      await page.goto(scaleN578 + 'index.html');
      await checkStudy(scaleN578, [
        ['SHA256SUMS', '41ee97d7bbc67063eb163d7b34017466660907266dc6cfa28468c5378129cd78'],
        ['X6_SCALE_N539_N578.pdf', 'aa5464e0a7cab367938eff829f45f6470a42c63a3251bb9d4248961bf9c7ea9f'],
        ['X6_SCALE_N539_N578_Pruefpaket.zip', 'f329255e5a91c5b0becfa95626e8214798246260539f46840ecad01507218bba']
      ], dec29);
      assert.equal(await page.locator('#count').innerText(), '78');
      assert.match(await page.locator('#b').innerText(), /unter der Grenze/);
      await page.locator('#n').press('ArrowRight');
      assert.match(await page.locator('#b').innerText(), /über der Grenze/);
      checks.push((lang || 'en') + ' N539–N578 load limit and downloads');
      await page.goto(scaleN538 + 'index.html');
      await checkStudy(scaleN538, [
        ['SHA256SUMS', '2146087b9dfde5078c41fc910504536bf1f93673bd8debbc3dd18ac3313f824f'],
        ['X6_SCALE_N499_N538.pdf', 'bf7e98eeaacc5986f12e5258371df148f117f5247f7a216d409cb8dd484280bd'],
        ['X6_SCALE_N499_N538_Pruefpaket.zip', 'b35bb0fa203d72a7e5609d311ba70f0ddd95cbf7d37c10ca03055321ba41e6be']
      ], dec29);
      assert.equal(await page.locator('#dm').innerText(), '0,01190686');
      await page.locator('#mode').selectOption('fixed');
      assert.equal(await page.locator('#ry').innerText(), '−0,07117351');
      await page.locator('#edge').selectOption('0');
      assert.equal(await page.locator('#dm').innerText(), '0,00000000');
      checks.push((lang || 'en') + ' N499–N538 joint clocks and downloads');
      await page.goto(scaleN498 + 'index.html');
      await checkStudy(scaleN498, [
        ['SHA256SUMS', '7ec619512a4cf25c31cbf9a3e9468d6720336914f8d1e3fbc305939c06543765'],
        ['X6_SCALE_N459_N498.pdf', '45162515d36f7fd4cfef3260178e697907f3253eb2ade8d7e480fd1d20ece2cb'],
        ['X6_SCALE_N459_N498_Pruefpaket.zip', 'a57371cf2c3171251ca385038413bd8f68eb4229e7f1b812e445c13fe764d515']
      ], dec29);
      await page.locator('#mode').selectOption('freeX');
      assert.match(await page.locator('#rx').innerText(), /^0,000/);
      await page.locator('#mode').selectOption('late');
      assert.match(await page.locator('#verdict').innerText(), /verworfen/);
      checks.push((lang || 'en') + ' N459–N498 reader and downloads');
      await page.goto(scaleN458 + 'index.html');
      await checkStudy(scaleN458, [
        ['SHA256SUMS', '9945a5e41a6a2b85570909acec5403d27dc05be6eb0784588fafe0f9e1c5f750'],
        ['X6_SCALE_N419_N458.pdf', 'e995299a9439bd1c031fa28d92cdb0400ec8b76f05ae6c1e72d0c5799839d5d3'],
        ['X6_SCALE_N419_N458_Pruefpaket.zip', 'a8ecba9199744644bfa4953e842fb52171d6eb3b35c4ef585daa872803127bfa']
      ], dec28);
      const contactSize = page.viewportSize();
      await page.setViewportSize({width:360,height:900});
      await page.locator('#global').click();
      assert.match(await page.locator('#count').innerText(), /0 Lösungen/);
      assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
      await page.locator('#local').click();
      assert.match(await page.locator('#count').innerText(), /62 Lösungen/);
      await page.setViewportSize(contactSize);
      checks.push((lang || 'en') + ' N419–N458 clocks and downloads');
      await page.goto(scaleN418 + 'index.html');
      await checkStudy(scaleN418, [
        ['SHA256SUMS', '43c9adda0266fbb010f1208aae988cbb1a91d039f1396fd6cbb6d6d99ec2e709'],
        ['X6_SCALE_N379_N418.pdf', 'f7af58c8de55c7cbecc6f594d7a7a5803907863d9e4fe3266d7dfd845f7343e0'],
        ['X6_SCALE_N379_N418_Pruefpaket.zip', '549fcbaca2985c4e4218f90f802f89e685b28647390af0f2dd252ed981da338d']
      ], dec28);
      await page.locator('#cut').click();
      assert.match(await page.locator('#case').innerText(), /Nur A und B/);
      await page.locator('#ready').click();
      assert.match(await page.locator('#case').innerText(), /Alle fünf/);
      assert.equal(await page.locator('#all').innerText(), '7,79 %');
      await page.locator('#prob').press('End');
      assert.equal(await page.locator('#all').innerText(), '100,00 %');
      checks.push((lang || 'en') + ' N379–N418 delivery, completion and downloads');
      await page.goto(scaleN378 + 'index.html');
      await checkStudy(scaleN378, [
        ['SHA256SUMS', '24e56a8bbb2cac30fa756399a5d6c8027511b679779513c7008758dcf0ee9c4d'],
        ['X6_SCALE_N339_N378.pdf', '07f8f5404c557020dd65219db92b32efd6bbcefaf63e17967e5cd5669b83dabb'],
        ['X6_SCALE_N339_N378_Pruefpaket.zip', '661b7e5a93320b77276bdca6ab8bf38c3ebef830c45ee43fa84ced23ba561eb2']
      ], dec28);
      await page.locator('#second').click();
      assert.match(await page.locator('#fall').innerText(), /Alle fünf/);
      await page.locator('#first').click();
      assert.match(await page.locator('#fall').innerText(), /E bleibt allein/);
      assert.equal(await page.locator('#werte').innerText(), '88,33 %');
      await page.locator('#zahl').press('End');
      assert.equal(await page.locator('#werte').innerText(), '13,52 %');
      checks.push((lang || 'en') + ' N339–N378 order, probability and downloads');
      await page.goto(scaleN338 + 'index.html');
      await checkStudy(scaleN338, [
        ['SHA256SUMS', '6fda9699a2559799257fba05dc69f7e9a578a1e1c3fe3075255c18417dab594b'],
        ['X6_SCALE_N299_N338.pdf', '16dccff6fe6c0824c1a8678cbb7df136ea73856fe821c314f239bc91b4c35ca1'],
        ['X6_SCALE_N299_N338_Pruefpaket.zip', 'b65e9fa990623869cb849238315c2c0a12507c0e5d7979ced0edf2520485a758']
      ], dec28);
      assert.match(await page.locator('#quote').innerText(), /66 von 256/);
      await page.locator('#zahl').press('ArrowRight');
      assert.match(await page.locator('#quote').innerText(), /120 von 3.125/);
      checks.push((lang || 'en') + ' N299–N338 exact count and downloads');
      await page.goto(scaleN298 + 'index.html');
      await checkStudy(scaleN298, [
        ['SHA256SUMS', '9cef2cb6a9c1e2c24e092ee41a8c6376935d97b1456a4552b06ab1b3a7746353'],
        ['X6_SCALE_N259_N298.pdf', '62a0e6a26fa3ace3afaf8567ffd061c4093f2ba168732349f1e996c8ed86a2cc'],
        ['X6_SCALE_N259_N298_Pruefpaket.zip', '00d9eaf2d9644efde5ae2ee1eb92802abeca3315e6a4dc6577232f5d6eefe22a']
      ], dec28);
      await page.locator('#third').click();
      assert.match(await page.locator('#load').innerText(), /30.449,40/);
      await page.locator('#length').press('ArrowRight');
      assert.match(await page.locator('#deadline').innerText(), /5,5081/);
      checks.push((lang || 'en') + ' N259–N298 degree, deadline and downloads');
      await page.goto(scaleN258 + 'index.html');
      await checkStudy(scaleN258, [
        ['SHA256SUMS', 'a79d50428244c950e0e9005df1cafe3444678f33997b406c6ac7952adeaa3340'],
        ['X6_SCALE_N239_N258.pdf', 'caa8fdd1099affc8a586ff3f8a0741bef8907fb12f05b6139fdb76b0f7e292ae'],
        ['X6_SCALE_N239_N258_Pruefpaket.zip', 'aacfd9680abfdc8b26e55e83457167176c94d3004c4556a6f39f66eb03507089']
      ], dec28);
      await page.locator('button[data-d="5.48"]').click();
      assert.match(await page.locator('#state').innerText(), /0,997631/);
      await page.locator('#graph').selectOption('3');
      assert.match(await page.locator('#detail').innerText(), /1086/);
      checks.push((lang || 'en') + ' N239–N258 timing, depth and downloads');
      await page.goto(scaleN238 + 'index.html');
      await checkStudy(scaleN238, [
        ['SHA256SUMS', '2a54d4b4baf2d913b183da42006d64336b36bfe33e724aa63d7fd2915e15e8d2'],
        ['X6_SCALE_N229_N238.pdf', '33d169eb31955a718938d560e47a2172642795e6da1b9ef6562c1ede7d28e461'],
        ['X6_SCALE_N229_N238_Pruefpaket.zip', '57df3117ad0d7329c1b1982e049b248c79f299bafbeac31075ab9512c302ba10']
      ], dec28);
      await page.locator('#level').selectOption('2');
      await page.locator('#late').click();
      assert.match(await page.locator('#state').innerText(), /0,000/);
      await page.locator('#reset').click();
      assert.match(await page.locator('#state').innerText(), /1,338/);
      checks.push((lang || 'en') + ' N229–N238 pairing, components and downloads');
      await page.goto(scaleN228 + 'index.html');
      await checkStudy(scaleN228, [
        ['SHA256SUMS', '07e9005902bfbaa00e99f4d98f1bc964903bca79628ceb4560b82a1e97cb416b'],
        ['X6_SCALE_N219_N228.pdf', 'f66b562fdfe05f39fbc5ad93feeac0912261d702398547ae293ac77ed90117b0'],
        ['X6_SCALE_N219_N228_Pruefpaket.zip', '7ffbc3df1917ee218008ae83ea11c25b179d3c43355c60dfb8897c7d2aaba202']
      ], dec28);
      await page.locator('#level').selectOption('2');
      await page.locator('#late').click();
      assert.match(await page.locator('#state').innerText(), /166,874/);
      await page.locator('#reset').click();
      assert.match(await page.locator('#state').innerText(), /131,874/);
      checks.push((lang || 'en') + ' N219–N228 copy counts, action and downloads');
      await page.goto(scaleN218 + 'index.html');
      await checkStudy(scaleN218, [
        ['SHA256SUMS', 'fff3a12110954275ff6033d5a3daac6356f999f43b48215cf2c4043108359844'],
        ['X6_SCALE_N209_N218.pdf', '85108741b8a79eaab25a76c94c0b89edb89146aa4d4c09b8acaeabd43c217269'],
        ['X6_SCALE_N209_N218_Pruefpaket.zip', '45769163b56de4a1e085e5ad1e403f05e30fbbaac1c753de22be0c9ddffcfadd']
      ], dec28);
      await page.locator('#level').selectOption('2');
      await page.locator('#late').click();
      assert.match(await page.locator('#state').innerText(), /3,643/);
      await page.locator('#reset').click();
      assert.match(await page.locator('#state').innerText(), /68,206/);
      checks.push((lang || 'en') + ' N209–N218 direct support, late witness and downloads');
      await page.goto(scaleN208 + 'index.html');
      await checkStudy(scaleN208, [
        ['SHA256SUMS', '7d0c5e200f1c88e54fb45e0cc7dd3c69936294465b1f8ce490285fec3e8a7ff4'],
        ['X6_SCALE_N199_N208.pdf', 'f40ba9fbd3862d9a537c9831d15690e01c518af521bed070dcb2086ee4cd160a'],
        ['X6_SCALE_N199_N208_Pruefpaket.zip', '504e23aec5f42be04e6af3cfef6da2cd46521bcd0430be2f68cd6e15018582aa']
      ], dec28);
      await page.locator('#groups').selectOption('2');
      await page.locator('#half').click();
      assert.match(await page.locator('#state').innerText(), /464,826/);
      await page.locator('#reset').click();
      assert.match(await page.locator('#state').innerText(), /0,000/);
      checks.push((lang || 'en') + ' N199–N208 incomplete pairs, residual and downloads');
      await page.goto(scaleN198 + 'index.html');
      await checkStudy(scaleN198, [
        ['SHA256SUMS', 'a8f6447a604d14d2639a27f7de3c1a4a3023b49814d6c96d0194e1b882e95ee8'],
        ['X6_SCALE_N189_N198.pdf', '4bb8e42db4e938b908007b400eb3c7cdbbfe9fbe6b88337df099ac91f3c7ad60'],
        ['X6_SCALE_N189_N198_Pruefpaket.zip', 'e3e07ccc44a80aad44e36c15a932ee15cfc20d94bc5a5ae87a39fed481329706']
      ], dec28);
      assert.match(await page.locator('#state').innerText(), /Sechs Uhren frei/);
      await page.locator('#shift').press('ArrowRight');
      assert.match(await page.locator('#res').innerText(), /0,757/);
      await page.locator('#stage').selectOption({index:1});
      assert.equal(await page.locator('#shift').isDisabled(), true);
      await page.locator('#reset').click();
      assert.match(await page.locator('#res').innerText(), /E = 0,000/);
      checks.push((lang || 'en') + ' N189–N198 six clocks, time shift and downloads');
      await page.goto(scaleN188 + 'index.html');
      await checkStudy(scaleN188, [
        ['SHA256SUMS', '66e5deba56cc57a9fba8a84408acee22c8c3ec812703f025e5a009d256575be2'],
        ['X6_SCALE_N179_N188.pdf', '589425a42f95a7717a02c3e97dfd2f32c2b133ee49779df3256c4a29718d32ef'],
        ['X6_SCALE_N179_N188_Pruefpaket.zip', '881131c96d13454c9843ff74fc60b2f34835f06045edd45eba18d8b6d685463a']
      ], dec28);
      assert.match(await page.locator('#state').innerText(), /Minimum/);
      await page.locator('#stage').selectOption({index:3});
      assert.match(await page.locator('#state').innerText(), /Maximum/);
      assert.match(await page.locator('#energy').innerText(), /152,908/);
      await page.locator('#pulse').press('Home');
      assert.match(await page.locator('#energy').innerText(), /3[.]792,611/);
      checks.push((lang || 'en') + ' N179–N188 balance, reader and downloads');
      await page.goto(scaleN178 + 'index.html');
      await checkStudy(scaleN178, [
        ['SHA256SUMS', '570ca1561e8781766bd77d853df5ba2ad3fc3aa53d7727ac41aa3f51607b4a4f'],
        ['X6_SCALE_N169_N178.pdf', 'b61859d795deca42d629f88b6d1c594c3e969a75aba5732d74838077042e4494'],
        ['X6_SCALE_N169_N178_Pruefpaket.zip', 'ca2b0fa89521f5fded061a7c1952aa5fbe1e0fef139d5106fa2b2b541bf9b211']
      ], dec28);
      assert.match(await page.locator('#root').innerText(), /0,048558/);
      await page.locator('#a').selectOption('5');
      await page.locator('#b').selectOption('5');
      assert.match(await page.locator('#root').innerText(), /Kein zulässiges/);
      await page.locator('#variant').selectOption('III');
      assert.match(await page.locator('#count').innerText(), /56 von 153/);
      await page.locator('#k').press('End');
      assert.match(await page.locator('#count').innerText(), /1 von 1 zulässig/);
      checks.push((lang || 'en') + ' N169–N178 clocks, subsets and downloads');
      await page.goto(scaleN168 + 'index.html');
      await checkStudy(scaleN168, [
        ['SHA256SUMS', 'f146b87502ad2df334d1775fda7afd32b05c800cd429d66f8d101c1dd9eb45a9'],
        ['X6_SCALE_N159_N168.pdf', '918a6302d900a4f5a5980f197bc26db860b6a01a7dd3a008f3b54718c4807d6c'],
        ['X6_SCALE_N159_N168_Pruefpaket.zip', '0ba7c68009a0aa091ea86fc1f0ed2f947e4eb8f7cfd159636269cf33f1f406cf']
      ], dec28);
      await page.locator('#factor').press('End');
      assert.match(await page.locator('#ratio').innerText(), /2160 \/ 3 \/ 2400$/);
      await page.locator('#factor').press('Home');
      assert.match(await page.locator('#ratio').innerText(), /2160 \/ 3 \/ 160$/);
      checks.push((lang || 'en') + ' N159–N168 growth ratios and downloads');
      await page.goto(scaleN158 + 'index.html');
      await checkStudy(scaleN158, [
        ['SHA256SUMS', '3fab54b5ebdda4682416a6ed2f161e1ff5f2af598a4fd52fa61c018fc2487361'],
        ['X6_SCALE_N149_N158.pdf', '3a8b075a942cbde02ea12a0ac728c3ab758b12a79a875bb3ee44832a90db7a8f'],
        ['X6_SCALE_N149_N158_Pruefpaket.zip', '6d2644122f6846469d989669d016813738ce879edaddd1832a01a49eeb7c8b8c']
      ], today);
      assert.deepEqual(await page.locator('output').allInnerTexts(), ['0', '−8', '−4']);
      await page.selectOption('#modus', 'fix');
      assert.deepEqual(await page.locator('output').allInnerTexts(), ['0', '0', '0']);
      const responseView = page.viewportSize();
      await page.setViewportSize({width:320,height:680});
      assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
      await page.setViewportSize(responseView);
      checks.push((lang || 'en') + ' N149–N158 boundary response and downloads');
      await page.goto(scaleN148 + 'index.html');
      await checkStudy(scaleN148, [
        ['SHA256SUMS', 'eda202194e0725247b8afc6b6dc300f9f5c466644bfb8ad970560ae4cfb49010'],
        ['X6_SCALE_N139_N148.pdf', 'afd3deffe82048d239e968998acf3c91b0fdf04be4622df11b76742d5dcb61cf'],
        ['X6_SCALE_N139_N148_Pruefpaket.zip', '23b559235a02aca00ce262f4b533596d27a54fee24130a1e315a963300b3d808']
      ], today);
      assert.equal(await page.locator('#signature').innerText(), '2 / 0');
      await page.selectOption('#rang','15');
      assert.equal(await page.locator('#signature').innerText(), '0 / 4');
      const orderView = page.viewportSize();
      await page.setViewportSize({width:320,height:680});
      assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
      await page.setViewportSize(orderView);
      checks.push((lang || 'en') + ' N139–N148 mixed response and downloads');
      await page.goto(note148 + 'index.html');
      for (const [q, r, marks] of [['256','1','12'], ['128','0','2'], ['128','1','4'], ['256','0','6']]) {
        await page.selectOption('#q', q);
        await page.selectOption('#r', r);
        assert.equal(await page.locator('#anzahl').innerText(), marks);
        assert.equal(await page.locator('#weg').innerText(), '0,000000');
      }
      await page.locator('#zeit').press('Home');
      assert.equal(await page.locator('#anzahl').innerText(), '0');
      await page.setViewportSize({width:320,height:680});
      assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
      await page.setViewportSize(orderView);
      checks.push((lang || 'en') + ' N148 addendum, four counter histories');
      await page.goto(scaleN138 + 'index.html');
      await checkStudy(scaleN138, [
        ['SHA256SUMS', '1b8b8af9a6b554afd782d934d4c9828221f4e93f2bd35bb0156dcc141a5229f4'],
        ['X6_SCALE_N129_N138.pdf', 'b8bf96272df3580bb802cb7ee88a2b2dbc4109ee273aa6f00d8602cdf557cfa1'],
        ['X6_SCALE_N129_N138_Pruefpaket.zip', 'f0148d7c7a4feaa300934b24319cd342a3dfa516a7a90b20925037d43bce91e4']
      ], today);
      assert.match(await page.locator('#wert').innerText(), /Stopp bei 10 · A/);
      await page.selectOption('#puls','2');
      assert.match(await page.locator('#wert').innerText(), /Alle acht/);
      await page.selectOption('#puls','5');
      assert.match(await page.locator('#wert').innerText(), /Stopp bei 9 · B/);
      assert.equal(await page.locator('#werte tr').count(),8);
      const energyViewport = page.viewportSize();
      await page.setViewportSize({width:320,height:680});
      assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
      await page.setViewportSize(energyViewport);
      checks.push((lang || 'en') + ' N129–N138 local energy, stop and downloads');
      await page.goto(scaleN128 + 'index.html');
      await checkStudy(scaleN128, [
        ['SHA256SUMS', 'b2d1213381a118e18b06bcee54332bd2ae271973a14670c7325836af26302849'],
        ['X6_SCALE_N119_N128.pdf', '6cd64842db8219d027c8fa4be4c74a3ff54f6cb5d77d2dbc144e6d84667a3474'],
        ['X6_SCALE_N119_N128_Pruefpaket.zip', 'f92e2f4c89e7732c5d060da44c288a52b642c8b56066eb94a581703ca6309cc6']
      ], today);
      await page.locator('#k').press('Home');
      assert.match(await page.locator('#wert').innerText(), /Beide Kanäle bleiben beschränkt/);
      await page.locator('#k').press('End');
      assert.match(await page.locator('#wert').innerText(), /instabil/);
      const regulationViewport = page.viewportSize();
      await page.setViewportSize({width: 320, height: 680});
      assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
      await page.setViewportSize(regulationViewport);
      checks.push((lang || 'en') + ' N119–N128 feedback, response bound and downloads');
      await page.goto(scaleN118 + 'index.html');
      await checkStudy(scaleN118, [
        ['SHA256SUMS', '3b27d6e7143e33bc9b67a42271032a4fbdcce8e17961a41c390d23e5ba27203b'],
        ['X6_SCALE_N109_N118.pdf', '27a3dc4ab214c12ba1929f833982e9f1d427360938c002c8357307b9bf35c21d'],
        ['X6_SCALE_N109_N118_Pruefpaket.zip', '3bd7edf277185ecc68cfe9bf3e0e8688f7e6bc9e7e002300574c1721ae32bedd']
      ], today);
      await page.locator('#ende').press('Home');
      assert.ok((await page.locator('#wert').innerText()).endsWith('293403/1024'));
      await page.locator('#ende').press('End');
      assert.ok((await page.locator('#wert').innerText()).endsWith('= 0'));
      const loadViewport = page.viewportSize();
      for (const width of [320, 360, 768, 1280]) {
        await page.setViewportSize({width, height: 820});
        assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
      }
      await page.setViewportSize(loadViewport);
      checks.push((lang || 'en') + ' N109–N118 boundary loads, responsive study and downloads');
      await page.goto(scaleN108 + 'index.html');
      await checkStudy(scaleN108, [
        ['SHA256SUMS', 'bc38a92f5a48c32df4c30bda1cc69ef019683d247bb30d5c717a851d97fe48b5'],
        ['X6_SCALE_N99_N108.pdf', '89fa821b8cd3e77c4ead005acae93cbe276a7a4dffe0f6f2591fd92581c151ee'],
        ['X6_SCALE_N99_N108_Pruefpaket.zip', '9600e756f0d2b39a9d7e6f55285608f5370d7ad7a833a33458562b090b4d9658']
      ], today);
      await page.locator('#breite').press('End');
      assert.ok((await page.locator('#wert').innerText()).endsWith('ΔD = 0'));
      await page.locator('#breite').press('Home');
      assert.match(await page.locator('#wert').innerText(), /e-/);
      const originalSize = page.viewportSize();
      for (const width of [360, 768, 1280]) {
        await page.setViewportSize({width, height: 900});
        assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
      }
      await page.setViewportSize(originalSize);
      checks.push((lang || 'en') + ' N99–N108 diamond counts, responsive study and downloads');
      await page.goto(scaleN98 + 'index.html');
      await checkStudy(scaleN98, [
        ['SHA256SUMS', '54a9231d25f6ff1aea129bed15bbacc0f32f7677c671bbb1f82da5ccce635ed4'],
        ['X6_SCALE_N89_N98.pdf', '882396490fe299ec46a0633cc1b495148e9bcbd3ff1d52b5eb5416ba2e357ca5'],
        ['X6_SCALE_N89_N98_Pruefpaket.zip', '709187557803170f01bb7a66439723ebf42df727bb96ca6f84b6d398560269a1']
      ], today);
      await page.locator('#takt').press('End');
      assert.ok((await page.locator('#wert').innerText()).endsWith('3/5'));
      await page.locator('#takt').press('Home');
      assert.ok((await page.locator('#wert').innerText()).endsWith('Frequenz 3'));
      checks.push((lang || 'en') + ' N89–N98 pulse ratios and downloads');
      await page.goto(scaleN88 + 'index.html');
      await checkStudy(scaleN88, [
        ['SHA256SUMS', '956dc854c01364b8a107ad15a88bef7d9a3cf10f548874c6229c46e72c851838'],
        ['X6_SCALE_N80_N88.pdf', 'b7565eba0b34a011f0cedd01a4e679195722f097610507b4abbf52459ce81516'],
        ['X6_SCALE_N80_N88_Pruefpaket.zip', 'b2df14a91918464e28ab1ffd78c4ae261565a20454ea7a033e2816dbf312d103']
      ], today);
      await page.locator('#p').press('End');
      assert.ok((await page.locator('#wert').innerText()).endsWith('0,00226343'));
      await page.locator('#p').press('Home');
      assert.ok((await page.locator('#wert').innerText()).endsWith('0,00000000'));
      checks.push((lang || 'en') + ' N80–N88 mean shift and downloads');
      await page.goto(scaleN79 + 'index.html');
      await checkStudy(scaleN79, [
        ['SHA256SUMS', '1eecca7ead337364f829e67be030d3aa7cf9ad450c0d12034c08416fcf792447'],
        ['X6_SCALE_N73_N79.pdf', '486024177003f4fb0084cf399ff097fa3518d9c4f4d382b2920ac08726be2b91'],
        ['X6_SCALE_N73_N79_Pruefpaket.zip', '30c365c79cf9618a1edfa4634e3db15927114ba8d57b183b91ec49c960d2be03']
      ], today);
      await page.locator('#lambda').press('End');
      assert.match(await page.locator('#result').innerText(), /2,6585/);
      await page.locator('#lambda').press('Home');
      assert.match(await page.locator('#result').innerText(), /2,4000/);
      checks.push((lang || 'en') + ' N73–N79 distance ratios and downloads');
      await page.goto(scaleN72 + 'index.html');
      await checkStudy(scaleN72, [
        ['SHA256SUMS', '304567aa28bbcd08286e0ddcbbccebe073fce09982344b5981dadc34bce7745a'],
        ['X6_SCALE_N66_N72.pdf', 'd4f674030b28dd525e4556df3d597360a26ee26f189cacc710aebfc5e41fc8c3'],
        ['X6_SCALE_N66_N72_Pruefpaket.zip', '1634540d1b2f65e46442c7e40f4a857174963ba66170803d44d4d622dfc5ba79']
      ], today);
      await page.locator('#second').click();
      assert.match(await page.locator('#result').innerText(), /\+2w/);
      await page.locator('#first').click();
      assert.match(await page.locator('#result').innerText(), /−18w/);
      checks.push((lang || 'en') + ' N66–N72 probe and downloads');
      await page.goto(scaleN65 + 'index.html');
      await checkStudy(scaleN65, [
        ['SHA256SUMS', '4390e8a50ab71dde852a2dac6ca4f7e37b67f200e988cddc33356cdde272c0eb'],
        ['X6_SCALE_N61_N65.pdf', 'afc44b37d1d0e1e5b4f7deb69bed083e44e67b58545b5b2601ccd5a6fac4c30b'],
        ['X6_SCALE_N61_N65_Pruefpaket.zip', 'a33427988f71fed1c4495b9eef03e134bc76746745457c28ca0c44127ddf9bd7']
      ], today);
      assert.equal(await page.locator('[data-key]').count(), 64);
      await page.locator('[data-key="1,2"]').click();
      assert.match(await page.locator('#wege').innerText(), /2, 2, 1, 2, 1, 0/);
      checks.push((lang || 'en') + ' N61–N65 starts and downloads');
      await page.goto(scaleN60 + 'index.html');
      await checkStudy(scaleN60, [
        ['SHA256SUMS', '7b4f7b6ff293d99fc7e536fea7f42fe86bf3d3de8daa0a0f7a44ed84a7d3f2c7'],
        ['X6_SCALE_N56_N60.pdf', '3567c9b034cc1a21c29137cff778df243202f09ab10af7dc2fccadd3e5c3f624'],
        ['X6_SCALE_N56_N60_Pruefpaket.zip', '5456fff3b29b6b33ed06ec814d5260a6b7f7cfe4ba32309e98a67aec47fc64c8']
      ], release);
      assert.match(await page.locator('#ausgabe').innerText(), /81 Stränge.*0,0014217/);
      await page.locator('#muster').selectOption('B');
      await page.locator('#klasse').selectOption('9');
      assert.match(await page.locator('#ausgabe').innerText(), /45 Stränge.*0,0010781/);
      checks.push((lang || 'en') + ' N56–N60 collective test and downloads');
      await page.goto(scaleN55 + 'index.html');
      await checkStudy(scaleN55, [
        ['SHA256SUMS', 'eb0d1c405abadddcbad808f1d0734a013ff8d01296e60083333e9fe5fda11053'],
        ['X6_SCALE_N51_N55.pdf', 'c2c036e5f508ca01c2a3b114655b0e4b393aaefce6b524c5f76caedb73626f8b'],
        ['X6_SCALE_N51_N55_Pruefpaket.zip', '379e3698ff90b2cedb05a9d5785ebb9ae5abedc38291aec1e109492025f72f0b']
      ], release);
      assert.match(await page.locator('#ausgabe').innerText(), /5,96508/);
      await page.locator('#zweig').selectOption('1');
      assert.match(await page.locator('#ausgabe').innerText(), /414,79021/);
      checks.push((lang || 'en') + ' N51–N55 clock branches and downloads');
      await page.goto(scaleN50 + 'index.html');
      await checkStudy(scaleN50, [
        ['SHA256SUMS', '213c6fc8e584882d2cb219b0c7b953faed5170ac49a590b5dc2c0fd10f9afa53'],
        ['X6_SCALE_N46_N50.pdf', '17f7cecea097142491f465fd1691a6c3297e1d99403d9d39b2f73d8b0ecf4e33'],
        ['X6_SCALE_N46_N50_Pruefpaket.zip', '0de5be433ba7b8b3e87394f8eed91e08b17d0a0d883b0624a62a3347559cd03a']
      ], release);
      assert.equal(await page.locator('#probe tbody tr').count(), 9);
      assert.match(await page.locator('#ausgabe').innerText(), /2 von 84/);
      await page.locator('#klasse').selectOption({label:'9'});
      assert.match(await page.locator('#ausgabe').innerText(), /0 von 84/);
      checks.push((lang || 'en') + ' N46–N50 geometry probe and downloads');
      await page.goto(scaleN45 + 'index.html');
      await checkStudy(scaleN45, [
        ['SHA256SUMS', '17533676a330c3a53e58eeab42343dd074770dacafbd8c02d18624f19e26bdb7'],
        ['X6_SCALE_N41_N45.pdf', 'fe6388144c3b7759515b9a0e0f1f4468a70c8648a106f0309c865cfa43c105fe'],
        ['X6_SCALE_N41_N45_Pruefpaket.zip', '468c11c291afa7214e488339f09c5e7c5dbaaaa1b6592190453190c320f2d2a2']
      ], release);
      assert.match(await page.locator('#result').innerText(), /Original 2 von 128/);
      await page.locator('#clock').selectOption({index:3});
      await page.locator('#eps').selectOption({value:'6'});
      assert.match(await page.locator('#result').innerText(), /Original 8 von 128.*Zusatz 128 von 128/);
      checks.push((lang || 'en') + ' N41–N45 chain comparison and downloads');
      await page.goto(scaleN40 + 'index.html');
      await checkStudy(scaleN40, [
        ['SHA256SUMS', '1273dbde433c7cd535ca7c7d1f080838a350fe3077c5b0ec1e7520ea61208842'],
        ['X6_SCALE_N36_N40.pdf', 'ed561dddeeec1176ea31fe9d9f5989006e9d88d92c3cf80c4b43a443b4d557e3'],
        ['X6_SCALE_N36_N40_Pruefpaket.zip', 'b0d1b36a75dd70d097aa0ba16992ce9de04aed6f35f78c5798ec81181ae3650f']
      ], release);
      assert.equal(await page.locator('#antwort').innerText(), 'Minus 2 · Plus 2');
      await page.locator('#clock').selectOption({value:'3'});
      await page.locator('#eps').selectOption({value:'6'});
      assert.equal(await page.locator('#antwort').innerText(), 'Minus 8 · Plus 8');
      checks.push((lang || 'en') + ' N36–N40 clock perturbations and downloads');
      await page.goto(scaleN35 + 'index.html');
      await checkStudy(scaleN35, [
        ['SHA256SUMS', '5726a7f5784a0ef578e311298ab9557106de1e2950a8e877121430b2860fc419'],
        ['X6_SCALE_N31_N35.pdf', '371321d3948623667a23fd6f31f71ef0092e9a73ac79c0a4849d6251cf55fef5'],
        ['X6_SCALE_N31_N35_Pruefpaket.zip', 'da61f7871570ae6908759d7fdc0ca25e729fad6f00b6692401acfa0415da5fe6']
      ], release);
      assert.equal(await page.locator('#wert2').innerText(), '15,63 %');
      await page.locator('#quelle').fill('75');
      assert.equal(await page.locator('#wert').innerText(), '75,00 %');
      assert.equal(await page.locator('#wert2').innerText(), '84,38 %');
      checks.push((lang || 'en') + ' N31–N35 source probabilities and downloads');
      await page.goto(scaleN30 + 'index.html');
      await checkStudy(scaleN30, [
        ['SHA256SUMS', 'a47acd81d90c7de29aa837676df5b8bcbe7b226505dad7d3eccc96ad83f80939'],
        ['X6_SCALE_N25_N30.pdf', 'd571c141db1e342eb537cc33d8f15e2d5acad903470a7eb6a9c306bcdfca11cc'],
        ['X6_SCALE_N25_N30_Pruefpaket.zip', '5f5cffc3ccf5ab4a9a6db76f9a2986e028f4e66d1935924d070c556eaeed10cd']
      ], release);
      await page.locator('#masse').selectOption('0');
      assert.match(await page.locator('#wert').innerText(), /1,000000/);
      await page.locator('#masse').selectOption('1');
      assert.match(await page.locator('#wert').innerText(), /0,942809/);
      checks.push((lang || 'en') + ' N25–N30 clocks and downloads');
      await page.goto(base + lang);
      await topStudy.locator('a').first().click();
      await checkStudy(scaleN24, [
        ['SHA256SUMS', '344fcebfa6c048c94a4a5f5737ddaf0e9a8af27b4bb21d38522e03c9a526f793'],
        ['X6_SCALE_N19_N24.pdf', '3553aebeb7aef335636b9c769f08bc48cb871b8acdb076a7304a5f90968d5387'],
        ['X6_SCALE_N19_N24_Pruefpaket.zip', '6028229bbdc413d94ab179b1892ce5cc404321071c9bdda98a55bb23cc856289']
      ], latest);
      assert.ok(await page.locator('#rechner').isVisible());
      await page.locator('#zeit').selectOption('3');
      const cubic = page.locator('#werte .row').nth(2);
      assert.match(await cubic.innerText(), /Weg 32\/32/);
      await page.locator('#digits').selectOption('5');
      assert.match(await cubic.innerText(), /Weg 0\/32/);
      await page.locator('#zeit').selectOption('1');
      assert.match(await cubic.innerText(), /Weg 16\/32/);
      checks.push((lang || 'en') + ' N19–N24 precision, horizon and downloads');
      await page.goto(base + lang);
      await currentStudy.locator('a').first().click();
      await checkStudy(scaleN18, [
        ['SHA256SUMS', '9cc2564c3c7eabb380c9111c0b4eb76d64e0d968a7ca090d322cc22a4046094c'],
        ['X6_SCALE_N13_N18.pdf', '6d40c25eeedd73f37187148437aee869d122aab0be17c1523f60a8556a1e7afa'],
        ['X6_SCALE_N13_N18_Pruefpaket.zip', '309b971e6f22a696525149221483d6d783434c6a907a5e448e109fc3d0c6cbad']
      ], latest);
      assert.ok(await page.locator('#rechner').isVisible());
      await page.locator('#zeit').selectOption('1');
      const nearEstimate = await page.locator('#werte').innerText();
      await page.locator('#zeit').selectOption('4');
      const middleEstimate = await page.locator('#werte').innerText();
      assert.notEqual(middleEstimate, nearEstimate);
      await page.locator('#zeit').selectOption('8');
      const farEstimate = await page.locator('#werte').innerText();
      assert.notEqual(farEstimate, middleEstimate);
      assert.match(farEstimate, /80,94786/);
      checks.push((lang || 'en') + ' N13–N18 distance, acceleration and downloads');
      await page.goto(base + lang);
      await newest.locator('a').first().click();
      await checkStudy(scaleN12, [
        ['SHA256SUMS', 'eb362747d2446da4055d3d110f6c8383af02e42ae1e1b788b79206a5018676ea'],
        ['X6_SCALE_N7_N12.pdf', 'fc78dd3f0dbb2862e3f0335c0b5630bf448d7be3e424af0008f29f3459f50768'],
        ['X6_SCALE_N7_N12_Pruefpaket.zip', '9722a6fb22a1b2547a92041ff0ec8d6a7522358c38b9c20d6bce20048c6edb8e']
      ], latest);
      await page.locator('#profile').selectOption('C12');
      assert.match(await page.locator('#bars').innerText(), /Vakuum/);
      await page.locator('#profile').selectOption('C09');
      await page.locator('#step').press('End');
      assert.match(await page.locator('#bars').innerText(), /0,03904/);
      checks.push((lang || 'en') + ' N7–N12 sealed controls and downloads');
      await page.goto(base + lang);
      await firstStudy.locator('a').first().click();
      await checkStudy(scaleN, [
        ['SHA256SUMS', '29bf1dc2c64dc65ab3895355a56b40a7bd6b0a349638ef24b2db321a88121179'],
        ['X6_SCALE_N1_N6.pdf', '5891dd3f37cd30fcb06c55b87277776c7ec4e95e68470412d75f9fe72e0b73b3'],
        ['X6_SCALE_N1_N6_Pruefpaket.zip', 'efb05e46ed2701f5585c451a986b4d1c769a405b8d6db843773fc8673b94e889'],
        ['X6_SCALE_N5_N6_Pruefpaket.zip', '6fd0ec019045b9e2df69d09520f86bea17f6d61860dff9b463d9aac7483de1cd']
      ], latest);
      await page.locator('#step').press('Home');
      const firstRadius = await page.locator('#values').innerText();
      await page.locator('#step').press('End');
      assert.notEqual(await page.locator('#values').innerText(), firstRadius);
      checks.push((lang || 'en') + ' N1–N6 report, hashes and classical control');
      await page.goto(base + lang);
      for (const [index, card, heading, folder, view] of series) {
        await card.locator('a').first().click();
        const step = 40 - index;
        const file = 'X6_SCALE_I1_' + step;
        const manifest = fs.readFileSync(path.join(root, folder.slice(base.length), 'SHA256SUMS'));
        const digests = new Map(manifest.toString('utf8').trim().split(/\r?\n/).map(line => {
          const match = line.match(/^([\da-f]{64})\s+\*?(?:\.\/)?(.+)$/);
          assert.ok(match, line);
          return [match[2], match[1]];
        }));
        const downloads = ['.html', '.pdf', '_Pruefpaket.zip'].map(ext => {
          assert.ok(digests.has(file + ext), file + ext);
          return [file + ext, digests.get(file + ext)];
        });
        downloads.push(['SHA256SUMS', require('node:crypto').createHash('sha256').update(manifest).digest('hex')]);
        await checkStudy(folder, downloads, latest);
        await page.locator('a[href$="' + file + '.html#rechner"]').first().click();
        await page.waitForURL(view, {waitUntil: 'domcontentloaded'});
        const slider = page.locator('input#regler');
        const value = page.locator('output#wert');
        assert.ok(await slider.isVisible());
        await slider.press('Home');
        const initial = await value.innerText();
        await slider.press('End');
        assert.notEqual(await value.innerText(), initial, file);
        checks.push((lang || 'en') + ' I1.' + step + ' study, downloads and calculator endpoints');
        await page.goto(base + lang);
      }
      await i1Handover.locator('a').first().click();
      await checkStudy(handoverBase, [
        ['X6_SCALE_I1_23.html', '298bf6e9e4a129d356526d94e703a8af03556f271cc5dfc83fa11f692d1e7c09'],
        ['X6_SCALE_I1_23.pdf', '557bacee8c7595047f7d8bcb90c646a8aedb9d207e4f611fa36ca6999e93f88e'],
        ['X6_SCALE_I1_23_Pruefpaket.zip', '1a10ee2ffd98740c5952853c4bd73bad7fcef3cb0c08522a262100c5d43b639c'],
        ['pruefung/Lauf.txt', 'fb3a212e64a8c2cecf4a91f1a5feb0f2dc5243d862461fa56e254dbd3b57646b'],
      ], latest);
      await page.locator('a[href$="X6_SCALE_I1_23.html#rechner"]').first().click();
      await page.waitForURL(handoverView, {waitUntil: 'domcontentloaded'});
      await page.locator('#ausgleich').click();
      assert.equal(await page.locator('#j1').innerText(), '0');
      assert.equal(await page.locator('#j2').innerText(), '1');
      await page.locator('#reset').click();
      await page.locator('#alt').check();
      assert.equal(await page.locator('#j1').innerText(), '-1');
      assert.equal(await page.locator('#du').innerText(), '1,000000000000');
      await page.locator('#reset').click();
      checks.push((lang || 'en') + ' I1.23 study, four digests and interactive test');
      await page.goto(base + lang);
      await i1Carrier.locator('a').first().click();
      await checkStudy(carrierBase, [
        ['X6_SCALE_I1_22.html', '13d75f5b0f609c42557cb8fed1fee4e29d8cdea38d87a946b45f39476d34ddc5'],
        ['X6_SCALE_I1_22.pdf', '4f76bcb529ec46a766497adf5c9f5c9a5e01b74b2612416f35741253fc99d161'],
        ['X6_SCALE_I1_22_Pruefpaket.zip', '87a1907e52bcc24469e283811be46fc06d3722bf117159453a4e40a57c4b720a'],
        ['pruefung/Lauf.txt', '356bb42ecb90481a54721efb203c92b40b0732ac28ea66fe76f3563f8be02ab3'],
      ], latest);
      await page.locator('a[href$="X6_SCALE_I1_22.html#rechner"]').first().click();
      await page.waitForURL(carrierView, {waitUntil: 'domcontentloaded'});
      await page.locator('#mitte').click();
      assert.equal(await page.locator('#gemeldet').innerText(), 'Noch gekoppelt');
      await page.locator('#fertig').click();
      assert.equal(await page.locator('#summe').innerText(), '0,12500000');
      await page.locator('#dauer').fill('10');
      assert.equal(await page.locator('#j0').innerText(), '−0,00125000');
      await page.locator('#reset').click();
      assert.equal(await page.locator('#j0').innerText(), '0,00000000');
      checks.push((lang || 'en') + ' I1.22 study, four digests and interactive test');
      await page.goto(base + lang);
      await i1Relay3.locator('a').first().click();
      await checkStudy(relay3Base, [
        ['X6_SCALE_I1_21.html', '387c3c7ed4daef1b4658a52a0c687e992d915c9ebe25729934353cdd2ee13c14'],
        ['pruefung/Lauf.txt', 'd923ab97c3ad168f7697aec6a5012008fe3498ace749f3dfbfb98a20bc7e5d5d'],
        ['X6_SCALE_I1_21.pdf', 'a0ef0fb97f245b3e87d7fe3e5f2dfed300ec32f774cb1246884e2263503f2721'],
        ['X6_SCALE_I1_21_Pruefpaket.zip', 'b425300b1a64858d4dce62c742541019b29d004fc865d4861c2d505b0087c34e']
      ], dec24);
      assert.match(await page.locator('header').innerText(), /P3 HOLD/);
      const openRelay3 = page.locator('a[href$="X6_SCALE_I1_21.html#rechner"]').first();
      assert.equal(await openRelay3.evaluate(a => a.href), relay3View);
      await openRelay3.click();
      await page.waitForURL(relay3View, {waitUntil: 'domcontentloaded'});
      const calc21 = page.locator('#rechner');
      assert.ok(await calc21.isVisible());
      const size21 = page.viewportSize();
      if (lang) await page.setViewportSize({width:360, height:800});
      // Expected outputs from kanal.py, rounded as in ansicht.py.
      const check21 = async (branch, d, a, k, expected) => {
        const state = await calc21.evaluate(box => {
          const el = id => box.querySelector('#' + id);
          return {
            pressed: ['m', 'p'].map(id => el(id).getAttribute('aria-pressed')),
            sliders: ['d', 'a'].map(id => [el(id).value, el(id).getAttribute('aria-valuetext')]),
            levels: el('k').value,
            readings: ['D', 'a0', 'msg', 'J', 'guess', 'ref', 'diff', 'limit', 'pair', 'verdict'].map(id => el(id).textContent),
            fits: document.documentElement.scrollWidth <= innerWidth + 1 && box.scrollWidth <= box.clientWidth + 1
          };
        });
        assert.deepEqual(state.pressed, branch === 25 ? ['true', 'false'] : ['false', 'true']);
        assert.deepEqual(state.sliders, [[String(d), expected[0]], [String(a), expected[1] + ' mal zehn hoch minus neun']]);
        assert.equal(state.levels, String(k));
        assert.deepEqual(state.readings, expected);
        assert.ok(state.fits, 'I1.21 calculator overflow on N' + branch);
      };
      const start21 = () => check21(25, -10, -100, 524288, [
        '1941,0000', '−1,500', '0 von 0 … 524287', '0,3286550000000', '0,222362123889622',
        '0,222362123880371', '9,250577', '9,250579', '8,96', 'Garantie erfüllt'
      ]);
      await start21();
      await calc21.locator('#p').click();
      await check21(26, -10, -100, 524288, [
        '1941,0000', '−1,500', '0 von 0 … 524287', '0,3883940000000', '0,141039246359298',
        '0,141039246349559', '9,738019', '9,738038', '5,05', 'Garantie erfüllt'
      ]);
      await calc21.locator('#k').selectOption('262144');
      await check21(26, -10, -100, 262144, [
        '1941,0000', '−1,500', '0 von 0 … 262143', '0,3883940000000', '0,141039246369036',
        '0,141039246349559', '19,476037', '19,476075', '5,05', 'Keine Garantie für alle a'
      ]);
      await calc21.locator('#k').selectOption('510554');
      await check21(26, -10, -100, 510554, [
        '1941,0000', '−1,500', '0 von 0 … 510553', '0,3883940000000', '0,141039246359559',
        '0,141039246349559', '9,999973', '9,999993', '5,05', 'Garantie erfüllt'
      ]);
      await calc21.locator('#d').press('End');
      await calc21.locator('#a').press('End');
      await check21(26, 10, 100, 510554, [
        '1942,7500', '1,500', '510553 von 0 … 510553', '0,3995947000000', '0,125713082500575',
        '0,125713082510575', '−9,999992', '9,999993', '5,05', 'Garantie erfüllt'
      ]);
      await calc21.locator('#m').click();
      await check21(25, 10, 100, 510554, [
        '1942,7500', '1,500', '510553 von 0 … 510553', '0,3397141250000', '0,207225623687141',
        '0,207225623696640', '−9,499041', '9,499421', '8,96', 'Garantie erfüllt'
      ]);
      await calc21.locator('#k').selectOption('1');
      await check21(25, 10, 100, 1, [
        '1942,7500', '1,500', 'keine Angabe', '0,3397141250000', '0,207220773923196',
        '0,207225623696640', '−4849773,443894', '4849966,738488', '8,96', 'Keine Garantie für alle a'
      ]);
      await calc21.locator('#k').selectOption('0');
      await check21(25, 10, 100, 0, [
        '1942,7500', '1,500', 'a unverändert', '0,3397141250000', '0,207225623696640',
        '0,207225623696640', '0,000000', '0,000001', '8,96', 'Garantie erfüllt'
      ]);
      await calc21.locator('#p').click();
      await calc21.locator('#reset').click();
      await start21();
      await page.setViewportSize(size21);
      checks.push((lang || 'en') + ' I1.21 dust card, four digests, both branches, five message settings and reset');
      await page.goto(base + lang);
      await i1Sum3.locator('a').first().click();
      await checkStudy(sum3Base, [
        ['X6_SCALE_I1_20.html', 'f64695afd1bcd0ef72674b990c54b19427b52fa79d173eff9cf9b4fde9dfc11b'],
        ['X6_SCALE_I1_20.pdf', '1e51abc7f7197383729c6a2f00eaa89217b78c4a633755a7b7ed7c9853f00bad'],
        ['X6_SCALE_I1_20_Pruefpaket.zip', '327acc2ef5ffe6053e864775926d265b4aa7c3aed22a3f0dc297b7d1e2ea0fea'],
        ['pruefung/Lauf.txt', '48c58125637f0f2c27e2e543fb1e64a1db4874eb4ad437db222fa1dcbc2c8e57']
      ], dec24);
      assert.match(await page.locator('header').innerText(), /P3 HOLD/);
      assert.match(await page.locator('h1').innerText(), /Ausgangssumme bei Ereignis 3/);
      assert.ok(await page.locator('#hilfsuhren figure svg').isVisible());
      assert.equal(await page.locator('#ergebnis a[href$="#uhr"]').evaluate(a => a.href), clock3Base + 'index.html#uhr');
      const openSum3 = page.locator('#ergebnis a[href$="#rechner"]');
      assert.equal(await openSum3.evaluate(a => a.href), sum3View);
      await openSum3.click();
      await page.waitForURL(sum3View, {waitUntil: 'domcontentloaded'});
      const calc20 = page.locator('#rechner');
      assert.ok(await calc20.isVisible());
      const size20 = page.viewportSize();
      if (lang) await page.setViewportSize({width:360, height:800});
      const check20 = async (branch, d, a, expected) => {
        const state = await calc20.evaluate(box => {
          const el = id => box.querySelector('#' + id);
          return {
            pressed: ['m', 'p'].map(id => el(id).getAttribute('aria-pressed')),
            sliders: ['d', 'a'].map(id => [el(id).value, el(id).getAttribute('aria-valuetext')]),
            readings: ['pair', 'D', 'J', 'source', 'guess', 'full', 'bias', 'clock'].map(id => el(id).textContent),
            fits: document.documentElement.scrollWidth <= innerWidth + 1 && box.scrollWidth <= box.clientWidth + 1
          };
        });
        assert.deepEqual(state.pressed, branch === 25 ? ['true', 'false'] : ['false', 'true']);
        assert.deepEqual(state.sliders, [[String(d), expected[1]], [String(a), expected[3] + ' mal zehn hoch minus neun']]);
        assert.deepEqual(state.readings, expected);
        assert.ok(state.fits, 'I1.20 calculator overflow on N' + branch);
      };
      const start20 = () => check20(25, -100, -100, [
        '8,96', '1941,00000', '0,3286550000000', '−1,500', '0,222366973847', '0,222362123880', '−4,849967', '3,166665322319051'
      ]);
      await start20();
      await calc20.locator('#a').press('End');
      await check20(25, -100, 100, [
        '8,96', '1941,00000', '0,3286550000000', '1,500', '0,222366973847', '0,222371823814', '4,849967', '3,166665322323676'
      ]);
      await calc20.locator('#p').click();
      await check20(26, -100, 100, [
        '5,05', '1941,00000', '0,3883940000000', '1,500', '0,141044351876', '0,141049457402', '5,105526', '3,166665283546169'
      ]);
      await calc20.locator('#a').press('Home');
      await check20(26, -100, -100, [
        '5,05', '1941,00000', '0,3883940000000', '−1,500', '0,141044351876', '0,141039246349', '−5,105526', '3,166665283541300'
      ]);
      await calc20.locator('#d').press('End');
      await check20(26, 100, -100, [
        '5,05', '1942,75000', '0,3995947000000', '−1,500', '0,125707976975', '0,125702871439', '−5,105536', '3,166665276228350'
      ]);
      await calc20.locator('#m').click();
      await calc20.locator('#a').fill('0');
      await calc20.locator('#d').fill('0');
      await check20(25, 0, 0, [
        '8,96', '1941,87500', '0,3341845625000', '0,000', '0,214793847896', '0,214793847896', '0,000000', '3,166665318710217'
      ]);
      await calc20.locator('#p').click();
      await calc20.locator('#reset').click();
      await start20();
      await page.setViewportSize(size20);
      checks.push((lang || 'en') + ' I1.20 dust card, four digests, source reversal, both branches and reset');
      await page.goto(base + lang);
      await i1Clock3.locator('a').first().click();
      await checkStudy(clock3Base, [
        ['X6_SCALE_I1_19.html', '259948d8337c6a428a4c0fa601187263986864375ca772cdb1e7d5fe7b583835'],
        ['X6_SCALE_I1_19.pdf', '01417179081a18d110edd5cecdc3c919b4eee93c81b3d616499c61ff926121a3'],
        ['X6_SCALE_I1_19_Pruefpaket.zip', '6e91ccba6742590bb541a8a534a5a80795b8484d5638dc1be07404abfd662bbf']
      ], dec24);
      assert.match(await page.locator('h1').innerText(), /Uhr bei Ereignis 3/);
      assert.match(await page.locator('header').innerText(), /P3 HOLD/);
      assert.ok(await page.locator('#tausch figure svg').isVisible());
      await page.locator('#ergebnis a[href$="#s4"]').click();
      await page.waitForURL(clock3View + '#s4', {waitUntil: 'domcontentloaded'});
      const clockInput = page.locator('#s4 #din');
      assert.equal(await clockInput.inputValue(), '0');
      assert.equal(await page.locator('#tout').innerText(), '3,166665321985881');
      await clockInput.press('End');
      assert.equal(await page.locator('#dout').innerText(), '1942,750');
      assert.equal(await page.locator('#tout').innerText(), '3,166665315628052');
      await page.locator('#s4 #p').click();
      assert.equal(await page.locator('#p').getAttribute('aria-pressed'), 'true');
      assert.equal(await page.locator('#jout').innerText(), '0,39959470000');
      assert.equal(await page.locator('#tout').innerText(), '3,166665275891622');
      await page.goto(clock3Base + 'index.html');
      await page.locator('#ergebnis a[href$="#s5"]').click();
      await page.waitForURL(clock3View + '#s5', {waitUntil: 'domcontentloaded'});
      const swapInput = page.locator('#s5 #u');
      assert.equal(await page.locator('#gap').innerText(), 'Abstand grösser als 1,69200 · 10⁻¹¹');
      await swapInput.press('Home');
      assert.equal(await page.locator('#tp').innerText(), await page.locator('#tq').innerText());
      assert.match(await page.locator('#gap').innerText(), /exakt gleicher Uhr/);
      await page.locator('#s5 #narrow').click();
      await swapInput.press('End');
      assert.equal(await page.locator('#gap').innerText(), 'Abstand grösser als 1,69200 · 10⁻¹⁴');
      assert.equal(await page.locator('#tp').innerText(), '3,166665284279368387');
      assert.equal(await page.locator('#tq').innerText(), '3,166665284279385316');
      checks.push((lang || 'en') + ' I1.19 dust card, three download digests, clock branches and both swap families');
      await page.goto(base + lang);
      await integrationCard.locator('a').first().click();
      const checkKit = async (folder, files, count) => {
        await checkStudy(folder, files, dec23);
        const readSums = async name => {
          const response = await page.request.get(folder + name);
          assert.equal(response.status(), 200);
          return (await response.text()).trim().split(/\r?\n/);
        };
        const publicSums = await readSums('SHA256SUMS');
        const innerSums = await readSums('pruefung/SHA256SUMS');
        assert.equal(innerSums.length, count);
        for (const [name, digest] of files) {
          assert.ok(publicSums.includes(digest + '  ' + name), name);
          if (name.startsWith('pruefung/') && name !== 'pruefung/SHA256SUMS')
            assert.ok(innerSums.includes(digest + '  ' + name.slice('pruefung/'.length)), name);
        }
      };
      await checkKit(integrationBase, integrationFiles, 56);
      await page.locator('nav a[href$="#s10"]').click();
      await page.waitForURL(integrationBase + integrationFiles[0][0] + '#s10', {waitUntil: 'domcontentloaded'});
      assert.equal(page.url(), integrationBase + integrationFiles[0][0] + '#s10');
      assert.ok(await page.locator('#s10 #calc').isVisible());
      assert.equal(await page.locator('#resultPhase').innerText(), '4,4043 mrad');
      assert.equal(await page.locator('#resultP').innerText(), '0,7564 Prozentpunkte');
      await page.locator('#B').fill('50');
      assert.equal(await page.locator('#resultP').innerText(), '1,0088 Prozentpunkte');
      assert.match(await page.locator('#crit').innerText(), /überschritten/);
      await page.locator('#T').fill('2');
      assert.match(await page.locator('#motion').innerText(), /nicht ausgeschlossen/);
      await page.locator('#O').fill('9.6');
      assert.match(await page.locator('#width').innerText(), /^-/);
      await page.locator('#reset').click();
      assert.equal(await page.locator('#resultP').innerText(), '0,7564 Prozentpunkte');
      assert.match(await page.locator('#crit').innerText(), /eingehalten/);
      assert.match(await page.locator('#motion').innerText(), /Streng kleinere/);
      assert.equal(await page.locator('#width').innerText(), '0,1655 mm je Seite');
      checks.push('X6-QGC-04 M2 templates, motion bound, fibre phase, probability budget and offline kit');
      await page.goto(base + lang);
      await testCard.locator('a').first().click();
      await checkKit(testBase, testFiles, 50);
      await page.locator('nav a[href$="#s6"]').click();
      await page.waitForURL(testBase + testFiles[0][0] + '#s6', {waitUntil: 'domcontentloaded'});
      assert.equal(page.url(), testBase + testFiles[0][0] + '#s6');
      assert.equal(await page.locator('.live:visible').count(), 2);
      assert.equal(await page.locator('#gesamt').innerText(), '0,952 Pp.');
      await page.locator('#phase').fill('6');
      assert.match(await page.locator('#rest').innerText(), /^-/);
      assert.equal(await page.locator('#power').innerText(), '95,67 %');
      await page.locator('#t0').fill('0.05');
      assert.equal(await page.locator('#power').innerText(), '0,00 %');
      await page.locator('#reset').click();
      assert.equal(await page.locator('#power').innerText(), '95,67 %');
      assert.equal(await page.locator('#gesamt').innerText(), '0,952 Pp.');
      checks.push('X6-QGC-03 optical budget, test power, reset and offline kit');
      await page.goto(base + lang);
      await design.locator('a').first().click();
      await checkKit(designBase, designFiles, 49);
      await page.locator('nav a[href$="#weg"]').click();
      await page.waitForURL(designBase + designFiles[0][0] + '#weg', {waitUntil: 'domcontentloaded'});
      assert.equal(page.url(), designBase + designFiles[0][0] + '#weg');
      assert.equal(await page.locator('.live:visible').count(), 3);
      await page.locator('#ret').selectOption('.75');
      assert.deepEqual(await page.locator('#signals b').allTextContents(), ['0,854', '0,000', '0,146', '0,000']);
      await page.locator('#arms').selectOption('00');
      assert.match(await page.locator('#cond').innerText(), /nicht definiert/);
      await page.locator('#pol').fill('0');
      assert.match(await page.locator('#needed').innerText(), /unerreichbar/);
      assert.equal(await page.locator('#subtotal b').last().innerText(), '16');
      checks.push('X6-QGC-02 path test, transmission, open prices, 1:1 templates and reproduction kit');
      await page.goto(base + lang);
      await qgcCard.locator('a').first().click();
      await checkStudy(qgcBase, qgcFiles, dec23);
      const qgcSums = await page.request.get(qgcBase + 'SHA256SUMS');
      assert.equal(qgcSums.status(), 200);
      const qgcEntries = (await qgcSums.text()).split(/\r?\n/);
      for (const [name, digest] of qgcFiles.slice(0, 3)) assert.ok(qgcEntries.includes(digest + '  ' + name));
      assert.match(await page.locator('#mtp-p0').innerText(), /Hardware NOT_RUN · P3 HOLD/);
      await checkDownloads(qgcBase, mtp.slice(1));
      for (const [name, digest] of mtp.slice(0, 4)) assert.ok(qgcEntries.includes(digest + '  ' + name));
      const mtpSums = (await (await page.request.get(qgcBase + mtp[3][0])).text()).trim().split(/\r?\n/);
      assert.equal(mtpSums.length, 68);
      for (const [name, digest] of [mtp[0], mtp[1], mtp[4], mtp[5]])
        assert.ok(mtpSums.includes(digest + '  ' + name.slice('mtp-p0/'.length)));
      const plates = page.locator('#bildatlas figure a');
      assert.equal(await plates.count(), 7);
      const stems = await plates.evaluateAll(links => links.map(a => {
        const img = a.querySelector('img');
        return [a.href, img.src, img.alt.trim().length, a.closest('figure').querySelector('figcaption').innerText];
      }));
      for (const [i, [full, preview, alt, caption]] of stems.entries()) {
        assert.ok(full.startsWith(qgcBase + 'bilder/0' + (i + 1) + '_') && full.endsWith('.png'));
        assert.equal(preview, full.slice(0, -4) + '.webp');
        assert.ok(alt > 10 && caption.length > 20);
      }
      const atlasFiles = [[atlasPdf, '5ed9709ef7cd09bf68becacf5603516b342ef071af822c72a0a3b430b8645763']];
      const zipHash = 'f612e3b93c438cd0598483313518886e7d9af2b538854b86502d412a40e9b3df';
      // Pages reconstructs the ZIP. The repository checkout stores its three parts.
      if (process.env.X6_HUB_SITE_ROOT) {
        atlasFiles.push([atlasZip, zipHash]);
      } else {
        const hash = require('node:crypto').createHash('sha256');
        for (const suffix of ['.001', '.002', '.003']) {
          const part = await page.request.get(qgcBase + atlasZip + suffix);
          assert.equal(part.status(), 200);
          hash.update(await part.body());
        }
        assert.equal(hash.digest('hex'), zipHash);
      }
      await checkDownloads(qgcBase, atlasFiles);
      assert.ok(qgcEntries.includes(atlasFiles[0][1] + '  ' + atlasPdf));
      checks.push('X6-QGC-01 previews, seven plates, atlas PDF and offline archive verified');
      const savedViewport = page.viewportSize();
      if (lang) await page.setViewportSize({width:360, height:800});
      assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
      const mtpLink = page.locator('#mtp-p0 a[href$="#s5"]');
      assert.equal(await mtpLink.evaluate(a => a.href), qgcBase + mtp[0][0] + '#s5');
      const mtpView = await page.request.get(qgcBase + mtp[0][0]);
      assert.equal(mtpView.status(), 200);
      assert.equal(require('node:crypto').createHash('sha256').update(await mtpView.body()).digest('hex'), mtp[0][1]);
      await mtpLink.click();
      assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
      assert.equal(await page.locator('#degrees').innerText(), '90°');
      for (const [index, x] of [[2, '0,0000'], [3, '1,0000']]) {
        await page.locator('#model').selectOption({index});
        assert.deepEqual(await page.locator('.readouts b').allTextContents(), [x, '0,0000', '0,0000', '0,5000']);
      }
      await page.locator('#demo').click();
      assert.equal(await page.locator('#result p:last-child b').innerText(), '0,2000');
      await page.locator('#reset').click();
      assert.equal(await page.locator('#result p:last-child b').innerText(), '0,5000');
      checks.push('MTP-P0 report, calculator, 15 settings, plan and 68 file checksums');
      await page.goto(qgcBase + 'index.html');
      await page.locator('nav a[href="X6_QGC_Pruefung.html"]').click();
      assert.equal(page.url(), qgcBase + qgcFiles[0][0]);
      assert.equal(await page.locator('#angle').innerText(), '90°');
      assert.deepEqual(await page.locator('#t0 td:last-child').allTextContents(), ['−1,000', '1,000', '0,000']);
      await page.locator('button[data-p="180"]').click();
      assert.equal(await page.locator('#angle').innerText(), '180°');
      await page.locator('#pure').uncheck();
      assert.equal(await page.locator('#t0 td').first().innerText(), '0,500');
      assert.equal(await page.locator('#a').innerText(), '0,427141');
      assert.equal(await page.locator('#aconj').innerText(), '0,276763');
      assert.equal(await page.locator('#mj').innerText(), '7');
      await page.locator('#probe').selectOption('r');
      assert.equal(await page.locator('#a').innerText(), await page.locator('#aconj').innerText());
      await page.locator('#pair').selectOption('0,0');
      assert.equal(await page.locator('#mj').innerText(), '5');
      await page.locator('#herald').uncheck();
      assert.match(await page.locator('#needed').innerText(), /5 Kanäle, mit Zufallsregel 3/);
      await page.setViewportSize(savedViewport);
      await page.goto(base + lang);
      await i1GrowthDelta.locator('a').first().click();
      assert.equal(page.url(), growthDeltaBase + 'index.html');
      assert.equal(await page.locator('h1').innerText(), 'Wie erhält Ereignis 6 seine Rolle?');
      assert.ok(await page.locator('time[datetime="' + dec23 + '"]').count() > 0);
      assert.match(await page.locator('body').innerText(), /P3 HOLD/);
      const growthDeltaFiles = [
        ['X6_SCALE_I1_18.html', 'f1618fd425f2252da30974539a6c9555ae2f3c18d0fc63cffc5d04c96fd6320b'],
        ['X6_SCALE_I1_18.pdf', '679e5b54ea1ba5df5563048f87279f950fcbe6798011fca9f46faa09d47dffda'],
        ['X6_SCALE_I1_18_Pruefpaket.zip', '4c01f5436fb74f736b570531a549f4452768f3813eaefef059953ad4294b9dbe'],
        ['pruefung/Lauf.txt', '59f7ed863be719ec2d97a78d86457bfc6958c149b65c077f75814251a3cc04c9']
      ];
      await checkDownloads(growthDeltaBase, growthDeltaFiles);
      const sums18 = await page.locator('a[href="SHA256SUMS"]').first().evaluate(a => a.href);
      assert.equal(sums18, growthDeltaBase + 'SHA256SUMS');
      const list18 = await page.request.get(sums18);
      assert.equal(list18.status(), 200);
      const entries18 = (await list18.text()).split(/\r?\n/);
      for (const [name, digest] of growthDeltaFiles.slice(0, 3)) {
        assert.ok(entries18.includes(digest + '  ' + name), name);
      }
      await page.goto(base + lang);
      if (lang) await page.setViewportSize({width:360,height:800});
      await i1GrowthDelta.locator('a').last().click();
      assert.equal(page.url(), growthDeltaView);
      assert.equal(await page.locator('h1').innerText(), 'Wer erhält welches Gewicht?');
      assert.deepEqual(await page.locator('button[aria-pressed=true]').evaluateAll(els => els.map(el => el.id)),
                       ['modeL', 'plus', 'e6']);
      for (const summary of await page.locator('details summary').all()) await summary.click();
      assert.ok(await page.locator('#formula').isVisible());
      // For each switch setting, renaming the single role permutes the three weights.
      const l18 = [
        ['minus', '25', '0,009903835658', '0,071599416035', '0,031710166667', '0,061579666667', '−0,029869500000', '0,031826080'],
        ['plus',  '26', '0,034241014174', '0,031172384993', '0,051623166667', '0,021753666667', '0,029869500000', '0,026800871']
      ];
      const b18 = [
        ['minus', '25', '0,029836935530', '0,055261394430', '0,031674153557', '0,061651692886', '−0,029977539329', '0,004553080'],
        ['plus',  '26', '0,054262590988', '0,014687190125', '0,051659179776', '0,021681640447', '0,029977539329', '0,009597862']
      ];
      for (const [mode, cases] of [['L', l18], ['B', b18], ['U', l18]]) {
        await page.locator('#mode' + mode).click();
        for (const [sign, n, pair, one, directPair, directOne, r, gap] of cases) {
          await page.locator('#' + sign).click();
          assert.equal(await page.locator('#case').textContent(), mode + ' · N' + n);
          assert.equal(await page.locator('#branches tr.highlight td:last-child').textContent(), gap);
          assert.equal(await page.locator('#formula strong').textContent(), 'r = (j₂ − P₁₅)/2 = ' + r);
          for (const role of [4, 5, 6]) {
            await page.locator('#e' + role).click();
            assert.deepEqual(await page.locator('button[aria-pressed=true]').evaluateAll(els => els.map(el => el.id)),
                             ['mode' + mode, sign, 'e' + role]);
            const others = [4, 5, 6].filter(i => i !== role);
            assert.equal(await page.locator('#parents .pair').textContent(), others.join(' und '));
            assert.equal(await page.locator('#parents .single').textContent(), String(role));
            assert.deepEqual(await page.locator('.bar .one').allTextContents(), [String(role), String(role)]);
            const rows = await page.locator('#rows tr').evaluateAll(trs => trs.map(tr => [...tr.cells].map(c => c.textContent)));
            assert.deepEqual(rows.slice(0, 3), [4, 5, 6].map(i => i === role ?
              ['Gewicht ' + i + ' · E', one, directOne] : ['Gewicht ' + i + ' · P', pair, directPair]));
            assert.deepEqual(rows.slice(3).map(row => row[2]), ['0,125000000000', r, '3,166666666667']);
            assert.equal(await page.locator('#gap').textContent(), gap);
            assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth),
                      'I1.18 horizontal overflow with both sections open');
          }
        }
      }
      if (lang) await page.setViewportSize({width:1440,height:1040});
      checks.push((lang || 'en') + ' I1.18 study, four digests, six model points and all 18 role assignments');
      await page.goto(base + lang);
      assert.match(await i1Siblings.locator('#dust-i1-siblings-title').innerText(), /\bI1\.17\b/);
      await i1Siblings.locator('a').first().click();
      const siblingsFiles = [
        ['X6_SCALE_I1_17.html', '5717fa456016bfc143bfb69f1e703363b82bfd41da7015ac282767ef3da14471'],
        ['X6_SCALE_I1_17.pdf', 'b00b6f1efa9e3694f2e9c2fed44e16f7938f5b132f1c93193983871fd0de88ad'],
        ['X6_SCALE_I1_17_Pruefpaket.zip', '43d1a2bfd85ab1b80a910521b56654269ca55823d801808d7aa0f49da9355641'],
        ['pruefung/Lauf.txt', '4db2d1bb818720b0e0d24118b87ad77cd91d50a183820b4ac71c95d14a1bc249']
      ];
      await checkStudy(siblingsBase, siblingsFiles, dec23);
      assert.match(await page.locator('body').innerText(), /P3 HOLD/);
      await page.locator('#nachrechnen details summary').click();
      assert.deepEqual(await page.locator('#nachrechnen details .hash').allTextContents(),
                       siblingsFiles.slice(0, 3).map(([, digest]) => digest));
      await page.goto(base + lang);
      if (lang) await page.setViewportSize({width:360,height:800});
      await i1Siblings.locator('a').last().click();
      assert.equal(page.url(), siblingsView);
      const pair17 = async (choice, paired, single, share) => {
        assert.deepEqual(await page.locator('#p, #q').evaluateAll(els => els.map(el => el.getAttribute('aria-pressed'))),
                         choice === 'P' ? ['true','false'] : ['false','true']);
        assert.equal(await page.locator('#shared').textContent(), '0,099654413898');
        assert.deepEqual(await page.locator('#pair td.emph').allTextContents(), [paired,paired,single]);
        assert.equal(await page.locator('#legend span').last().textContent(), '6 · ' + share);
        assert.ok((await page.locator('#shift').textContent()).startsWith('Fall ' + choice));
      };
      await pair17('P', '0,034261357476', '0,031131698946', '31,239659 %');
      assert.deepEqual(await page.locator('#pair td:last-child').allTextContents(),
                       ['−0,000017738620','−0,000017738620','+0,000035477240']);
      await page.locator('#q').click();
      await pair17('Q', '0,034243618856', '0,031167176186', '31,275259 %');
      await page.locator('details summary').first().click();
      assert.equal(await page.locator('#ends tr').count(), 2);
      assert.equal(await page.locator('#common tr').count(), 6);
      await page.locator('#p').click();
      await pair17('P', '0,034261357476', '0,031131698946', '31,239659 %');
      await page.locator('details summary').last().click();
      const split17 = async (step, delta, paired, single, clock5, clock6) => {
        assert.equal(await page.locator('#slider').inputValue(), String(step));
        assert.equal(await page.locator('#delta').textContent(), delta);
        assert.equal(await page.locator('#sum6').textContent(), '0,099654406632');
        assert.equal(await page.locator('#mean').textContent(), '8,410109804752');
        assert.deepEqual(await page.locator('#weights td:first-of-type').allTextContents(), [paired,paired,single]);
        const clocks = await page.locator('#times td:last-child').allTextContents();
        assert.equal(clocks.length, 6);
        assert.deepEqual(clocks.slice(-2), [clock5,clock6]);
        if (!step) assert.deepEqual(clocks, Array(6).fill(clock5));
        assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth),
                  'I1.17 horizontal overflow with both sections open');
      };
      const default17 = () => split17(0, '0,000000000', '0,034334209136', '0,030985988359', '8,4101098048', '8,4101098048');
      await default17();
      await page.locator('#slider').press('ArrowRight');
      await split17(1, '+0,000000001', '0,034334210136', '0,030985986359', '8,4085808132', '8,4116387963');
      await page.locator('#left').click();
      await split17(-1250, '−0,000001250', '0,034332959136', '0,030988488359', '10,3213492054', '6,4988704041');
      await page.locator('#right').click();
      await split17(1250, '+0,000001250', '0,034335459136', '0,030983488359', '6,4988704041', '10,3213492054');
      await page.locator('#zero').click();
      await default17();
      if (lang) await page.setViewportSize({width:1440,height:1040});
      checks.push((lang || 'en') + ' I1.17 study, four digests, P/Q distribution, slider, six clocks and reset');
      await page.goto(base + lang);
      assert.match(await i1Reactions.locator('#dust-i1-reactions-title').innerText(), /^I1\.16\b/);
      await i1Reactions.locator('a').first().click();
      const reactionsFiles = [
        ['X6_SCALE_I1_16.html', 'b990830ca5c4f1364dde0f875bf795a2160a428bbc1c7c29bf85a67a03154db1'],
        ['X6_SCALE_I1_16.pdf', '90f83a14f92adc7af1c05995263eccb276ded91a010046e03dfced8740dbffc4'],
        ['X6_SCALE_I1_16_Pruefpaket.zip', 'eb7628dfb1f368bba45e2c06f6367aec7e42db597a5fd129da6395ac2c88bc51'],
        ['pruefung/Lauf.txt', '40016692e6db8e69e2a0363737af70e642524e0a051a93b332bbfc50f33b3e7f']
      ];
      await checkStudy(reactionsBase, reactionsFiles, dec23);
      assert.equal(await page.locator('#gegenprobe tbody tr').count(), 2);
      await page.locator('#nachrechnen details summary').click();
      assert.deepEqual(await page.locator('#nachrechnen details .hash').allTextContents(),
                       reactionsFiles.slice(0, 3).map(([, digest]) => digest));
      await page.goto(base + lang);
      if (lang) await page.setViewportSize({width:360,height:800});
      await i1Reactions.locator('a').last().click();
      assert.equal(page.url(), reactionsView);
      for (const id of ['a', 'b']) assert.equal(await page.locator('#' + id + ' option').count(), 10);
      await page.locator('details summary').click();
      assert.ok(await page.locator('#bounds').isVisible());
      const state16 = async (a, b, d6, d7) => {
        assert.deepEqual(await page.locator('#a, #b').evaluateAll(els => els.map(el => el.value)), [a, b]);
        const deltas = await page.locator('#rows tr td:last-child').allTextContents();
        assert.equal(deltas.length, 8);
        assert.deepEqual(deltas.slice(0, 2), [d6, d7]);
        if (a === b) assert.deepEqual(deltas, Array(8).fill('0'));
        assert.equal(await page.locator('#bounds .interval').count(), 8);
        assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth),
                  'I1.16 horizontal overflow with open bounds');
      };
      await state16('33', '13', '+4,61966 · 10⁻⁵', '+3,36464 · 10⁻³');
      assert.equal(await page.locator('#ga path').count(), 8);
      assert.equal(await page.locator('#gb path').count(), 7);
      assert.equal(await page.locator('#bounds .interval').first().textContent(),
                   '0,000046196601389948 < ΔA₆ < 0,000046196601389950');
      await page.locator('#remove11').click();
      await state16('33', '23', '+7,53634 · 10⁻⁵', '−2,85430 · 10⁻²');
      await page.locator('#balance').click();
      await state16('03', '12', '+4,61571 · 10⁻⁵', '−2,62074 · 10⁻²');
      await page.locator('#swap').click();
      await state16('12', '03', '−4,61571 · 10⁻⁵', '+2,62074 · 10⁻²');
      await page.locator('#a').selectOption('00');
      await page.locator('#b').selectOption('00');
      await state16('00', '00', '0', '0');
      await page.locator('#remove13').click();
      await state16('33', '13', '+4,61966 · 10⁻⁵', '+3,36464 · 10⁻³');
      if (lang) await page.setViewportSize({width:1440,height:1040});
      checks.push((lang || 'en') + ' I1.16 study, four digests, end connections, differences, bounds, swap and equal cases');
      await page.goto(base + lang);
      assert.match(await i1Autonomy.locator('#dust-i1-autonomy-title').innerText(), /^I1\.15\b/);
      await i1Autonomy.locator('a').first().click();
      const autonomyFiles = [
        ['X6_SCALE_I1_15.html', '4ccc365dec0c197bf26bd52ad17decfdf6039e112331304b4e5115b0da9440c0'],
        ['X6_SCALE_I1_15.pdf', '3143b3d253361709e7ffb53f7cf971054a621c1ac4678f085d6ace6345fecb9f'],
        ['X6_SCALE_I1_15_Pruefpaket.zip', '2199295cda870837194973d749dbc68da5dadc1c6ec5ec8407d8e96698edf6c3'],
        ['pruefung/Lauf.txt', '0ff27c63dcc04f8d335d4ee609ce17045cf30983286ddb7deb4442b016dce723']
      ];
      await checkStudy(autonomyBase, autonomyFiles, dec23);
      assert.equal(await page.locator('#gegenprobe tbody tr').count(), 2);
      await page.locator('#nachrechnen details summary').click();
      assert.deepEqual(await page.locator('#nachrechnen details .hash').allTextContents(),
                       autonomyFiles.slice(0, 3).map(([, digest]) => digest));
      await page.goto(base + lang);
      if (lang) await page.setViewportSize({width:360,height:800});
      await i1Autonomy.locator('a').last().click();
      assert.equal(page.url(), autonomyView);
      const inputs15 = () => page.locator('#form select').evaluateAll(els => els.map(el => el.value));
      const initial15 = ['L', '26', '1941', '0', '2049'];
      assert.deepEqual(await inputs15(), initial15);
      await page.locator('details summary').first().click();
      assert.ok(await page.locator('#rows').isVisible());
      // Six representative states from positiv.anzeige(). The offline test covers all 216.
      const state15 = async (n, x, y, z) => {
        assert.equal(await page.locator('#msg').textContent(), '');
        assert.ok(await page.locator('#werte').isVisible());
        assert.deepEqual(await page.locator('#x, #y').allTextContents(), [x,y]);
        const count = await page.locator('#rows tr').count();
        assert.ok(count > 1 && count <= 28);
        assert.equal(await page.locator('#status').textContent(),
                     'N' + n + ' · ' + (n - 5) + ' lineare Gleichungen · ' + (count - 1) + ' Korrekturen · Z = ' + z);
        assert.equal(await page.locator('#rows tr:first-child td:nth-child(2)').textContent(), '0,000000');
        assert.equal(await page.locator('#rows tr:last-child td:last-child').textContent(), '0,000000');
        assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth),
                  'I1.15 horizontal overflow with open iteration table');
      };
      const default15 = () => state15(26, '0,04095346750856195685', '0,00653591080210560328', '−2,898560607704');
      await default15();
      await page.locator('#flip').click();
      await state15(25, '0,04893073269770633448', '0,00667096890645430592', '−2,817582834269');
      await page.locator('#mode').selectOption('B');
      await page.locator('#d').selectOption('2050');
      await page.locator('#a').selectOption('-0.0000000015');
      await page.locator('#W').selectOption('2048.99');
      await state15(25, '0,06301956609186852033', '0,00703146934302033875', '−2,915970450571');
      await page.locator('#n').selectOption('26');
      await state15(26, '0,05493762091661612002', '0,00689463908165000775', '−2,998023939475');
      await page.locator('#mode').selectOption('U');
      assert.equal(await page.locator('#d').inputValue(), '1941');
      await page.locator('#W').selectOption('2049');
      await state15(26, '0,04095344770276870814', '0,00653591046666970396', '−2,898565713206');
      await page.locator('#a').selectOption('0.0000000015');
      await page.locator('#flip').click();
      await state15(25, '0,04893075215439727701', '0,00667096923597533527', '−2,817577984301');
      await page.locator('#form button[type=reset]').click();
      await page.waitForFunction(() => document.getElementById('x').textContent === '0,04095346750856195685');
      assert.deepEqual(await inputs15(), initial15);
      await default15();
      if (lang) await page.setViewportSize({width:1440,height:1040});
      checks.push((lang || 'en') + ' I1.15 study, four digests, six weight pairs, iteration table, signal change and reset');
      await page.goto(base + lang);
      assert.match(await i1Weight21.locator('#dust-i1-weight21-title').innerText(), /^I1\.14\b/);
      await i1Weight21.locator('a').first().click();
      const weight21Files = [
        ['X6_SCALE_I1_14.html', '35131af27de03fe1065a5ed78e9bd5693b80667dc6d18712bf14fb5d6bde905f'],
        ['X6_SCALE_I1_14.pdf', '9644cfce676bcfb6c8dff9c01a7b9841700e22bae53d5592dfbcd8d2db06fb20'],
        ['X6_SCALE_I1_14_Pruefpaket.zip', 'd04ee1d41ab65559f081b74e1470e1d7504e7b0245f745024783df5e3e776f46'],
        ['pruefung/Lauf.txt', '5867f9d5ae072707c5e33e8cd9bbbfcdc48972c688240fc950245567d4fc76a1']
      ];
      await checkStudy(weight21Base, weight21Files, dec23);
      assert.deepEqual(await page.locator('#gegenprobe tbody td:last-child').allTextContents(),
                       ['0,0124920564', '0,0124920030']);
      await page.locator('#nachrechnen details summary').click();
      assert.deepEqual(await page.locator('#nachrechnen details .hash').allTextContents(),
                       weight21Files.slice(0, 3).map(([, digest]) => digest));
      await page.goto(base + lang);
      if (lang) await page.setViewportSize({width:360,height:800});
      await i1Weight21.locator('a').last().click();
      assert.equal(page.url(), weight21View);
      const initial21 = ['26', 'L', '1941', '0', '2049'];
      const inputs21 = () => page.locator('#wahl select').evaluateAll(els => els.map(el => el.value));
      assert.deepEqual(await inputs21(), initial21);
      assert.equal(await page.locator('#zahl').textContent(), '0,0124920563993317');
      assert.deepEqual(await page.locator('.cmp strong').allTextContents(),
                       ['0,012492056437207', '0,012492003025664']);
      for (const summary of await page.locator('details summary').all()) await summary.click();
      assert.equal(await page.locator('#eingabe dd').count(), 5);
      assert.equal(await page.locator('#hilfe dd').count(), 3);
      // From ansicht.daten() and ort21.lese(), in D/a/W order. Each line is
      // w21|t21|det with 16/13/7 decimal places, rounded as in the German UI.
      const targets21 = {
        L25: 'e0e2d26d74cddb62042940aa8463a41eef07c6f89e4df403e630e8608abeb1f0',
        L26: '92219e6aa12c0ecfe6c92992a0cfecbe5a12c193bfd1444ae50fdc2e0ac3f167',
        B25: '8e20126d131f21eba8dfff2e0a6b52848c00f0e483f45a3eddc01d80541f6d05',
        B26: 'a6948f565d9c005c04ec0d64580ebce1616f8978794f7be2d47d5eee2f877963',
        U25: '929ec909d276b76b2bb38806e2534f3f15c9b648ddeff99fee872f0f6372ca8e',
        U26: '695077c8bbe5090484612b895d324d632a8f6d47853b9344033b555f87ee13be'
      };
      for (const [key, digest] of Object.entries(targets21)) {
        const n = key.slice(1);
        await page.locator('#st').selectOption(n);
        await page.locator('#mo').selectOption(key[0]);
        assert.equal(await page.locator('#eltern').textContent(), n === '25' ? '23' : '11, 13, 23, 24');
        const rows = await page.evaluate(() => {
          const el = id => document.getElementById(id);
          const values = [];
          for (let i = 0; i < 36; i++) {
            el('pr').selectedIndex = Math.floor(i / 9);
            el('qu').selectedIndex = Math.floor(i / 3) % 3;
            el('we').selectedIndex = i % 3;
            el('we').dispatchEvent(new Event('change', {bubbles:true}));
            values.push(['zahl','zeit','det'].map(id => el(id).textContent).join('|'));
          }
          return values.join('\n');
        });
        assert.equal(require('node:crypto').createHash('sha256').update(rows).digest('hex'), digest, key);
        assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth),
                  'I1.14 horizontal overflow with open details');
      }
      await page.locator('#wahl button[type=reset]').click();
      await page.waitForFunction(() => document.getElementById('zahl').textContent === '0,0124920563993317');
      assert.deepEqual(await inputs21(), initial21);
      if (lang) await page.setViewportSize({width:1440,height:1040});
      checks.push((lang || 'en') + ' I1.14 study, four digests, 216 weights, clocks and determinants, reset and counterexamples');
      await page.goto(base + lang);
      assert.match(await i1Balance.locator('#dust-i1-balance-title').innerText(), /^I1\.13\b/);
      await i1Balance.locator('a').first().click();
      await checkStudy(balanceBase, [
        ['X6_SCALE_I1_13.html', 'dcc12e029232b9251936a2da3ea1ee8ef0d292c41a1bd946435aa30aa782934c'],
        ['X6_SCALE_I1_13.pdf', '2e15bb8c122cd34d8add652e44e9747aca50a9a5bea9863d7a8346f7bf44f480'],
        ['X6_SCALE_I1_13_Pruefpaket.zip', '6f061e260a2a75d33b659eb25e805c873b1e0008cd0666a396f8dfdb80fbdde3'],
        ['pruefung/Lauf.txt', '34a106be581b47043bd1e52be033526659a73c78f52c871ba4de6479ccb7485a']
      ]);
      await page.goto(base + lang);
      if (lang) await page.setViewportSize({width:360,height:800});
      await i1Balance.locator('a').last().click();
      assert.equal(page.url(), balanceView);
      assert.equal(await page.locator('#netz').inputValue(), '26');
      assert.equal(await page.locator('#mode').inputValue(), 'L');
      const balanceTargets = {
        '25L': [-0.21092783, 2.06408430], '25B': [-0.28371805, 1.90125605], '25U': [-0.21092783, 2.06408430],
        '26L': [-0.23216661, 1.71278443], '26B': [-0.30504649, 1.54868551], '26U': [-0.23216661, 1.71278443]
      };
      for (const n of ['25', '26']) {
        await page.locator('#netz').selectOption(n);
        for (const mode of ['L', 'B', 'U']) {
          await page.locator('#mode').selectOption(mode);
          assert.equal(await page.locator('#step').inputValue(), '0');
          assert.ok(await page.locator('#back').isDisabled());
          assert.deepEqual(await page.locator('#q0, #k0').allTextContents(), ['0,00000000', '0,00000000']);
          await page.locator('#next').click();
          assert.equal(await page.locator('#step').inputValue(), '1');
          await page.locator('#back').click();
          assert.equal(await page.locator('#step').inputValue(), '0');
          await page.locator('#end').click();
          assert.equal(await page.locator('#step').inputValue(), String(n - 6));
          assert.ok(await page.locator('#next').isDisabled());
          assert.deepEqual(await page.locator('#q1, #k1').allTextContents(), ['0,00000000', '0,00000000']);
          await page.locator('#eta').press('Home');
          assert.equal(await page.locator('#etext').textContent(), '−0,99');
          await page.locator('#eta').press('End');
          assert.equal(await page.locator('#etext').textContent(), '0,99');
          await page.evaluate(({last, target}) => {
            const el = id => document.getElementById(id);
            const value = id => Number(el(id).textContent.replace('−', '-').replace(',', '.'));
            const move = (id, i) => {
              el(id).value = String(i);
              el(id).dispatchEvent(new Event('input', {bubbles:true}));
            };
            for (let i = 0; i <= last; i++) {
              move('step', i);
              for (const [j, key] of ['q', 'k'].entries()) {
                if (value(key + '2') !== target[j] ||
                    !(Math.abs(value(key + '0') + value(key + '1') - target[j]) <= 1.1e-8)) {
                  throw new Error('I1.13 balance ' + key + ' at step ' + i);
                }
              }
            }
            const t = value('tt');
            for (let i = -99; i <= 99; i++) {
              move('eta', i);
              if (value('tt') !== t || value('etext') !== i / 100 ||
                  !(Math.abs(value('aa') + value('bb') - 2 * t) < 2.01e-6) ||
                  Math.sign(value('aa') - value('bb')) !== Math.sign(i)) {
                throw new Error('I1.13 clock split at offset ' + i);
              }
            }
          }, {last:n - 6, target:balanceTargets[n + mode]});
          await page.locator('#reset').click();
          assert.equal(await page.locator('#eta').inputValue(), '0');
          assert.equal(await page.locator('#aa').textContent(), await page.locator('#bb').textContent());
          assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth),
                    'I1.13 horizontal overflow');
        }
      }
      if (lang) await page.setViewportSize({width:1440,height:1040});
      checks.push((lang || 'en') + ' I1.13 study, four digests, 123 balances and 1194 offsets across six cases');
      await page.goto(base + lang);
      assert.match(await i1Channel.locator('#dust-i1-channel-title').innerText(), /^I1\.12\b/);
      await i1Channel.locator('a').first().click();
      await checkStudy(channelBase, [
        ['X6_SCALE_I1_Reaktionskanal.html', '485d3ec5ba26d17bf622a31b73994df2d6df510e4a268d03b6897d8017088c96'],
        ['X6_SCALE_I1_Reaktionskanal.pdf', '6528000cb8c53044507286fd7fe3df772bc55189406947d7310174d0440e3237'],
        ['X6_SCALE_I1_Reaktionskanal_Pruefpaket.zip', 'aa0f907a289ddb0395c3844e46bcdf8c9e6588ad388c32592d5110e062418acd'],
        ['pruefung/Lauf.txt', '6eefe524e0b322d4e8db4be9fe55061a5f1d1662688f4bcaecd6fc98f364cc8e']
      ]);
      await page.goto(base + lang);
      if (lang) await page.setViewportSize({width:360,height:800});
      await i1Channel.locator('a').last().click();
      assert.equal(page.url(), channelView);
      const channelFits = async () => {
        assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth),
                  'I1.12 horizontal overflow');
        assert.ok(await page.locator('.card, .panel, .actions, details[open]').evaluateAll(
          els => els.every(el => el.scrollWidth <= el.clientWidth + 1)), 'I1.12 clipped panel');
      };
      const channelState = async (locked, rank, a, b) => {
        assert.equal(await page.locator('#fixed').isVisible(), locked);
        assert.equal(await page.locator('#free').isVisible(), !locked);
        assert.equal(await page.locator('#lock').getAttribute('aria-pressed'), String(locked));
        assert.equal(await page.locator('#move').getAttribute('aria-pressed'), String(!locked));
        assert.ok((await page.locator('#explain').textContent()).startsWith('Rang ' + rank + '.'));
        assert.deepEqual(await page.locator('#outA, #outB').allTextContents(), [a, b]);
        await channelFits();
      };
      assert.equal(await page.locator('#case').inputValue(), '2');
      assert.equal(await page.locator('#mode').inputValue(), 'L');
      await channelState(true, 2, 'exakt 0', '[−77,559 bis −77,537]');
      for (const [mode, fixedB, freeA, freeB] of [
        ['L', '[−77,559 bis −77,537]', '[38245,924 bis 38248,640]', '[−152874,750 bis −152868,620]'],
        ['B', '[−77,560 bis −77,536]', '[38244,551 bis 38245,654]', '[−152864,209 bis −152861,718]'],
        ['U', '[−77,557 bis −77,538]', '[38261,118 bis 38261,245]', '[−152927,414 bis −152927,127]']
      ]) {
        await page.locator('#mode').selectOption(mode);
        await page.locator('#case').selectOption('1');
        await page.locator('#lock').click();
        await channelState(true, 1, 'exakt 0', 'exakt 0');
        await page.locator('#case').selectOption('2');
        await channelState(true, 2, 'exakt 0', fixedB);
        await page.locator('#move').click();
        await page.locator('#v').press('Home');
        await page.locator('#z').press('End');
        assert.deepEqual(await page.locator('#ov, #oz').allTextContents(), ['−1,00', '1,00']);
        await channelState(false, 2, freeA, freeB);
        await page.locator('#reset').click();
        assert.deepEqual(await page.locator('#ov, #oz').allTextContents(), ['0,00', '0,00']);
        await channelState(false, 2, 'exakt 0', 'exakt 0');
      }
      await page.locator('details summary').first().click();
      assert.ok(await page.locator('details[open]').count() > 0);
      await channelFits();
      if (lang) await page.setViewportSize({width:1440,height:1040});
      checks.push((lang || 'en') + ' I1.12 study, four digests, fixed A for D1 and D2 in three modes, keyboard input and reset');
      await page.goto(base + lang);
      assert.match(await i1Boundary.locator('#dust-i1-boundary-title').innerText(), /^I1\.11\b/);
      await i1Boundary.locator('a').first().click();
      await checkStudy(boundaryBase, [
        ['X6_SCALE_I1_Randdynamik.html', '85d82cb404b58b9c99d53e81db6ba20d1d43dd589bff336a131a47c051d93147'],
        ['X6_SCALE_I1_Randdynamik.pdf', '58a36b36706652aff624202ba6b48a09955fd4d23cebf9ad5fdcf1c1c726f179'],
        ['X6_SCALE_I1_Randdynamik_Pruefpaket.zip', '17a3db541c68c46b019b855e2369fcb3316cd73fa6fa90667a3794f1ec664cc8'],
        ['pruefung/Lauf.txt', '308ef626186bdc94269a22454875101d1d9e7f7a1c19c74bb5c1d9360d47f5f6']
      ]);
      await page.goto(base + lang);
      if (lang) await page.setViewportSize({width:360,height:800});
      await i1Boundary.locator('a').last().click();
      assert.equal(page.url(), boundaryView);
      const boundaryState = async (preset, weights, hits25, hits26, warning) => {
        assert.deepEqual(await page.locator('#regler input[type=range]').evaluateAll(
          sliders => sliders.map(s => Number(s.value))), weights);
        assert.deepEqual(await page.locator('#regler output').allTextContents(), weights.map(String));
        assert.deepEqual(await page.locator('.btn [aria-pressed=true]').evaluateAll(
          buttons => buttons.map(b => b.id)), preset ? [preset] : []);
        assert.equal(await page.locator('#n25').textContent(), hits25 + ' von 102’378');
        assert.equal(await page.locator('#n26').textContent(), hits26 + ' von 119’316');
        assert.equal(await page.locator('#status.warn').count(), Number(warning));
        assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth),
                  'I1.11 horizontal overflow for ' + weights);
        assert.ok(await page.locator('.card, #regler, .btn, details[open]').evaluateAll(
          els => els.every(e => e.scrollWidth <= e.clientWidth + 1)), 'I1.11 clipped panel for ' + weights);
      };
      const calibration = async () => {
        await boundaryState('kal', [1,6,4,4], '1', '1', false);
        assert.deepEqual(await page.locator('#r25, #r26').allTextContents(),
                         ['Endantwort −9 · Abstand 3,09 %', 'Endantwort 2 · Abstand 12,50 %']);
        assert.match(await page.locator('#status').textContent(), /Beide Stämme sind eindeutig/);
      };
      await calibration();
      await page.locator('#drei').click();
      await boundaryState('drei', [1,6,4,0], '3', '3', true);
      assert.match(await page.locator('#status').textContent(), /Mehrere Paare/);
      assert.deepEqual(await page.locator('#b25, #b26').evaluateAll(bars => bars.map(b => b.style.width)), ['0%', '0%']);
      await page.locator('#gleich').click();
      await boundaryState('gleich', [1,1,1,1], '21', '28', true);
      await page.locator('#a6').press('Home');
      await boundaryState(null, [0,1,1,1], '20’706', '1’035', true);
      assert.equal(await page.locator('#r25').textContent(), 'Endantwort 0 · Referenz null');
      assert.equal(await page.locator('#r26').textContent(), 'Endantwort 2 · Abstand 0,00 %');
      for (const id of ['a11', 'a13', 'a18']) await page.locator('#' + id).press('Home');
      await boundaryState(null, [0,0,0,0], '102’378', '119’316', true);
      assert.match(await page.locator('#status').textContent(), /undefiniert/);
      for (const summary of await page.locator('details summary').all()) await summary.click();
      assert.equal(await page.locator('details[open]').count(), 2);
      await page.locator('#kal').click();
      await calibration();
      if (lang) await page.setViewportSize({width:1440,height:1040});
      checks.push((lang || 'en') + ' I1.11 study, four digests, three presets, four keyboard sliders and zero reference cases');
      await page.goto(base + lang);
      assert.match(await i1Preservation.locator('#dust-i1-preservation-title').innerText(), /^I1\.10\b/);
      await i1Preservation.locator('a').first().click();
      await checkStudy(preservationBase, [
        ['X6_SCALE_I1_Kausale_Erhaltung.html', '04762592e9b3133d6c31e36ce35e3747b52753dcdcac561d27281eeed11bdd0e'],
        ['X6_SCALE_I1_Kausale_Erhaltung.pdf', '47b13c86a88a15827ccf0918f22c97d58907dc98c6000c65fec6f4b1dfc49fe7'],
        ['X6_SCALE_I1_Kausale_Erhaltung_Pruefpaket.zip', 'b862c8519e01410c0d8f470782b6bf273af8277f1533509d4dda8209a32a9076'],
        ['pruefung/Lauf.txt', 'e3f4d47387ac6c7e81724a1409c397d25f68ae9474dccf4ee9bf7fd221d899e0']
      ]);
      await page.goto(base + lang);
      await i1Preservation.locator('a').last().click();
      assert.equal(page.url(), preservationView);
      if (lang) await page.setViewportSize({width:360,height:800});
      const preservationFits = async () => {
        assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth),
                  'I1.10 page overflow');
        assert.ok(await page.locator('.sheet, .controls, .probe, .values article, #diagram figure, .mix').evaluateAll(
          nodes => nodes.every(el => el.scrollWidth <= el.clientWidth + 1)), 'I1.10 clipped panel');
      };
      const earlyValues = () => page.locator('#clock, #weight, #r3, #r19').allTextContents();
      const checkReference = async () => {
        assert.equal(await page.locator('.controls [aria-pressed="true"]').getAttribute('id'), 'ref');
        assert.deepEqual(await page.locator('#diagram figcaption b').allInnerTexts(), ['11, 13, 23, 24', '11, 13, 23, 24']);
        assert.deepEqual(await earlyValues(), Array(4).fill('0,00000'));
        assert.equal(await page.locator('#zero').getAttribute('aria-pressed'), 'true');
        assert.deepEqual(await page.locator('#a3, #a19').allTextContents(), ['0,00000', '0,00000']);
        assert.equal(await page.locator('#mix0').getAttribute('aria-pressed'), 'true');
        assert.equal(await page.locator('#amount').inputValue(), '25');
        assert.equal(await page.locator('#distance').innerText(), 'Totalvariationsabstand 0,25');
        assert.equal(await page.locator('details[open]').count(), 0);
        await preservationFits();
      };
      await checkReference();
      for (const id of ['past', 'terms', 'tv']) await page.locator('#' + id + ' summary').click();
      assert.equal(await page.locator('details[open]').count(), 3);
      for (const [choice, parentsA, values, samples] of [
        ['v0', '12, 23, 24', ['−31,92195', '−1,58941', '+5,73598', '+0,28560'],
          [['+126,14978', '+4,90956'], ['+129,01777', '0,00000'], ['+131,88576', '−4,62396']]],
        ['v1', '12, 13, 23, 24', ['−62,26719', '−3,10032', '+11,18864', '+0,55709'],
          [['+246,06869', '+9,57663'], ['+251,66301', '0,00000'], ['+257,25733', '−9,01954']]]
      ]) {
        await page.locator('#' + choice).click();
        assert.equal(await page.locator('.controls [aria-pressed="true"]').getAttribute('id'), choice);
        assert.equal(await page.locator('#flag').textContent(), choice.toUpperCase() + ' · Exakt stationär');
        assert.match(await page.locator('#title').innerText(), /ausgeschlossen/);
        assert.deepEqual(await page.locator('#diagram figcaption b').allInnerTexts(), [parentsA, '14, 23, 24']);
        assert.equal(await page.locator('.pair [aria-pressed="true"]').getAttribute('id'), 'mix' + choice[1]);
        // A change of solution retains the current virtual displacement.
        if (choice === 'v1') assert.deepEqual(await page.locator('#a3, #a19').allTextContents(), samples[2]);
        for (const [i, step] of ['minus', 'zero', 'plus'].entries()) {
          await page.locator('#' + step).click();
          assert.equal(await page.locator('.probe [aria-pressed="true"]').getAttribute('id'), step);
          assert.equal(await page.locator('#u1').textContent(), 't₁ = ' + ['0,90625', '1,00000', '1,09375'][i]);
          assert.equal(await page.locator('#u2').textContent(), 't₂ = ' + ['1,875', '2,000', '2,125'][i] + '0152587890625');
          assert.deepEqual(await page.locator('#a3, #a19').allTextContents(), samples[i]);
          assert.deepEqual(await earlyValues(), values);
          await preservationFits();
        }
      }
      // The mixture is a separate experiment. It must leave V1 and its probe intact.
      for (const id of ['mix0', 'mix1']) {
        await page.locator('#' + id).click();
        for (const [key, percent] of [['Home', 0], ['ArrowRight', 1], ['End', 100]]) {
          await page.locator('#amount').press(key);
          assert.equal(await page.locator('#amount').inputValue(), String(percent));
          assert.equal(await page.locator('#percent').textContent(), percent + ' %');
          assert.equal(await page.locator('#otherMass').textContent(), 'V' + id[3] + ' ' + percent + ' %');
          assert.equal(await page.locator('#refMass').textContent(), 'Referenz ' + (100 - percent) + ' %');
          assert.equal(await page.locator('#distance').innerText(),
                       'Totalvariationsabstand ' + (percent / 100).toFixed(2).replace('.', ','));
          assert.equal((await page.locator('#meaning').textContent()).includes('scheidet'), percent > 0);
          assert.equal(await page.locator('#v1').getAttribute('aria-pressed'), 'true');
          assert.deepEqual(await page.locator('#a3, #a19').allTextContents(), ['+257,25733', '−9,01954']);
          await preservationFits();
        }
      }
      await page.locator('#reset').click();
      await checkReference();
      if (lang) await page.setViewportSize({width:1440,height:1040});
      checks.push((lang || 'en') + ' I1.10 study, four digests, V0/V1, three probe settings, independent mixture and reset');
      await page.goto(base + lang);
      assert.match(await i1Retention.locator('#dust-i1-retention-title').innerText(), /^I1\.9\b/);
      await i1Retention.locator('a').first().click();
      await checkStudy(retentionBase, [
        ['X6_SCALE_I1_Erhaltungsbedingungen.html', '24b31b15de297643df1f41d280d9167fa379222c81bf404f028399eab6693021'],
        ['X6_SCALE_I1_Erhaltungsbedingungen.pdf', '2f231ad5fd0de7f609e475923a7ddd96081810a0a4f257a0e25e2925bca6116f'],
        ['X6_SCALE_I1_Erhaltungsbedingungen_Pruefpaket.zip', 'a8cef3caea7ed66396693edd3e69fa6749be69cd657e20b2e3a98ffbea0d1500'],
        ['pruefung/Lauf.txt', '5933c1366258ea919658570ede54adaccdee41fc649df8603a796190bcf74b31']
      ]);
      await page.goto(base + lang);
      await i1Retention.locator('a').last().click();
      assert.equal(page.url(), retentionView);
      // Exercise the same controls from both hubs, at desktop and phone widths.
      if (lang) await page.setViewportSize({width:360,height:800});
      const retentionState = async (mode, parents) => {
        assert.equal(await page.locator('.controls [aria-pressed="true"]').getAttribute('id'), mode);
        assert.deepEqual(await page.locator('#diagram figcaption b').allInnerTexts(), parents);
        assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth),
                  'I1.9 page overflow in ' + mode);
        assert.ok(await page.locator('#diagram figure, #singlePick:not([hidden]), #conditions').evaluateAll(
          nodes => nodes.every(el => el.scrollWidth <= el.clientWidth + 1)), 'I1.9 clipped content in ' + mode);
      };
      const original26 = ['11, 13, 23, 24', '11, 13, 23, 24'];
      await retentionState('exact', original26);
      assert.equal(await page.locator('#n26').getAttribute('aria-pressed'), 'true');
      await page.locator('#n25').click();
      await retentionState('exact', ['23', '23']);
      await page.locator('#single').click();
      assert.equal(await page.locator('#field option').count(), 50);
      await page.locator('#field').selectOption('w19');
      await retentionState('single', ['12, 23, 24', '14, 23, 24']);
      assert.match(await page.locator('#flag').textContent(), /Typ I$/);
      assert.match(await page.locator('#diagram').innerText(), /9,24150700/);
      await page.locator('#switch').click();
      assert.equal(await page.locator('#field').inputValue(), 'w14');
      assert.match(await page.locator('#flag').textContent(), /Typ II$/);
      await retentionState('single', ['23, 24', '4, 5, 6, 15']);
      await page.locator('#loose').click();
      await retentionState('loose', ['12, 23, 24', '14, 23, 24']);
      assert.match(await page.locator('#conditions').innerText(), /9146.*9149/);
      await page.locator('#s2').click();
      await retentionState('loose', ['23, 24', '11, 23, 24']);
      assert.match(await page.locator('#conditions').innerText(), /54588.*54592/);
      await page.locator('#strong').click();
      await retentionState('strong', ['23', '23']);
      await page.locator('#n26').click();
      await retentionState('strong', original26);
      assert.match(await page.locator('#conditions').innerText(), /R₂₀ − R₁₇.*ε.*7 · 10⁻²¹/);
      assert.match(await page.locator('#conditions').innerText(), /w₂₃ und w₂₄ jeweils ≥ 10⁻²⁰/);
      await page.locator('#reset').click();
      await retentionState('exact', original26);
      if (lang) await page.setViewportSize({width:1440,height:1040});
      checks.push((lang || 'en') + ' I1.9 study, four download digests, exact parents, both single-value witnesses and residual checks');
      await page.goto(base + lang);
      await i1Decision.locator('a').first().click();
      assert.equal(page.url(), decisionBase + 'index.html');
      assert.ok(await page.locator('time[datetime="' + previous + '"]').count() > 0);
      for (const [name, digest] of [
        ['X6_SCALE_I1_Endentscheidung.html', '07ce0c536200fec6227baf1f398fed288f21602528c163582611620e55c47fab'],
        ['X6_SCALE_I1_Endentscheidung.pdf', '0abcf92b0eb05ab88a7ecaa7ced1e5cbd032241749ce8401604758db6bf7c0a2'],
        ['X6_SCALE_I1_Endentscheidung_Pruefpaket.zip', 'c923b926fd97c9ac7a543e68ac7f46ed47c4da13a2545e41d982d6518406823f']
      ]) {
        const url = await page.locator('a[href$="' + name + '"]').first().evaluate(a => a.href);
        assert.equal(url, decisionBase + name);
        const response = await page.request.get(url);
        assert.equal(response.status(), 200);
        assert.equal(require('node:crypto').createHash('sha256').update(await response.body()).digest('hex'), digest, name);
      }
      await page.goto(base + lang);
      await i1Decision.locator('a').last().click();
      assert.equal(page.url(), decisionView);
      assert.equal(await page.locator('#n26').getAttribute('aria-pressed'), 'true');
      assert.match(await page.locator('#lesen').innerText(), /0,2080 > 0,2059\s+→\s+\+1/);
      assert.match(await page.locator('#vorhersage').innerText(), /muss 13 an beide/);
      assert.equal(await page.locator('#result').innerText(), 'Beides ist möglich');
      await page.locator('#fields').click();
      assert.equal(await page.locator('#result').innerText(), '13 gehört dazu');
      await page.locator('#n25').click();
      assert.equal(await page.locator('#n25').getAttribute('aria-pressed'), 'true');
      assert.match(await page.locator('#lesen').innerText(), /0,2038 < 0,2059\s+→\s+−1/);
      assert.match(await page.locator('#vorhersage').innerText(), /keiner der Ausgänge 13/);
      assert.equal(await page.locator('#result').innerText(), '13 bleibt ausserhalb');
      await page.locator('#rule').click();
      assert.equal(await page.locator('#result').innerText(), '13 bleibt ausserhalb');
      await page.locator('#n26').click();
      assert.equal(await page.locator('#result').innerText(), '13 gehört dazu');
      await page.locator('#reset').click();
      assert.equal(await page.locator('#weights').getAttribute('aria-pressed'), 'true');
      assert.equal(await page.locator('#result').innerText(), 'Beides ist möglich');
      checks.push((lang || 'en') + ' I1.8 early readout, both branches, fixed fields, pairing rule and three download digests');
      await page.goto(base + lang);
      await i1Transfer.locator('a').first().click();
      assert.equal(page.url(), transferBase + 'index.html');
      assert.ok(await page.locator('time[datetime="' + previous + '"]').count() > 0);
      await page.goto(base + lang);
      await i1Transfer.locator('a').last().click();
      assert.equal(page.url(), transferView);
      assert.equal(await page.locator('#result').innerText(), 'Keine gemeinsame Prognose');
      await page.locator('#y').click();
      assert.equal(await page.locator('#result').innerText(), 'Die Bereiche überlappen sich');
      checks.push((lang || 'en') + ' I1.7 study and transfer comparison for both weights');
      await page.goto(base + lang);
      const i1Growth = page.locator('article.dust-case[aria-labelledby="dust-i1-growth-title"]');
      const growthBase = base + 'research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/';
      const growthView = growthBase + 'X6_SCALE_I1_Wachstumsregel.html';
      assert.equal(await page.locator('article.dust-case').nth(100).getAttribute('aria-labelledby'), 'dust-i1-growth-title');
      assert.equal(await i1Growth.locator('time').getAttribute('datetime'), previous);
      assert.equal(await i1Growth.locator('time').innerText(), previousLabel);
      assert.match(await i1Growth.innerText(), /16.*19/s);
      assert.match(await i1Growth.innerText(), /P3 HOLD/);
      assert.equal(await i1Growth.locator('a').first().evaluate(a => a.href), growthBase + 'index.html');
      assert.equal(await i1Growth.locator('a').last().evaluate(a => a.href), growthView);
      await i1Growth.locator('a').first().click();
      assert.equal(page.url(), growthBase + 'index.html');
      assert.ok(await page.locator('time[datetime="' + previous + '"]').count() > 0);
      for (const [name, expectedDigest] of [
        ['X6_SCALE_I1_Wachstumsregel.html', 'a796e382c3fb81ec89867c084cca702c568fdbd5ce8b7b39c5f6da45b5be31cb'],
        ['X6_SCALE_I1_Wachstumsregel.pdf', '03a94015ebc271cda4635a4f977eb97063fa6dc40bafd360193b6952cc423ddc'],
        ['X6_SCALE_I1_Wachstumsregel_Pruefpaket.zip', '2af4db4e13b803afdebc135a882878afbf5e298b9163f2e2e97f52f65a8b5fba']
      ]) {
        const url = await page.locator('a[href$="' + name + '"]').first().evaluate(a => a.href);
        assert.equal(url, growthBase + name);
        const response = await page.request.get(url);
        assert.equal(response.status(), 200);
        assert.equal(require('node:crypto').createHash('sha256').update(await response.body()).digest('hex'),
                     expectedDigest, name);
      }
      await page.goto(base + lang);
      await i1Growth.locator('a').last().click();
      assert.equal(page.url(), growthView);

      const growthReadout = () => Promise.all(['branch', 'parents', 'x4', 'y4'].map(id => page.locator('#' + id).innerText()));
      const growthInitial = ['N26', 'Eltern von 25 · 11, 13, 23 und 24', '0,04095346750856', '0,00653591080211'];
      assert.deepEqual(await growthReadout(), growthInitial);
      assert.equal(await page.locator('#x1').innerText(), '0,04095346727937');
      assert.equal(await page.locator('#flow svg circle').count(), 10);
      await page.locator('#minus').click();
      assert.deepEqual(await growthReadout(), ['N25', 'Eltern von 24 · nur 23', '0,04893073269771', '0,00667096890645']);
      assert.equal(await page.locator('#flow svg circle').count(), 9);
      await page.locator('#mB').click();
      await page.locator('#d').press('End');
      assert.equal(await page.locator('#dval').innerText(), '2050,00');
      assert.equal(await page.locator('#dInc').isDisabled(), true);
      assert.equal(await page.locator('#x4').innerText(), '0,06301961469767');
      await page.locator('#mU').click();
      assert.equal(await page.locator('#dval').innerText(), '1941,000000');
      await page.locator('#plus').click();
      await page.locator('#aInc').click();
      await page.locator('#wDec').click();
      assert.equal(await page.locator('#x4').innerText(), '0,04095346733683');
      assert.equal(await page.locator('#y4').innerText(), '0,00653591079682');
      await page.locator('#reset').click();
      assert.equal(await page.locator('#mL').getAttribute('aria-pressed'), 'true');
      assert.deepEqual(await growthReadout(), growthInitial);
      checks.push((lang || 'en') + ' I1.6 early weights, both final parent sets, all three modes and three download digests');
      await page.goto(base + lang);
      const i1End = page.locator('article.dust-case[aria-labelledby="dust-i1-end-title"]');
      const endBase = base + 'research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/';
      const endView = endBase + 'X6_SCALE_I1_Endverknuepfung.html';
      assert.equal(await page.locator('article.dust-case').nth(101).getAttribute('aria-labelledby'), 'dust-i1-end-title');
      assert.equal(await i1End.locator('time').getAttribute('datetime'), previous);
      assert.equal(await i1End.locator('time').innerText(), previousLabel);
      assert.match(await i1End.innerText(), /N26/);
      assert.match(await i1End.innerText(), /13/);
      assert.match(await i1End.innerText(), /P3 HOLD/);
      assert.equal(await i1End.locator('a').first().evaluate(a => a.href), endBase + 'index.html');
      assert.equal(await i1End.locator('a').last().evaluate(a => a.href), endView);
      await i1End.locator('a').first().click();
      assert.equal(page.url(), endBase + 'index.html');
      assert.ok(await page.locator('time[datetime="' + previous + '"]').count() > 0);
      for (const [name, expectedDigest] of [
        ['X6_SCALE_I1_Endverknuepfung.html', '95775602cbd9525d0e221815baccef7913e63be15b368cff21c704efe308669b'],
        ['X6_SCALE_I1_Endverknuepfung.pdf', '2638b57b8608f0145ff83776c4122dcdd17ec42b5ee557618faf4ddde3f5e5c8'],
        ['X6_SCALE_I1_Endverknuepfung_Pruefpaket.zip', 'd0c7fd08642469c707bc9ad1e16bb14689ba13dc7aaa1e36cc505caa960cf30c']
      ]) {
        const url = await page.locator('a[href$="' + name + '"]').first().evaluate(a => a.href);
        assert.equal(url, endBase + name);
        const response = await page.request.get(url);
        assert.equal(response.status(), 200);
        assert.equal(require('node:crypto').createHash('sha256').update(await response.body()).digest('hex'),
                     expectedDigest, name);
      }
      await page.goto(base + lang);
      await i1End.locator('a').last().click();
      assert.equal(page.url(), endView);
      const endCases = () => Promise.all(['#a', '#b'].map(id => page.locator(id).inputValue()));
      const endDelta = () => page.locator('#values tr td:last-child').allTextContents();
      assert.deepEqual(await endCases(), ['1', '3']);
      assert.deepEqual(await endDelta(), ['+8,456854', '+0,095739', '−8,551467', '−0,095774']);
      assert.equal(await page.locator('#cx').getAttribute('data-stop'), 'true');
      assert.equal(await page.locator('#cy').getAttribute('data-stop'), 'false');
      assert.equal(await page.locator('#answer').getAttribute('data-block'), 'true');
      await page.locator('#swap').click();
      assert.deepEqual(await endCases(), ['3', '1']);
      assert.deepEqual(await endDelta(), ['−8,456854', '−0,095739', '+8,551467', '+0,095774']);
      await page.locator('#a').selectOption('0');
      assert.equal(await page.locator('#answer').getAttribute('data-block'), 'false');
      await page.locator('#b').selectOption('3');
      assert.equal(await page.locator('#cy').getAttribute('data-stop'), 'true');
      await page.locator('#reset').click();
      assert.deepEqual(await endCases(), ['1', '3']);
      checks.push((lang || 'en') + ' I1.5 N26 end links, weight and flux differences, swap and three download digests');
      await page.goto(base + lang);
      const i1Past = page.locator('article[aria-labelledby="dust-i1-past-title"]');
      const pastBase = base + 'research/rax_cqg/dust_collapse/x6_scale_i1_vorbereich_v1_0/';
      const pastView = pastBase + 'X6_SCALE_I1_Vorbereich.html';
      assert.equal(await i1Past.locator('time').getAttribute('datetime'), previous);
      assert.equal(await i1Past.locator('time').innerText(), previousLabel);
      assert.match(await i1Past.locator('h3').innerText(), /16.*19/);
      assert.match(await i1Past.innerText(), /W/);
      assert.match(await i1Past.innerText(), /sieben|seven/i);
      assert.match(await i1Past.innerText(), /P3 HOLD/);
      assert.equal(await i1Past.locator('a').first().evaluate(a => a.href), pastBase + 'index.html');
      assert.equal(await i1Past.locator('a').last().evaluate(a => a.href), pastView);
      assert.equal(JSON.parse(await page.locator('script[type="application/ld+json"]').textContent()).dateModified,
                   dec31);
      await i1Past.locator('a').first().click();
      assert.equal(page.url(), pastBase + 'index.html');
      assert.ok(await page.locator('time[datetime="' + previous + '"]').count() > 0);
      for (const [name, expectedDigest] of [
        ['X6_SCALE_I1_Vorbereich.html', 'e05aa70078037bc568cf1fbe0f78d48e3659daf546d82c566a9f61ddd3148ae6'],
        ['X6_SCALE_I1_Vorbereich.pdf', 'c666d274f98e7b951931a4b00bc24f700c009a25ab7f4a78050eccd161a09cc4'],
        ['X6_SCALE_I1_Vorbereich_Pruefpaket.zip', '96905cc6926d9aee4b19a790cccd33ed0e1992015043b3c378e6132a1b94df2a']
      ]) {
        const url = await page.locator('a[href$="' + name + '"]').first().evaluate(a => a.href);
        assert.equal(url, pastBase + name);
        const response = await page.request.get(url);
        assert.equal(response.status(), 200);
        assert.equal(require('node:crypto').createHash('sha256').update(await response.body()).digest('hex'),
                     expectedDigest, name);
      }
      await page.goto(base + lang);
      await i1Past.locator('a').last().click();
      assert.equal(page.url(), pastView);
      const pastValue = id => page.locator('#' + id).getAttribute('data-value');
      await page.locator('#a').press('End');
      assert.equal(await pastValue('bit'), '1');
      assert.equal(await pastValue('stufe'), '3');
      assert.equal(await pastValue('W'), '2048.99749180000000');
      assert.equal(await pastValue('x'), '0.04893074242605');
      await page.locator('#s').selectOption('1');
      await page.locator('#modus').selectOption('U');
      await page.locator('#a').press('Home');
      assert.equal(await pastValue('bit'), '-1');
      assert.equal(await pastValue('stufe'), '-3');
      assert.equal(await pastValue('W'), '2049.00256530000000');
      assert.equal(await pastValue('y'), '0.00653591059733');
      await page.locator('#variante').selectOption('1');
      assert.equal(await pastValue('W'), '2049.00629898750000');
      checks.push((lang || 'en') + ' I1.4 controller, two branches and three download digests');
      await page.goto(base + lang);
      const i1Weights = page.locator('article[aria-labelledby="dust-i1-weights-title"]');
      const weightsBase = base + 'research/rax_cqg/dust_collapse/x6_scale_i1_gewichte_v1_0/';
      const weightsView = weightsBase + 'X6_SCALE_I1_Gewichte.html';
      assert.equal(await i1Weights.locator('time').getAttribute('datetime'), '2026-12-21');
      assert.equal(await i1Weights.locator('time').innerText(), lang ? '21. Dezember 2026' : '21 December 2026');
      assert.match(await i1Weights.locator('h3').innerText(), /16.*19/);
      assert.match(await i1Weights.innerText(), /L, B.*U.*2.*W.*3/);
      assert.match(await i1Weights.innerText(), /P3 HOLD/);
      assert.equal(await i1Weights.locator('a').first().evaluate(a => a.href), weightsBase + 'index.html');
      assert.equal(await i1Weights.locator('a').last().evaluate(a => a.href), weightsView);
      await i1Weights.locator('a').first().click();
      assert.ok(await page.locator('time[datetime="2026-12-21"]').count() > 0);
      for (const [name, expectedDigest] of [
        ['X6_SCALE_I1_Gewichte.html', '75b51ba7b8dacde60943c33f64e5b9882e35f4d677fdd8639bb553316eac8b88'],
        ['X6_SCALE_I1_Gewichte.pdf', '81443e0601a8816b77226ec06e4a18ffdcb039380db1512b26b37ef6e7aee4e0'],
        ['X6_SCALE_I1_Gewichte_Pruefpaket.zip', '233cf2e37f172b4ea97de6de0df5c9565fc351c44bed2e269ff61b2a8cb78da9']
      ]) {
        const url = await page.locator('a[href$="' + name + '"]').first().evaluate(a => a.href);
        assert.equal(url, weightsBase + name);
        const response = await page.request.get(url);
        assert.equal(response.status(), 200);
        assert.equal(require('node:crypto').createHash('sha256').update(await response.body()).digest('hex'),
                     expectedDigest, name);
      }
      await page.goto(base + lang);
      await i1Weights.locator('a').last().click();
      assert.equal(page.url(), weightsView);
      const weightPrep = page.locator('input#slider');
      const weightPairs = () => Promise.all(['m16', 'm19', 'p16', 'p19'].map(id => page.locator('#' + id).innerText()));
      const referenceWeights = ['0,048930732698', '0,006670968906', '0,040953465862', '0,006535910765'];
      assert.equal(await page.locator('#L').getAttribute('aria-pressed'), 'true');
      assert.deepEqual(await weightPairs(), referenceWeights);
      await page.locator('#B').click();
      await weightPrep.press('End');
      assert.equal(await page.locator('#dval').innerText(), '0,00205');
      assert.deepEqual(await weightPairs(), ['0,063019614698', '0,007031470396', '0,054937668158', '0,006894640100']);
      assert.equal(await page.locator('#dw16').innerText(), '5,80 · 10⁻⁸');
      assert.equal(await page.locator('#dw19').innerText(), '1,436 · 10⁻⁹');
      await page.locator('#U').click();
      const impulse = await page.locator('#msig').innerText();
      assert.deepEqual(await weightPairs(), referenceWeights);
      await weightPrep.press('End');
      assert.equal(await page.locator('#dval').innerText(), '0,001941002');
      assert.equal(await page.locator('#msig').innerText(), impulse);
      assert.deepEqual(await weightPairs(), ['0,048928956062', '0,006670924973', '0,040951667847', '0,006535866469']);
      await page.locator('#reset').click();
      assert.deepEqual(await weightPairs(), referenceWeights);
      checks.push((lang || 'en') + ' weights at 16 and 19, sensitivity to W and three file digests');
      await page.goto(base + lang);
      const branch = page.locator('article[aria-labelledby="dust-i1-branch-title"]');
      const branchBase = base + 'research/rax_cqg/dust_collapse/x6_scale_i1_anfangsreaktionen_v1_0/';
      const branchView = branchBase + 'X6_SCALE_I1_Anfangsreaktionen.html';
      assert.equal(await branch.locator('time').getAttribute('datetime'), '2026-12-21');
      assert.match(await branch.innerText(), /J₀.*J₁.*11.*10.*J₂/);
      assert.match(await branch.innerText(), /P3 HOLD/);
      assert.equal(await branch.locator('a').first().evaluate(a => a.href), branchBase + 'index.html');
      assert.equal(await branch.locator('a').last().evaluate(a => a.href), branchView);
      await branch.locator('a').first().click();
      assert.ok(await page.locator('time[datetime="2026-12-21"]').count() > 0);
      for (const [name, expectedDigest] of [
        ['X6_SCALE_I1_Anfangsreaktionen.html', '2af5a620e3677d54e126a3ea379d847e0012f3e673a5856fca871296e42db564'],
        ['X6_SCALE_I1_Anfangsreaktionen.pdf', '32be89b392ecb366b094166d2ab88237c4ef3bbbfa958c62f096ffab3ada1116'],
        ['X6_SCALE_I1_Anfangsreaktionen_Pruefpaket.zip', '6a765be65b79f0d3c3cc598b9fdfafa41224fe4206f29cf83563f1ab1fe26333']
      ]) {
        const url = await page.locator('a[href$="' + name + '"]').first().evaluate(a => a.href);
        assert.equal(url, branchBase + name);
        const response = await page.request.get(url);
        assert.equal(response.status(), 200);
        assert.equal(require('node:crypto').createHash('sha256').update(await response.body()).digest('hex'),
                     expectedDigest, name);
      }
      await page.goto(base + lang);
      await branch.locator('a').last().click();
      assert.equal(page.url(), branchView);
      const prep = page.locator('input#slider');
      const prepBounds = () => prep.evaluate(el => [el.min, el.max, el.step]);
      assert.deepEqual(await prepBounds(), ['193881', '194807', '1']);
      assert.equal(await page.locator('#L').getAttribute('aria-pressed'), 'true');
      assert.equal(await page.locator('#gap').innerText(), '0,059739');
      await page.locator('#B').click();
      assert.deepEqual(await prepBounds(), ['190100', '205000', '1']);
      await prep.press('End');
      assert.equal(await page.locator('#dval').innerText(), '0,00205');
      assert.equal(await page.locator('#j0').innerText(), '−1,50909');
      assert.equal(await page.locator('#j1').innerText(), '5,39779');
      await page.locator('#U').click();
      assert.deepEqual(await prepBounds(), ['19409995', '19410020', '1']);
      await prep.press('End');
      assert.equal(await page.locator('#dval').innerText(), '0,001941002');
      assert.equal(await page.locator('#minus').innerText(), '0,328655');
      assert.equal(await page.locator('#plus').innerText(), '0,388394');
      await page.locator('#reset').click();
      assert.equal(await page.locator('#dval').innerText(), '0,001941');
      checks.push((lang || 'en') + ' initial reactions, branching at event 2 and three file digests');
      await page.goto(base + lang);
      const localClock = page.locator('article[aria-labelledby="dust-i1-clock-title"]');
      const clockBase = base + 'research/rax_cqg/dust_collapse/x6_scale_i1_materie_uhr_v1_0/';
      const clockView = clockBase + 'X6_SCALE_I1_Materie_Uhr.html';
      assert.equal(await localClock.locator('time').getAttribute('datetime'), '2026-12-21');
      assert.match(await localClock.innerText(), /N25.*N26/);
      assert.match(await localClock.innerText(), /11.*9/);
      assert.match(await localClock.innerText(), /P3 HOLD/);
      assert.equal(await localClock.locator('a').first().evaluate(a => a.href), clockBase + 'index.html');
      assert.equal(await localClock.locator('a').last().evaluate(a => a.href), clockView);
      await localClock.locator('a').first().click();
      assert.ok(await page.locator('time[datetime="2026-12-21"]').count() > 0);
      for (const [name, expectedDigest] of [
        ['X6_SCALE_I1_Materie_Uhr.html', 'ed303e114ff66a69aef56176bfbf68beaaad707b5d2ca4537d7c2fb708726ef6'],
        ['X6_SCALE_I1_Materie_Uhr.pdf', 'adf7085248c29fc70e105d2a094086a2dafbdcc82af1394e9b2f84e4a4ba693a'],
        ['X6_SCALE_I1_Materie_Uhr_Pruefpaket.zip', '19310afbc425eaa7f36041a3f565d2e85a5f8441e544a5a393d8e8d9a43cdd2d']
      ]) {
        const url = await page.locator('a[href$="' + name + '"]').first().evaluate(a => a.href);
        assert.equal(url, clockBase + name);
        const response = await page.request.get(url);
        assert.equal(response.status(), 200);
        assert.equal(require('node:crypto').createHash('sha256').update(await response.body()).digest('hex'),
                     expectedDigest, name);
      }
      await page.goto(base + lang);
      await localClock.locator('a').last().click();
      assert.equal(page.url(), clockView);
      const pulseGap = page.locator('input#d');
      const gapBounds = () => pulseGap.evaluate(el => [el.min, el.max, el.step]);
      assert.deepEqual(await gapBounds(), ['1901', '2099', '1']);
      assert.equal(await page.locator('#wert').innerText(), '0,002000');
      assert.deepEqual(await page.locator('#columns .clock b').allTextContents(),
                       ['5,22712424928', '5,22725231485']);
      assert.match(await page.locator('#columns article').first().innerText(), /N25/);
      assert.match(await page.locator('#columns article').last().innerText(), /N26/);
      await pulseGap.press('End');
      assert.equal(await pulseGap.inputValue(), '2099');
      await page.locator('#b').click();
      assert.deepEqual(await gapBounds(), ['1941', '2021', '1']);
      assert.equal(await page.locator('#wert').innerText(), '0,002021');
      assert.match(await page.locator('#desc').innerText(), /5\/36/);
      await page.locator('#reset').click();
      assert.equal(await page.locator('#a').getAttribute('aria-pressed'), 'true');
      assert.equal(await pulseGap.inputValue(), '2000');
      checks.push((lang || 'en') + ' local weights, both clocks, split rules and three file digests');
      await page.goto(base + lang);
      const i1 = page.locator('article[aria-labelledby="dust-i1-title"]');
      const i1Path = 'research/rax_cqg/dust_collapse/x6_scale_i1_pruefvermerk_v1_0/index.html';
      assert.equal(await i1.locator('time').getAttribute('datetime'), '2026-12-21');
      assert.match(await i1.innerText(), /50\s*%/);
      assert.match(await i1.innerText(), /0[.,]000006135/);
      assert.match(await i1.innerText(), /P3 HOLD/);
      assert.equal(await i1.locator('a').first().evaluate(a => a.href), base + i1Path);
      assert.equal(await i1.locator('a').last().evaluate(a => a.href), base + i1Path + '#fortsetzung');
      await i1.locator('a').first().click();
      assert.ok(await page.locator('time[datetime="2026-12-21"]').count() > 0);
      for (const [name, expectedDigest] of [
        ['X6_SCALE_I1_Pruefvermerk.pdf', '50f640de5f3a7bc6d170dcc911b40a6da96ac15525611fc359883789d4233057'],
        ['X6_SCALE_I1_Pruefpaket.zip', 'b129ad23ce45a53ebff1d7786d14cf4c85c18a9f0c922afa2653228a7fa6633a']
      ]) {
        const url = await page.locator('a[href$="' + name + '"]').first().evaluate(a => a.href);
        const response = await page.request.get(url);
        assert.equal(response.status(), 200);
        assert.equal(require('node:crypto').createHash('sha256').update(await response.body()).digest('hex'),
                     expectedDigest, name);
      }
      await page.goto(base + lang);
      await i1.locator('a').last().click();
      assert.equal(page.url(), base + i1Path + '#fortsetzung');
      assert.ok(await page.locator('#fortsetzung').isVisible());
      const share = page.locator('input#anteil');
      const bound = page.locator('output#grenze');
      assert.deepEqual(await share.evaluate(el => [el.type, el.min, el.max, el.step || '1']),
                       ['range', '0', '100', '1']);
      assert.equal(await share.inputValue(), '50');
      assert.match(await bound.innerText(), /^50\s*%$/);
      await page.locator('#selten').click();
      assert.equal(await share.inputValue(), '20');
      assert.match(await bound.innerText(), /^80\s*%$/);
      await page.locator('#gleich').click();
      assert.equal(await share.inputValue(), '50');
      assert.match(await bound.innerText(), /^50\s*%$/);
      await share.press('ArrowRight');
      assert.equal(await share.inputValue(), '51');
      assert.match(await bound.innerText(), /^51\s*%$/);
      checks.push((lang || 'en') + ' I1 date, two downloads and probability bound');
      await page.goto(base + lang);
      const review = page.locator('article[aria-labelledby="dust-integration-title"]');
      const reviewPath = 'research/rax_cqg/dust_collapse/x6_scale_integrationspruefung_v1_0/index.html';
      assert.equal(await review.locator('time').getAttribute('datetime'), '2026-12-21');
      assert.match(await review.innerText(), /22 S2/);
      assert.match(await review.innerText(), /−J/);
      assert.match(await review.innerText(), /P3 HOLD/);
      assert.equal(await review.locator('a').first().evaluate(a => a.href), base + reviewPath);
      assert.equal(await review.locator('a').last().evaluate(a => a.href), base + reviewPath + '#leser');
      await review.locator('a').first().click();
      assert.match(await page.locator('h1').innerText(), /Was muss eine kausale Uhr erklären/);
      assert.ok(await page.locator('time[datetime="2026-12-21"]').count() > 0);
      for (const [name, expectedDigest] of [
        ['X6_SCALE_Integrationspruefung.pdf', 'c36d00d6eec183cc7307e53ad8a80650fcfe57ea5df2a36ed7fa0a9dea159e31'],
        ['X6_SCALE_Integrationspruefung_Pruefpaket.zip', '2e55c6433f3442ef151f7c509b3c2cbb27ac41785fe9a454adf1e1735892983a']
      ]) {
        const url = await page.locator('a[href$="' + name + '"]').first().evaluate(a => a.href);
        const response = await page.request.get(url);
        assert.equal(response.status(), 200);
        assert.equal(require('node:crypto').createHash('sha256').update(await response.body()).digest('hex'),
                     expectedDigest, name);
      }
      await page.goto(base + lang);
      await review.locator('a').last().click();
      assert.equal(page.url(), base + reviewPath + '#leser');
      assert.ok(await page.locator('#leser').isVisible());
      await page.locator('#archiv').click();
      assert.match(await page.locator('#befund').innerText(), /100\s*%/);
      await page.locator('#halb').click();
      assert.match(await page.locator('#befund').innerText(), /75\s*%/);
      assert.match(await page.locator('#befund').innerText(), /ausgeschlossen/i);
      checks.push((lang || 'en') + ' integration review date, downloads and two input gaps');
      await page.goto(base + lang);
      assert.equal(await reserveExit.locator('time').getAttribute('datetime'), '2026-12-21');
      assert.match(await reserveExit.innerText(), /P3 HOLD/);
      const experiment = await reserveExit.locator('a').last().evaluate(a => a.href);
      await reserveExit.locator('a').first().click();
      assert.equal(await page.locator('header time').getAttribute('datetime'), '2026-12-21');
      for (const [name, expectedDigest] of [
        ['X6_SCALE_Reserveabfluss.html', '00d39996ba910e07cfed65ea3f8da3d34a8ea4619c3ccbd2db3e3d3f544a54d5'],
        ['X6_SCALE_Reserveabfluss.pdf', 'd1bbfa58c11cefc65c87de695154b0a1d028f8ec4030547661425a923ddbfe64'],
        ['X6_SCALE_Reserveabfluss_Pruefpaket.zip', 'b44f8e1ff354f93cf38e7b2f14abc18349733d78ea3e904515cebe930a84ea77']
      ]) {
        const url = await page.locator('nav a[href="' + name + '"]').evaluate(a => a.href);
        const response = await page.request.get(url);
        assert.equal(response.status(), 200);
        assert.equal(require('node:crypto').createHash('sha256').update(await response.body()).digest('hex'),
                     expectedDigest, name);
      }
      await page.locator('nav a').first().click();
      assert.equal(page.url(), experiment);
      assert.equal(await page.locator('#wahl option').count(), 9);
      await page.selectOption('#wahl', 'Wechsel');
      await page.locator('#erster').click();
      assert.equal(await page.locator('#nr').innerText(), '1 von 3');
      assert.match(await page.locator('#meldung').innerText(), /Freigabe vollständig/);
      await page.locator('#letzter').click();
      assert.equal(await page.locator('#nr').innerText(), '3 von 3');
      assert.ok(await page.locator('#letzter').isDisabled());
      assert.match(await page.locator('#meldung').innerText(), /endet zu früh/);
      await page.selectOption('#wahl', 'Lauf');
      await page.locator('#letzter').click();
      assert.match(await page.locator('#meldung').innerText(), /Freigabe vollständig/);
      assert.equal(await page.locator('#nr').innerText(), '1024 von 1024');
      checks.push((lang || 'en') + ' reserve exit date, three downloads and two handover cases');
      await page.goto(base + lang);
      assert.equal(await reactions.locator('time').getAttribute('datetime'), published);
      assert.match(await reactions.innerText(), lang ? /0,00018962/ : /0\.00018962/);
      const autonomy = page.locator('article[aria-labelledby="dust-autonomy-title"]');
      assert.equal(await autonomy.locator('time').getAttribute('datetime'), published);
      assert.match(await autonomy.innerText(), lang ? /0,00001227/ : /0\.00001227/);
      assert.match(await autonomy.innerText(), /P3 HOLD/);
      const weights = page.locator('article[aria-labelledby="dust-weights-title"]');
      assert.equal(await weights.locator('time').getAttribute('datetime'), published);
      assert.match(await weights.innerText(), lang ? /eine von elf/ : /one of eleven/);
      assert.match(await weights.innerText(), /P3 HOLD/);
      const scaleS2 = page.locator('article[aria-labelledby="dust-scale-s2-title"]');
      assert.equal(await scaleS2.locator('time').getAttribute('datetime'), published);
      assert.match(await scaleS2.innerText(), /P3 HOLD/);
      const s2Report = await scaleS2.locator('a').last().evaluate(a => a.href);
      await scaleS2.locator('a').first().click();
      assert.equal(await page.locator('header time').getAttribute('datetime'), published);
      for (const [name, expectedDigest] of [
        ['X6_SCALE_S2_Kopplungen.html', 'b36869d7dd569b3bd08f82b6bee812c2d295f331280720723d9f48329bb2ccd0'],
        ['X6_SCALE_S2_Kopplungen.pdf', '26d3b104b1f30851e01d32cf35b6a6ec42fa6b1ea025d2baa1ba8809349742a7'],
        ['X6_SCALE_S2_Pruefpaket.zip', '607086f17af33d1f4b932c64d0d356497bd9a6164554669da82ad70b012e8bd7']
      ]) {
        const url = await page.locator('nav a[href="' + name + '"]').evaluate(a => a.href);
        const response = await page.request.get(url);
        assert.equal(response.status(), 200);
        assert.equal(require('node:crypto').createHash('sha256').update(await response.body()).digest('hex'),
                     expectedDigest, name);
      }
      await page.locator('nav a').first().click();
      assert.equal(page.url(), s2Report);
      assert.equal(await page.locator('section[id^="s"]').count(), 11);
      assert.match(await page.locator('h1').innerText(), /Kopplungen/);
      assert.match(await page.locator('#aa').innerText(), /75 %/);
      assert.match(await page.locator('#bb').innerText(), /25 %/);
      assert.match(await page.locator('#hard').innerText(), /Keine Lösung/);
      await page.locator('button[data-z="0"]').click();
      assert.match(await page.locator('#hard').innerText(), /Knick/);
      assert.match(await page.locator('#bb').innerText(), /50 %/);
      assert.match(await page.locator('#soft').innerText(), /eindimensionale Familie/);
      await page.locator('button[data-z="100"]').click();
      assert.match(await page.locator('#hard').innerText(), /beiden Ordnungen/);
      await page.goto(base + lang);
      const scaleS1 = page.locator('article[aria-labelledby="dust-scale-s1-title"]');
      assert.equal(await scaleS1.locator('time').getAttribute('datetime'), published);
      assert.match(await scaleS1.innerText(), /P3 HOLD/);
      const scaleReport = await scaleS1.locator('a').last().evaluate(a => a.href);
      await scaleS1.locator('a').first().click();
      assert.equal(await page.locator('header time').getAttribute('datetime'), published);
      for (const [name, expectedDigest] of [
        ['X6_SCALE_S1_Wirkung.html', 'c34c3304037c4e1500090e51ae205d18306e78cb978cc44cdc9e5efd240ad1a9'],
        ['X6_SCALE_S1_Wirkung.pdf', '278da2e5b962fd0a6e0f77bff0476a1aa19a05c3e046df64286f7233ac72f91f'],
        ['X6_SCALE_S1_Pruefpaket.zip', '3518c2ac8af60a24ff6b7ab437f92137a4d7d844bc946514a6b03b30d2883206']
      ]) {
        const url = await page.locator('nav a[href="' + name + '"]').evaluate(a => a.href);
        const response = await page.request.get(url);
        assert.equal(response.status(), 200);
        assert.equal(require('node:crypto').createHash('sha256').update(await response.body()).digest('hex'),
                     expectedDigest, name);
      }
      await page.locator('nav a').first().click();
      await page.waitForURL(scaleReport, {waitUntil: 'domcontentloaded'});
      assert.equal(page.url(), scaleReport);
      assert.equal(await page.locator('section[id^="s"]').count(), 12);
      assert.match(await page.locator('h1').innerText(), /Wirkung des diskreten Staubmodells/);
      await page.goto(base + lang);
      const weightsReview = await weights.locator('a').last().evaluate(a => a.href);
      await weights.locator('a').first().click();
      assert.equal(await page.locator('header time').getAttribute('datetime'), published);
      const a7Archive = await page.request.get(await page.locator('a[download]').evaluate(a => a.href));
      assert.equal(a7Archive.status(), 200);
      assert.equal(require('node:crypto').createHash('sha256').update(await a7Archive.body()).digest('hex'),
                   'de367444dafedece54f220f36855201f91d3da81c71ed98c1097424971d13616');
      const a7Response = await page.request.get(weightsReview);
      assert.equal(a7Response.status(), 200);
      assert.equal(require('node:crypto').createHash('sha256').update(await a7Response.body()).digest('hex'),
                   'a334fd7e2f36bf2c93d0e1447e8996987b2ae4d3b45c99568b2f19e0f709ad45');
      await page.locator('nav a').first().click();
      assert.equal(page.url(), weightsReview);
      assert.match(await page.locator('h1').innerText(), /16 und 19/);
      await page.locator('#zwei summary').click();
      assert.equal(await page.locator('#zwei details').evaluate(el => el.open), true);
      assert.equal(await page.locator('#zwei tbody tr:visible').count(), 18);
      await page.goto(base + lang);
      const reviewUrl = await autonomy.locator('a').last().evaluate(a => a.href);
      await autonomy.locator('a').first().click();
      assert.equal(await page.locator('header time').getAttribute('datetime'), published);
      const a6Archive = await page.request.get(await page.locator('a[download]').evaluate(a => a.href));
      assert.equal(a6Archive.status(), 200);
      assert.equal(require('node:crypto').createHash('sha256').update(await a6Archive.body()).digest('hex'),
                   '6cd0f0f7aed28f83ef7806d59384fedbf42b8ea14a3bed1aa957258627362c3c');
      await page.locator('nav a').first().click();
      assert.equal(page.url(), reviewUrl);
      assert.match(await page.locator('h1').innerText(), /Ereignis 21/);
      assert.equal(await page.locator('#paare tbody tr').count(), 4);
      await page.locator('#gewichte summary').click();
      assert.equal(await page.locator('#gewichte details').evaluate(el => el.open), true);
      await page.goto(base + lang);
      await reactions.locator('a').first().click();
      assert.equal(await page.locator('header time').getAttribute('datetime'), published);
      const archive = await page.request.get(await page.locator('a[download]').evaluate(a => a.href));
      assert.equal(archive.status(), 200);
      assert.equal(require('node:crypto').createHash('sha256').update(await archive.body()).digest('hex'),
                   '299a6467a866db5e50ebf7407d716b514597c4d175e04512169a9e0728f13515');
      await page.locator('nav a').first().click();
      assert.equal(await page.locator('#grenze').innerText(), '> 0,00085763');
      await page.locator('#minimum').click();
      assert.equal(await page.locator('#grenze').innerText(), '> 0,00018962');
      await page.goto(base + lang);
      const clock = page.locator('article[aria-labelledby="dust-clock-title"]');
      assert.equal(await clock.locator('time').getAttribute('datetime'), '2026-12-13');
      assert.match(await clock.innerText(), /59/);
      assert.match(await clock.innerText(), /P3 HOLD/);
      await clock.locator('a').first().click();
      assert.match(await page.locator('h1').innerText(), /Ereignis 21/);
      assert.equal(await page.locator('details#referenz').getAttribute('open'), null);
      assert.equal(await page.locator('a[download]').count(), 6);
      for (const href of await page.locator('a[download]').evaluateAll(nodes => nodes.map(a => a.href))) {
        const response = await page.request.get(href);
        assert.equal(response.status(), 200, href);
        assert.ok((await response.body()).length > 0, href);
      }
      await page.getByRole('link', {name: 'Prüfbericht lesen'}).click();
      assert.match(await page.locator('h1').innerText(), /Uhr bei 21/);
      await page.goto(base + lang);
      await page.locator('details.dust-rank-archive > summary').click();
      const current = page.locator('article[aria-labelledby="dust-current-title"]');
      assert.equal(await current.locator('time').getAttribute('datetime'), '2026-12-09');
      assert.match(await current.innerText(), /32/);
      assert.match(await current.innerText(), /OPEN/);
      assert.match(await current.innerText(), /P3 HOLD/);
      await current.locator('a').first().click();
      assert.match(await page.locator('h1').innerText(), /Vollständiger C-Rang/);
      assert.equal(await page.locator('#faelle tbody tr').count(), 32);
    }
    checks.push('Autonomy 7 links both homepages to the verified review, 18 intervals and reproduction ZIP');
    checks.push('Autonomy 6 links both homepages to the verified ZIP, thresholds and four examples');
    checks.push('Both homepages date the N25/N26 result and open the checked archive and interactive bounds');
    checks.push('Both homepages open the clock report, all six downloads and the archived 32-case C-rank report');
    for (const lang of ['', 'de/']) {
      await page.goto(base + lang);
      await page.locator('.ns-lab-launch').click();
      assert.equal(page.url(), base + 'app/causal-lab/index.html');
      await page.locator('#events button').first().waitFor({state:'attached'});
      assert.equal(await page.locator('#events button').count(), 3);
      await page.locator('#source').selectOption('noise');
      assert.match(await page.locator('#message').innerText(), /Enthaltung/);
      await page.locator('nav a[href="#modell"]').click();
      await page.locator('#question button').first().click();
      assert.equal(await page.locator('#verdict').innerText(), 'Grenze verletzt');
      assert.match(await page.locator('#effect').innerText(), /Grenze eingehalten/);
    }
    for (const lang of ['', 'de/']) {
      await page.goto(base + lang);
      await page.locator('.ns20-launch').click();
      assert.equal(page.url(), base + 'app/causal-lab/ns11-20/index.html');
      await page.locator('#events button').first().waitFor({state:'attached'});
      assert.equal(await page.locator('#events button').count(), 3);
      await page.locator('#events button').nth(1).click();
      assert.match(await page.locator('#question').innerText(), /zweiten Sensors/);
      await page.locator('nav a[href="#archiv"]').click();
      await page.locator('#spectra .record').first().waitFor();
      assert.equal(await page.locator('#spectra .bar').count(), 14);
    }
    for (const lang of ['', 'de/']) {
      await page.goto(base + lang);
      await page.locator('.ns30-launch').click();
      assert.equal(page.url(), base + 'app/causal-lab/ns21-30/index.html');
      await page.locator('#evidence .channel').first().waitFor({state:'attached'});
      assert.equal(await page.locator('#evidence .channel').count(), 5);
      assert.equal(await page.locator('#after').innerText(), 'Primärsensor');
      await page.locator('#case').selectOption('weakTap');
      assert.match(await page.locator('#outcome').innerText(), /Fehlzuordnung/);
      await page.locator('nav a[href="#signal"]').click();
      assert.match(await page.locator('#history').innerText(), /543–702/);
      await page.locator('nav a[href="#studie"]').click();
      await page.locator('#findings').waitFor();
      assert.match(await page.locator('#gate').innerText(), /2 von 6/);
      assert.equal(await page.locator('#checks .criterion').count(), 6);
    }
    checks.push('Both portals open NS21–NS30, the weak tap example, adaptive pause and concealed test');
    checks.push('Both portals open NS11–NS20, the event planner and two H1 comparisons');
    checks.push('Both portals open Causal Lab, including the signal guard and bridge exchange');
    await page.goto(base + 'app/signal-lab.html');
    await page.locator('#sl-run').click();
    await page.waitForFunction(() => !document.getElementById('sl-export-json').disabled);
    assert.ok(await page.locator('#sl-comparison tbody tr').count() > 0);
    await page.goto(base + 'app/proper-time.html');
    await page.locator('#seed').fill('20261209');
    await page.locator('#run').click();
    assert.match(await page.locator('#count').innerText(), /\d/);
    assert.equal(await page.locator('#error').isVisible(), false);
    checks.push('Signal Lab computes an exportable result and Eigenzeit Lab computes a fresh seeded experiment');
    for (const lang of ['', 'de/']) {
      await page.goto(base + lang);
      const sample = page.locator('.photonics-sample');
      await sample.locator('summary').click();
      assert.ok(await sample.locator('p').first().isVisible());
      await page.locator('.photonics-launch').click();
      await page.locator('[data-view="replay"]').click();
      await page.locator('#demo').click();
      await page.locator('#replayResult').waitFor();
      assert.equal(await page.locator('#kind').innerText(), 'SYNTHETISCH');
      const rows = await page.locator('#records tr').allTextContents();
      assert.equal(rows.length, 4);
      const totals = await page.locator('#records tr').evaluateAll(records =>
        records.reduce((sum, r) => [sum[0] + Number(r.cells[2].textContent),
                                    sum[1] + Number(r.cells[3].textContent)], [0, 0]));
      assert.deepEqual(totals, [16000, 8972]);
    }
    checks.push('Both homepages open the photonics notebook and reproduce the synthetic window counts');
    await page.goto(base);
    await page.locator('.gauge-launch').click();
    await page.getByRole('heading', {name:'Eichfeld-Labor', exact:true}).waitFor();
    assert.equal(await page.locator('#case option').count(),256);
    const displayed = await page.evaluate(() => {
      const select = document.getElementById('case');
      return Array.from(select.options, option => {
        select.value = option.value;
        select.dispatchEvent(new Event('change'));
        return document.getElementById('blind').textContent;
      });
    });
    const gaugeCsv = fs.readFileSync(path.join(root,'research/rax_cqg/eichfeld_u1_v0_1/data/scores.csv'),'utf8').trim().split(/\r?\n/);
    const gaugeColumns = gaugeCsv.shift().split(',');
    const estimateColumn = gaugeColumns.indexOf('estimate');
    assert.ok(estimateColumn >= 0);
    assert.equal(gaugeCsv.length,displayed.length);
    const gaugeNumber = new Intl.NumberFormat('de-DE',{minimumFractionDigits:4,maximumFractionDigits:4});
    gaugeCsv.forEach((line,i) => {
      const field = line.split(',')[estimateColumn];
      assert.equal(displayed[i],field === '' ? 'Enthaltung · zu wenige Wege' : 'Geschätztes J = '+gaugeNumber.format(Number(field)));
    });
    await page.locator('#regauge').click();
    assert.match(await page.locator('#flux').innerText(),/0,2000 rad$/);
    await page.locator('#reverse').click();
    assert.match(await page.locator('#flux').innerText(),/-0,2000 rad$/);
    await page.locator('#zero').click();
    assert.match(await page.locator('#flux').innerText(),/0,0000 rad$/);
    await page.locator('#case').selectOption('1');
    assert.match(await page.locator('#blind').innerText(),/Enthaltung/);
    await page.locator('#reveal').click();
    assert.match(await page.locator('#gold').innerText(),/Elektrisch.*Fehlschlag/);
    await page.setViewportSize({width:360,height:800});
    assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
    await page.screenshot({path:path.join(output,'u1-gauge-mobile-de.png'),fullPage:true});
    checks.push('U(1) gauge invariance, reversed paths, all 256 held-out predictions and abstentions, unblinding and mobile layout');
    await page.goto(base+'de/');
    assert.equal(await page.locator('.gauge-launch').getAttribute('href'),'../app/eichfeld/index.html');
    await page.setViewportSize({width:1440,height:1040});
    await page.goto(base);
    await page.locator('.dust-launch').click();
    await page.getByRole('button', {name:/^Order #00/}).waitFor();
    assert.equal(await page.locator('#rows button').count(),12);
    await page.getByRole('button', {name:/^Order #06/}).click();
    assert.equal(await page.locator('#smooth-value').innerText(),'0.932');
    assert.equal(await page.locator('#local-value').innerText(),'65.764');
    assert.match(await page.locator('#context').innerText(),/625,218.*29,706/);
    assert.match(await page.locator('#cohort').innerText(),/local 0\/12.*smoothed 1\/12/);
    await page.locator('#time').press('End');
    assert.match(await page.locator('#radii').innerText(),/0\.348.*0\.348/);
    await page.locator('#reset').click();
    assert.equal(await page.locator('#time').inputValue(),'47');
    await page.locator('#scale').selectOption('focus');
    assert.equal(await page.locator('#rows button[aria-pressed="true"]').count(),1);
    assert.equal(await page.locator('#smooth-value').innerText(),'0.932');
    await page.getByRole('link', {name:'Deutsch',exact:true}).click();
    await page.getByRole('button', {name:/^Ordnung #06/}).waitFor();
    assert.equal(await page.locator('#smooth-value').innerText(),'0,932');
    assert.equal(await page.locator('#rows button[aria-pressed="true"]').getAttribute('data-run'),'6');
    await page.setViewportSize({width:360,height:800});
    await page.screenshot({path:path.join(output,'dust-ball-mobile-de.png'),fullPage:true});
    assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
    await page.locator('#home').click();
    assert.equal(new URL(page.url()).pathname.endsWith('/de/index.html'),true);
    assert.equal(await page.locator('.dust-launch').getAttribute('href'),'../app/staubball/index.html?lang=de');
    checks.push('Dust lab pairs twelve orders, preserves the selected order across views and languages, and fits a 360px screen');
    await page.setViewportSize({width:1440,height:1040});
    await page.goto(base);
    await page.locator('.stability-launch').click();
    assert.equal(new URL(page.url()).pathname.endsWith('/app/causal-stability/index.html'),true);
    await page.locator('#gain-value').filter({hasText:'0,619'}).waitFor();
    assert.equal(await page.locator('[data-preset]').count(),4);
    await page.locator('[data-preset="cancel"]').click();
    await page.locator('#mismatch').focus();
    await page.keyboard.press('Home');
    assert.equal(await page.locator('#gain-value').innerText(),'0');
    assert.equal(await page.locator('#cancellation-value').innerText(),'100');
    assert.ok(Number((await page.locator('#resolvent-value').innerText()).replace(',','.'))>1);
    await page.getByRole('link',{name:'X6 Übersicht',exact:true}).click();
    assert.equal(new URL(page.url()).pathname.endsWith('/de/index.html'),true);
    assert.equal(await page.locator('#causal-stability h2').innerText(),'Causal Stability Lab');
    await page.goto(base);
    checks.push('Prominent lab entry loads modules under the project prefix; exact probe cancellation preserves internal amplification; return link reaches the German hub');
    await page.getByRole('link',{name:'Deutsch',exact:true}).click();
    assert.equal(await page.locator('html').getAttribute('lang'),'de');
    await page.getByRole('link',{name:'Ein erstes Experiment starten →',exact:true}).click();
    assert.equal(new URL(page.url()).hash,'#try');
    assert.equal(await page.locator('#try h2').innerText(),'2. Ein Browserexperiment ausprobieren');
    checks.push('Language navigation and the German guided route reach the correct content');
    await page.getByRole('link',{name:'Wiki',exact:true}).click();
    assert.equal(new URL(page.url()).pathname.endsWith('/wiki/de/index.html'),true);
    await page.locator('.wiki-chapters').getByRole('link',{name:'Signale und Filter verstehen',exact:true}).click();
    await page.getByRole('link',{name:'English',exact:true}).click();
    assert.equal(new URL(page.url()).pathname.endsWith('/wiki/en/signals.html'),true);
    assert.equal(await page.locator('h1').innerText(),'Understanding signals and filters');
    await page.screenshot({path:path.join(output,'wiki-desktop-en.png'),fullPage:true});
    checks.push('Wiki entry, chapter navigation and corresponding DE/EN article switch work');
    await page.goto(base+'modules/');
    const all=JSON.parse(fs.readFileSync(path.join(root,'MODULE_REGISTRY.json'))).modules;
    assert.equal(await page.locator('.module:visible').count(),all.length);
    await page.getByLabel('Module durchsuchen / Search modules').fill('lorentz');
    const expected=all.filter(m=>(m.name+' '+m.claim).toLocaleLowerCase().includes('lorentz')).length;
    assert.equal(await page.locator('.module:visible').count(),expected);
    await page.getByLabel('Quelle / Source').selectOption('BRANCH_ONLY');
    assert.equal(await page.locator('.module:visible').count(),all.filter(m=>m.source.availability==='BRANCH_ONLY'&&(m.name+' '+m.claim).toLocaleLowerCase().includes('lorentz')).length);
    await page.getByLabel('Module durchsuchen / Search modules').fill('no-such-module-987654');
    assert.equal(await page.locator('#empty').isVisible(),true);
    await page.getByRole('button',{name:'Zurücksetzen / Reset'}).click();
    assert.equal(await page.locator('.module:visible').count(),all.length);
    await page.getByLabel('Art / Kind').selectOption('DOSSIER');
    assert.equal(await page.locator('.module:visible').count(),all.filter(m=>m.kind==='DOSSIER').length);
    checks.push('Search, combined filters, kind filter, empty state and reset match the register');
    await page.getByRole('button',{name:'Zurücksetzen / Reset'}).click();
    await page.getByRole('link',{name:'NQK: Forschungsdossier',exact:true}).click();
    assert.equal(await page.locator('main').innerText().then(t=>t.includes('historische Tests 001–013 unbestätigt')),true);
    assert.equal(await page.locator('main pre').count(),0);
    checks.push('The NQK dossier retains missing-evidence limits and offers no invented execution command');
    const wiki=JSON.parse(fs.readFileSync(path.join(root,'docs/wiki/content.json')));
    const wikiUrls=wiki.articles.flatMap(a=>['de','en'].map(lang=>`wiki/${lang}/${a.id}.html`));
    for (const url of ['', 'de/', 'app/causal-stability/', 'research/rax_cqg/dust_collapse/p3_uhr_21_v0_1/colab/index.html', 'modules/', 'modules/lorentz-n6-residuals.html', 'wiki/', 'research/rax_cqg/dust_collapse/native_c_rang_y4gleichy5_v0_1/CST_DUST_Vollstaendiger_C_Rang.html', 'research/rax_cqg/dust_collapse/x6_scale_i1_vorbereich_v1_0/index.html', 'research/rax_cqg/dust_collapse/x6_scale_i1_vorbereich_v1_0/X6_SCALE_I1_Vorbereich.html', 'research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/index.html', 'research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/X6_SCALE_I1_Endverknuepfung.html', 'research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/index.html', 'research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/X6_SCALE_I1_Wachstumsregel.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/index.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/X6_SCALE_I1_Transfer.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_endentscheidung_v1_0/index.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_endentscheidung_v1_0/X6_SCALE_I1_Endentscheidung.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/index.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/X6_SCALE_I1_Erhaltungsbedingungen.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/index.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/X6_SCALE_I1_Kausale_Erhaltung.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_randdynamik_v1_0/index.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_randdynamik_v1_0/X6_SCALE_I1_Randdynamik.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_reaktionskanal_v1_0/index.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_reaktionskanal_v1_0/X6_SCALE_I1_Reaktionskanal.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_schnittbilanzen_v1_0/index.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_schnittbilanzen_v1_0/X6_SCALE_I1_13.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_gewicht_21_v1_0/index.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_gewicht_21_v1_0/X6_SCALE_I1_14.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/index.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/X6_SCALE_I1_15.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_reaktionen_6_7_v1_0/index.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_reaktionen_6_7_v1_0/X6_SCALE_I1_16.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_geschwister_4_5_6_v1_0/index.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_geschwister_4_5_6_v1_0/X6_SCALE_I1_17.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_wachstum_2_delta_v1_0/index.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_wachstum_2_delta_v1_0/X6_SCALE_I1_18.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/index.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/X6_SCALE_I1_19.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/index.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/X6_SCALE_I1_20.html#rechner',
      'research/rax_cqg/dust_collapse/x6_scale_i1_uebergabe_1_2_v1_0/index.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_uebergabe_1_2_v1_0/X6_SCALE_I1_23.html#rechner',
      'research/rax_cqg/dust_collapse/x6_scale_i1_traeger_0_1_v1_0/index.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_traeger_0_1_v1_0/X6_SCALE_I1_22.html#rechner',
      'research/rax_cqg/dust_collapse/x6_scale_i1_quelleninformation_0_3_v1_0/index.html',
      'research/rax_cqg/dust_collapse/x6_scale_i1_quelleninformation_0_3_v1_0/X6_SCALE_I1_21.html#rechner',
      ...[24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40].flatMap(step => {
        const folder = 'research/rax_cqg/dust_collapse/x6_scale_i1_' + step + '_v1_0/';
        return [folder + 'index.html', folder + 'X6_SCALE_I1_' + step + '.html#rechner'];
      }),
      ...wikiUrls]) {
      await page.setViewportSize({width:360,height:800});
      await page.goto(base+url);
      const overflow = await page.evaluate(()=>({width:innerWidth,scroll:document.documentElement.scrollWidth,elements:Array.from(document.querySelectorAll('main *')).filter(e=>e.getBoundingClientRect().right>innerWidth+1).slice(0,8).map(e=>({tag:e.tagName,cls:e.className,text:e.textContent.slice(0,90)}))}));
      if (overflow.scroll>overflow.width) await page.screenshot({path:path.join(output,'mobile-overflow.png'),fullPage:true});
      assert.equal(overflow.scroll<=overflow.width,true, 'mobile overflow: '+url+' '+JSON.stringify(overflow));
    }
    // A fresh renderer avoids retaining the long navigation history when capturing the entire hub.
    await page.close();
    const captures = await browser.newPage({viewport:{width:360,height:800}});
    captures.on('pageerror', e=>errors.push(e.message));
    captures.on('response', r=>{if(r.status()>=400)badResponses.push({url:r.url(),status:r.status()});});
    await captures.goto(base+'de/');
    await captures.screenshot({path:path.join(output,'overview-mobile-de.png'),fullPage:true});
    await captures.goto(base+'wiki/de/quick-start.html');
    await captures.screenshot({path:path.join(output,'wiki-mobile-de.png'),fullPage:true});
    await captures.close();
    checks.push('All wiki articles and representative hub pages fit a 360px mobile viewport');
    const nojs=await browser.newContext({javaScriptEnabled:false,viewport:{width:1280,height:900}});
    const crawler=await nojs.newPage();
    await crawler.goto(base+'modules/');
    assert.equal(await crawler.locator('.module').count(),all.length);
    assert.equal(await crawler.locator('#filters').isVisible(),false);
    for(const m of all)assert.equal(await crawler.getByRole('link',{name:m.name,exact:true}).count(),1);
    await crawler.getByRole('link',{name:all[0].name,exact:true}).click();
    assert.equal(await crawler.locator('main h2').count(),4);
    assert.equal((await crawler.locator('main').innerText()).includes(all[0].claim),true);
    checks.push('All module links and four-part detail pages remain usable with JavaScript disabled');
    await crawler.goto(base+'wiki/de/evidence.html');
    assert.equal(await crawler.locator('.wiki-chapters a').count(),wiki.articles.length);
    assert.equal((await crawler.locator('main').innerText()).includes('INSUFFICIENT_COMMON_SUPPORT'),true);
    await crawler.getByRole('link',{name:'English',exact:true}).click();
    assert.equal(new URL(crawler.url()).pathname.endsWith('/wiki/en/evidence.html'),true);
    assert.equal(await crawler.locator('h1').innerText(),'Understanding evidence');
    checks.push('Wiki evidence, chapter links and corresponding translations work without JavaScript');
    assert.deepEqual(errors,[]);
    assert.deepEqual(badResponses,[]);
    const result={status:'PASS',checks,playwright:require('playwright/package.json').version,chromium:browser.version(),page_errors:errors,bad_responses:badResponses,scope:'Hub navigation and selected browser accessibility checks; not a complete WCAG audit, search-index confirmation or scientific validation.'};
    fs.writeFileSync(path.join(output,'browser-report.json'),JSON.stringify(result,null,2)+'\n');
    console.log(JSON.stringify(result,null,2));
  } finally {
    if(browser)await browser.close();
    await new Promise(resolve=>server.close(resolve));
  }
}
main().catch(e=>{console.error(e);process.exitCode=1;});
