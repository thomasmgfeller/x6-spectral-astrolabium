// SPDX-License-Identifier: Apache-2.0
'use strict';
const assert=require('node:assert/strict'),lang=require('./language');
for(const [i,list] of lang.examples.entries())for(const phrase of list){
  const parsed=lang.parse('AB '+phrase);
  assert.equal(parsed.state,'10?'[i]+'?????');
}
for(const text of ['A-B ja. B-A nein.','AB ja. Kessel heiss.', 'AB vielleicht.', 'AB ja, CD ja.', 'AB ja. Wenn BD fehlt.', 'A–A ja', 'AB ja?','', 'A–B ist vielleicht vorhanden','B–D oder B–C ist vorhanden','AB fehlt. AB unbekannt'])assert.throws(()=>lang.parse(text));
assert.equal(lang.parse('A und B sind verbunden. B–C ist vorhanden. B–D ist unbekannt.').state,'1??1??');
assert.equal(lang.parse('A–B fehlt; B–C fehlt; A–C fehlt').state,'00?0??');
assert.equal(lang.parse('C–D ist vorhanden; B–A nein; AC fehlt').state,'00???1');
console.log('PASS Kontrollsprache');
