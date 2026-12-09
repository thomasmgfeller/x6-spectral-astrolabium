# CST-DUST: Dichtegleichungen und stationäre Gleichheit

**Die ursprünglichen Dichtegleichungen erzwingen y4=y5 auf allen 32
übernommenen stationären Lösungsmengen. Der bisherige feste Minor ist dort
null; der Rang der vollständigen Matrix bleibt OPEN. P3 bleibt HOLD.**

Der vollständige [deutsche HTML-Bericht](CST_DUST_Dichtegleichungen_und_Stationaere_Gleichheit.html)
ist offline auf Tablet und Desktop lesbar und enthält die Identität,
alle 32 exakten K/E-Einschliessungen, Quellen, Siegel und Erstlaufbelege.

## Exaktes Ergebnis

Aus den ursprünglichen G-Zeilen `density_w4` und `density_w5`, Indizes 0/1
in beiden Ordnungen, entstehen Sρ=D4+D5 und Hρ=D4−D5. Die vorgeschriebene
monische Division und die unabhängige Langdivision beweisen exakt:

```
Hrho_N = K_N (y4-y5) + E_N,
K_25 = K_26 = 16 y0 - 32 y1 + 18 y2 - 2 y3,
E_25 = E_26 = 0 als Polynome.
```

Alle 32 K-Intervalle sind strikt negativ. Alle E-Intervalle sind [0,0]
mit leerer Spur und zählen als vorgeschriebene Bewertungen. Stationär
gilt Hρ=0; deshalb folgt δ45=0 in allen Fällen. Aus der alten, auf
derselben stationären Menge geltenden Flow-Identität H=Aδ45+R=0 folgt
logisch auch R=0. Das alte R bleibt als formales Achtterm-Polynom
nichtverschwindend, und seine ursprünglichen Intervalle bleiben unverändert.

Ein stationärer Nullminor beweist keinen Gesamtrangabfall. Die vollständige
C-Matrix und Dq u erhalten hier keinen exakten Rang. Eine Gleichheit
w4=w5 wurde nicht untersucht. Modelluhren werden nicht als physikalische
Eigenzeiten kalibriert. Die K/E-Intervalle bleiben Einschliessungen;
ein zusätzlicher Nachweis ihrer exakten Ganzboxbilder ist nicht vorgesehen.

## Unveränderte Quellen und Auswahl

Genau N25/N26 × heavy/light × m=20,…,27; vollständige ursprüngliche
`final_state`-Boxen, Heldaten, Slots und Nullgewichte w15,w17,w20,w22.
Beide Quellzeilen besitzen neun Terme; die vollen aktiven Listen enthalten
46 beziehungsweise 48 Variablen. Alle beteiligten Polynome sind pbar-frei.

