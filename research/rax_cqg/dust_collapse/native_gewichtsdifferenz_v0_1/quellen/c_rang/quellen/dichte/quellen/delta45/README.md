# CST-DUST: stationäre Differenzgleichung für δ45

**Der Anschlussauftrag der Faktorzeugen-Studie ist ausgeführt. Beide exakten
Restidentitäten, die unabhängige Gegenrechnung und der vollständige Vergleich
bestehen. Alle 32 δ45-Entscheidungen bleiben `UNDECIDED`; ihr Rangstatus bleibt
`OPEN`. P3 bleibt `HOLD`.**

Der vollständige [deutsche HTML-Bericht](CST_DUST_Stationaere_Differenzgleichung.html)
ist offline auf Tablet und Desktop lesbar. Er enthält die vollständigen
A-/R-Formeln, alle 32 Fälle, exakte rationale Endpunkte, die tatsächlichen
Erstlaufzeiten und direkte Beleglinks.

## Ergebnis und Reichweite

Aus den ursprünglichen G-Zeilen `flow_y4` und `flow_y5` werden S = F4 + F5
und H = F4 − F5 gebildet. Die eindeutige monische Division im Variablenplatz
y4 liefert für N25 und N26 exakt

```
H_N = A_N (y4 − y5) + R_N,
R_N unabhängig von y4,
R_N = H_N|y4=y5.
```

Die Hauptrechnung verwendet die festgelegte Monomregel, die unabhängige
Fraction-Implementierung eine eigene sparse Langdivision. Sechs vollständige
Koeffizientenidentitätsprüfungen erhalten auch F4 = (S+H)/2 und F5 = (S−H)/2.
Es wird keine Austausch-Symmetrie des Modells vorausgesetzt.

A besitzt sechs beziehungsweise sieben Terme; die Reste besitzen jeweils
acht nichtverschwindende Terme. Auf allen 32 vollständigen Archivboxen ist
die A-Untergrenze strikt positiv. Alle R-Intervalle enthalten null strikt
im Innern; keines ist [0,0]. Damit greift keine der registrierten Regeln für
δ45 = 0 oder δ45 ≠ 0 auf der stationären Lösungsmenge.

R ≢ 0 als formales Polynom beweist keinen dort nichtverschwindenden
Restwert. Die neuen A/R-Intervalle sind gültige Einschliessungen;
exakte Ganzboxbilder werden nicht behauptet. Ein verschwindender einzelner
Minor würde auch keinen Abfall des Gesamtrangs beweisen.

## Unveränderte Auswahl und Quellen

Genau N25/N26 × heavy/light × m=20,…,27; ursprüngliche `final_state`-Boxen,
gehaltene Daten, Slotabbildungen und Nullgewichte w15, w17, w20, w22.
Die aktiven Variablenlisten enthalten 46 beziehungsweise 48 Namen.
Die ausgewählten G-Zeilen sind 12/13 für N25 und 13/14 für N26,
jeweils zusätzlich an den Labels geprüft. Alle Polynome sind pbar-frei.

