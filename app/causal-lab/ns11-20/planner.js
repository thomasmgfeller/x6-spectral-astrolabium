// SPDX-License-Identifier: Apache-2.0
// NS16–NS18. Finite signatures and minimax selection of offline comparisons.
(function (root) {
  'use strict';

  function build(kind) {
    const impulse = kind === 'impulse';
    const change = impulse ? 'ein passender Impuls' : 'eine passende anhaltende Lageänderung';
    const scope = 'Ein einzelner Effekt in einem idealisierten Messaufbau. Nur verlässliche, zeitlich abgeglichene Vergleiche als Ja oder Nein werten. Fehlende oder zweifelhafte Daten als nicht auswertbar markieren. Andere Ursachen bleiben möglich.';
    const tests = [
      {
        id: 'raw', title: 'Rohspur', cost: 1,
        question: 'Ist bereits in der ursprünglichen Rohspur ' + change + ' zu sehen?',
        hint: 'Die archivierten Primärwerte vor der digitalen Verarbeitung zugrunde legen. Vergleichsfenster und Schwelle vorab festlegen.'
      },
      {
        id: 'twin', title: 'Zweiter Sensor', cost: 2,
        question: 'Ist in der Rohspur des zweiten Sensors ' + change + ' zu sehen?',
        hint: 'Gleicher Messort, getrennte Sensoren, Leitungen und Vorverstärker, gemeinsamer Wandler. Empfindlichkeit und Verzögerung berücksichtigen.'
      },
      {
        id: 'source', title: 'Quellenmonitor', cost: 3,
        question: 'Zeigt der unabhängig aufgezeichnete Quellenmonitor die passende Änderung?',
        hint: 'Eine vorhandene Messung vor dem lokalen Messort verwenden. Laufzeit, Vorzeichen und eine ausreichende Nachweisgrenze müssen bekannt sein.'
      },
      {
        id: 'blank', title: 'Referenzkanal', cost: 2,
        question: 'Zeigt auch der Eingang mit konstantem Referenzsignal die passende Änderung?',
        hint: 'Zeitgleiche Rohdaten der stabilen Referenz am selben Wandler prüfen. Ein unbeschalteter Eingang eignet sich dafür nicht.'
      },
      {
        id: 'replay', title: 'Offline-Vergleich', cost: 3,
        question: 'Erzeugt nur die damalige Auswertung den Effekt auch mit unauffälligen Kontrolldaten?',
        hint: 'Dieselben geprüften Kontrolldaten offline mit der damaligen und einer unabhängigen korrekten Auswertung vergleichen. Zeitstempel und Anfangszustand beibehalten. Bei unvollständiger Rekonstruktion bleibt das Ergebnis unbrauchbar.'
      }
    ];
    const hypotheses = [
      {
        id: 'source', pattern: '11100',
        title: impulse ? 'Impuls an der Quelle' : 'Änderung des Quellenpegels',
        hint: 'Das Signal gelangt vom überwachten Ursprung zu beiden Sensoren.'
      },
      {
        id: 'local', pattern: '11000',
        title: impulse ? 'Lokaler Stoss am Messort' : 'Lokale Änderung am Messort',
        hint: 'Beide Sensoren sehen eine gemeinsame physische Änderung hinter dem Quellenmonitor.'
      },
      {
        id: 'sensor', pattern: '10000',
        title: impulse ? 'Impuls im Primärsensor' : 'Drift des Primärsensors',
        hint: 'Nur die Primärspur ändert sich. Die vorhandenen Vergleiche grenzen den Sensor gegenüber seiner Leitung nicht ab.'
      },
      {
        id: 'cable', pattern: '10000',
        title: impulse ? 'Einstreuung in die Primärleitung' : 'Offset im primären Signalweg',
        hint: 'Die Abweichung entsteht auf dem Weg vom Sensor zum Wandler. Ein bereits vorhandener Abgriff vor der Leitung könnte diese Hypothese weiter prüfen.'
      },
      {
        id: 'converter', pattern: '11010',
        title: impulse ? 'Gemeinsamer Wandlerimpuls' : 'Gemeinsame Wandlerdrift',
        hint: 'Ein gemeinsamer additiver Fehler betrifft beide Messkanäle und den Referenzeingang.'
      },
      {
        id: 'processing', pattern: '00001',
        title: impulse ? 'Reproduzierbarer Rechenimpuls' : 'Reproduzierbarer Versatz der Auswertung',
        hint: 'Die ursprüngliche Software erzeugt den Effekt am selben Zeitpunkt auch bei passenden Kontrolldaten.'
      },
      {
        id: 'export', pattern: '00000',
        title: impulse ? 'Einmaliger Übertragungsfehler' : 'Versatz in der exportierten Datei',
        hint: 'Ein nachträglicher Fehler im ausgewerteten Datenprodukt ist mit unauffälligen Rohspuren und unauffälligem Vergleich vereinbar.'
      }
    ];
    return Object.freeze({
      tests: Object.freeze(tests.map(t => Object.freeze(t))),
      hypotheses: Object.freeze(hypotheses.map(h => Object.freeze(h))),
      scope
    });
  }

  const catalogs = { impulse: build('impulse'), level: build('level') };
  function catalog(kind) {
    if (kind !== 'impulse' && kind !== 'level') throw new TypeError('Impuls oder Lageänderung angeben.');
    return catalogs[kind];
  }

  function inputs(answers, tests) {
    if (!answers || typeof answers !== 'object' || Array.isArray(answers) ||
        ![Object.prototype, null].includes(Object.getPrototypeOf(answers))) {
      throw new TypeError('Die Prüfangaben müssen ein Objekt sein.');
    }
    const values = new Array(tests.length).fill(null);
    for (const key of Reflect.ownKeys(answers)) {
      const i = tests.findIndex(t => t.id === key);
      if (i < 0) throw new TypeError('Unbekannter Vergleich.');
      const val = Object.getOwnPropertyDescriptor(answers, key).value;
      if (!['0', '1', '?'].includes(val)) throw new TypeError('Erlaubte Antworten sind 1, 0 und ?.');
      values[i] = val;
    }
    return values;
  }

  const ids = rows => rows.map(h => h.id);
  function consistent(rows, observations, values) {
    return rows.filter(h => observations.every(i => h.pattern[i] === values[i]));
  }

  function conflict(rows, observations, values, tests) {
    let shortest = observations;
    for (let mask = 1; mask < 2 ** observations.length; mask++) {
      const set = observations.filter((i, j) => mask & (1 << j));
      if (set.length < shortest.length && !consistent(rows, set, values).length) shortest = set;
    }
    return shortest.map(i => tests[i].id);
  }

  // The objective is worst-case cost until all remaining signatures agree on
  // the available columns. Unknown future outcomes trigger fresh planning.
  function plan(rows, todo, tests) {
    let best = null;
    for (const i of todo) {
      const yes = rows.filter(h => h.pattern[i] === '1');
      const no = rows.filter(h => h.pattern[i] === '0');
      if (!yes.length || !no.length) continue;
      const rest = todo.filter(j => j !== i);
      const left = plan(yes, rest, tests), right = plan(no, rest, tests);
      const cost = tests[i].cost + Math.max(left.cost, right.cost);
      const depth = 1 + Math.max(left.depth, right.depth);
      if (best === null || cost < best.cost || (cost === best.cost && depth < best.depth)) {
        best = { cost, depth, next: tests[i].id, branches: { yes: ids(yes), no: ids(no) } };
      }
    }
    return best || { cost: 0, depth: 0, next: null, branches: null };
  }

  function solve(kind, answers = {}) {
    const { hypotheses, tests } = catalog(kind);
    const values = inputs(answers, tests);
    const all = tests.map((t, i) => i);
    const observed = all.filter(i => ['0', '1'].includes(values[i]));
    const compatible = consistent(hypotheses, observed, values);
    const proposed = plan(compatible, all.filter(i => values[i] === null), tests);
    let status, message;
    if (!compatible.length) {
      status = 'conflict';
      message = 'Keine Modellhypothese passt. Messbedingungen, Antworten, mögliche Mehrfachfehler und weitere Ursachen prüfen.';
    } else if (compatible.length === 1) {
      status = 'single';
      message = 'Eine Modellhypothese bleibt übrig. Die tatsächliche Ursache ist damit nicht bewiesen.';
    } else if (proposed.next) {
      status = 'open';
      message = 'Der nächste Vergleich trennt Modellhypothesen. Der berechnete Aufwand setzt verlässliche Antworten voraus.';
    } else if (compatible.every(h => h.pattern === compatible[0].pattern)) {
      status = 'tied';
      message = 'Sensor und Signalweg ergeben dasselbe Muster. Für eine Trennung wäre eine zusätzliche unabhängige Beobachtung nötig.';
    } else {
      status = 'blocked';
      message = 'Die noch verfügbaren Vergleiche trennen diese Möglichkeiten nicht. Mindestens ein nicht auswertbarer Vergleich wäre nötig.';
    }
    return { status, candidates: ids(compatible), ...proposed,
      conflict: compatible.length ? [] : conflict(hypotheses, observed, values, tests), message };
  }

  const api = Object.freeze({ catalog, solve });
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.X6Plan = api;
})(globalThis);