Die vollständigen 369 Dateien der Vorstudie liegen unter `quellen/delta45/`.
Quelle ist der auf main zusammengeführte
[PR #471](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/471),
Commit [bf51cabad93f304cd58778ef061b40206838c30c](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/bf51cabad93f304cd58778ef061b40206838c30c).
Die Veröffentlichung der neuen Studie ist gesondert zu belegen.

## Gegenrechnung und Ausführungsstatus

| Umfang | Ergebnis |
| --- | ---: |
| Verglichene nichtverschwindende Polynomkoeffizientenzellen | 86 |
| Unabhängige Identitätszell-Vorkommen | 94 |
| K/E-Polynomintervallbewertungen je Implementierung | 64 |
| Monomdatensätze / Potenzschritte je Implementierung | 128 / 128 |
| Vergleichene Intervallfelder / Endpunktvorkommen | 960 / 1920 |
| Abweichungen | 0 |
| Stationäre Delta-Nullschlüsse / feste Minor-Nullschlüsse | 32 / 32 |
| Gesamtrangstatus | 32 OPEN |

Die Zähler enthalten Rechenspuren und bezeichnen keine zusätzlichen Fälle.
Das Plansiegel bindet 395 Dateien vor der ersten wissenschaftlichen
Konstruktion. Vier gestufte Siegel und sechs tatsächliche Erstprozesse
sind geprüft. Haupt- und Gegenarithmetik beobachten jeweils maximal
13 Monome pro explizitem Ergebnis-Dictionary bei Budget 200000 und
240 Sekunden je Ordnung; dies ist kein allocatorweiter Speicherbeweis.
Die Gegenimplementation verwendet eigene Standardbibliotheksarithmetik.
Interne Zeitstempel sind keine externe Präregistrierung; externe
Replikation, Review oder formale Beweisassistenz werden nicht behauptet.

Die [interne Validierungsreferenz](Validierung.json) ist eine deterministische
Zusammenfassung gespeicherter Phasen, **kein tatsächlicher finaler
Ausführungsnachweis**. Die beiden abschliessenden Gesamtreplays sind zum
Zeitpunkt dieser Referenzerstellung noch nicht ausgeführt. Ihre spätere
Beobachtung am Originalpaket und an einer frisch aus dem finalen ZIP
extrahierten Kopie wird nach dem Einfrieren separat dokumentiert.

## Reproduktion

Die [neue Laufumgebung](Laufumgebung.json) dokumentiert Python 3.12.16
und die Fraction-Rechnung mit Standardbibliotheken. Der vollständige
Replay benötigt ausserdem die Abhängigkeiten der Vorstudien: SymPy 1.14.0
und mpmath 1.3.0 stehen in der
[übernommenen Laufumgebung](quellen/delta45/Laufumgebung.json).
Beide Nachweise bleiben unverändert. Im entpackten Studienverzeichnis:

```bash
python -B alles_pruefen.py
```

Der lesende Prüfer umfasst zwölf Stufen einschliesslich vollständiger
Vorstudie, synthetischer Kontrollen, beider Symbol- und Intervallreplays,
Vollvergleiche, Schlussregeln und deterministischer Berichtsreproduktion.
Mitgliedschaft, Bytes, Änderungszeiten und Dateimodi müssen unverändert
bleiben. Assertions müssen aktiv sein; `python -O` ist nicht unterstützt.

```bash
python -B bericht_bauen.py --check
python -B paket_bauen.py --output ../CST_DUST_Dichtegleichungen_Reproduktion.zip
```

Das Archivziel muss neu und ausserhalb des Studienverzeichnisses sein.
Der Archivbau ersetzt keinen tatsächlichen Gesamtreplay. Der Berichtsprüfer
vergleicht HTML, README und interne Referenz bytegenau und prüft lokale
Links, ohne neue wissenschaftliche Konstruktion oder Boxbewertung.

## Direkte Belege und Anschluss

- [Prüfplan](Pruefplan.md) und [Plansiegel](Planversiegelung.json).
- [Hauptsymbolik](Symbolregister.json), [unabhängige Symbolik](audit_unabhaengig/Symbolregister.json), [Koeffizientenvergleich](Symbolvergleich.json).
- [Hauptintervalle](Intervallregister.json), [unabhängige Intervalle](audit_unabhaengig/Intervallregister.json), [Integrationsregister](Integrationsregister.json).
- [Theorieherleitung](audit_theorie/HERLEITUNG.md), [Ergebnis-Nachaudit](audit_unabhaengig/NACHAUDIT.md), [Phasenabschlussaudit](audit_quellen/Phasenabschluss.md).

Der [nächste feste Vertrag](Anschlussvertrag.md) betrifft direkt die
vollständige ursprüngliche C-Matrix unter der bereits bewiesenen
stationären Relation y4=y5. Er steht auf NEXT_CONTRACT_NOT_RUN;
eine Gleichheit der Gewichte wird nicht vorweggenommen.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.** Physikalischer
Randimpuls, Materietransfer und retardierte Dynamik bleiben NOT_DERIVED;
gemeinsame vollständige physikalische Anfangspräparation und gemeinsame
N25-/N26-Bildüberlappung bleiben NOT_PROVED.