Die 310 Dateien der unveränderten Vorstudie liegen unter `quellen/faktorzeugen/`.
Quelle ist der auf main zusammengeführte
[PR #470](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/470),
Commit [def792efef5c3beec985bde72b56cfb244fdf294](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/def792efef5c3beec985bde72b56cfb244fdf294).
Eine Veröffentlichung dieses neuen Pakets wird dadurch nicht vorweggenommen.

## Nachweise

| Umfang | Ergebnis |
| --- | ---: |
| Verglichene Koeffizientenzellen | 194 |
| A/R-Polynomintervallbewertungen je Implementierung | 64 |
| Monomdatensätze je Implementierung | 464 |
| Gespeicherte Variablenpotenzschritte | 720 |
| Vergleichene Intervallfelder / Endpunktvorkommen | 4336 / 8672 |
| Abweichungen | 0 |
| Wissenschaftlicher Status | 32 UNDECIDED; 32 OPEN |

Die Feldzähler enthalten Wiederholungen in den Rechenspuren und sind keine
zusätzlichen wissenschaftlichen Fälle. Das Plansiegel bindet 334 Dateien
vor der ersten Konstruktion. Beide Symbolergebnisse und beide
Intervallergebnisse werden jeweils vor ihrem Vergleich versiegelt;
die vollständigen Identitäten sind vor der ersten neuen Boxbewertung gebunden.

Tatsächliche Erstlaufbelege liegen unter `Erstlaeufe/`, getrennt von den
deterministischen Ergebnisregistern. Alle sechs Prozesse endeten mit
Exitcode 0. Interne Zeitstempel sind keine externe Präregistrierung;
die interne Gegenimplementation ist keine externe Replikation oder
formale Beweisassistenz.

Das Ressourcenbudget beträgt 240 Sekunden je Ordnung und 200000 Monome
je explizitem Ergebnis-Dictionary. Die Hauptrechnung beobachtet höchstens
26 beziehungsweise 29 Einträge. Dies ist kein allocatorweiter Speicherbeweis.
Es gab keine neuen Wurzeln, Teilboxen, Kontraktionen, Parameterpunkte,
Quotientenintervalle, Restfaktorisierungen oder Minoren.

## Reproduktion

Die Umgebung und Abhängigkeiten stehen in [Laufumgebung.json](Laufumgebung.json).
Nach Entpacken im Studienverzeichnis:

```bash
python -B alles_pruefen.py
```

Der lesende Prüfer führt zwölf Stufen aus: Quellenprüfung, vollständige
Vorstudie, drei synthetische Kontrollgruppen, beide Symbolreplays,
Koeffizientenvergleich, beide Intervallreplays, Vollvergleich mit
Schlussregeln sowie deterministische Berichtserzeugung mit Linkprüfung.
Dateimitgliedschaft, Inhalt, Änderungszeiten und Modi müssen unverändert
bleiben. Assertions müssen aktiv sein; `python -O` ist nicht unterstützt.

Dieser Bericht behauptet noch keinen Erfolg der abschliessenden
Gesamtreplays. Deren tatsächliche Ausführung am Original und an einer
frisch aus dem finalen ZIP extrahierten Kopie wird separat mit echten
Prozessrecords und vollständigen Snapshots belegt.

Ein fertig versiegeltes Paket lässt sich deterministisch archivieren:

```bash
python -B paket_bauen.py --output ../CST_DUST_Stationaere_Differenzgleichung_Reproduktion.zip
```

Das Ziel muss neu sein und ausserhalb des Studienverzeichnisses liegen.
Der Archivbau ist kein wissenschaftlicher Replay. Der Bericht allein
kann schreibfrei reproduziert werden:

```bash
python -B bericht_bauen.py --check
```

## Direkte Belege

- [Prüfplan](Pruefplan.md) und [Plansiegel](Planversiegelung.json).
- [Hauptsymbolik](Symbolregister.json), [unabhängige Symbolik](audit_unabhaengig/Symbolregister.json) und [Vollvergleich](Symbolvergleich.json).
- [Hauptintervalle](Intervallregister.json), [unabhängige Intervalle](audit_unabhaengig/Intervallregister.json) und [Schlussregister](Integrationsregister.json).
- [Theorieherleitung](audit_theorie/HERLEITUNG.md), [Ausführungsaudit](audit_paket/AUSFUEHRUNGSAUDIT.md) und [unabhängiger Ergebnis-Nachaudit](audit_unabhaengig/NACHAUDIT.md).

## Anschluss und physikalischer Status

Der [nächste Vertrag](Anschlussvertrag.md) untersucht die ursprünglichen
G-Zeilen `density_w4` und `density_w5`, Indizes 0/1 in beiden Ordnungen,
auf denselben 32 Fällen. Er ist `NEXT_CONTRACT_NOT_RUN`.
Keine seiner zusätzlichen Konstruktionen oder Bewertungen gehört zu diesem Abschluss.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.** Physikalischer
Randimpuls, Materietransfer und retardierte Dynamik bleiben NOT_DERIVED.
Gemeinsame vollständige physikalische Anfangspräparation und gemeinsame
N25-/N26-Bildüberlappung bleiben NOT_PROVED.
