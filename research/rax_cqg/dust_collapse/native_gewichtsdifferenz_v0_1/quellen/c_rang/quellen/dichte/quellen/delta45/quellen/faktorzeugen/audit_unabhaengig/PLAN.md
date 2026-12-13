# Plan der getrennten Fraction-Gegenrechnung

Diese Implementierung wird vor den neuen wissenschaftlichen Faktorisierungen
und vor jeder Faktorintervallbewertung mit dem gemeinsamen Ausführungsplan
gehasht. Sie importiert weder SymPy noch die Hauptimplementierung. Sie führt
selbst keine Faktorisierung und keine Auswahl neuer Minoren aus. Die beiden
Faktorisierungen der Hauptrechnung sind nach ihrem vollständigen Export
Eingaben eines eigenständigen exakten Produktbeweises.

## 1. Unveränderte Quellen

Der Quellenstand ist PR #469, Merge
`199cfd6da49e71d0f7cda11a4b8ad1e5b3cda8cf`. Alle 252 aufgenommenen
Dateien werden gegen ihre vollständige Manifestmitgliedschaft und die 251
alten Manifesthashes geprüft. Der alte Anschlussvertrag, das vollständige
Abhängigkeitsregister, das Eingabenregister, das alte Intervallregister und
beide einzelnen Zeugen haben zusätzlich feste Quellhashes im Code.

Wissenschaftliche Fälle und Auswahl bleiben unverändert. Produktprüfung
und Intervallprüfung lesen während ihrer Erstberechnung keine fertig
berechneten Haupt-Intervallergebnisse.

## 2. Produktbeweis

`produkt_pruefen.py` verwendet ausschliesslich selbst implementierte dünn
besetzte Polynome mit `Fraction`-Koeffizienten und vollständigen
Exponentenvektoren. Variablenfolge:

```text
(W,y10,y11,y12,y14,y4,y5,y6,y7,y8,y9).
```

Für jeden ausgegebenen Rohfaktor werden Nenner-KGV, positiver Inhalts-GGT
und das Vorzeichen des lexikographisch führenden Koeffizienten unabhängig
berechnet. Die Rekonstruktion der rationalen Gesamtzahl gamma berücksichtigt
sämtliche Normalisierungsskalare mit ihrer ursprünglichen Vielfachheit.
Gleiche primitive Faktoren werden zusammengefasst. Terme sind aufsteigend
nach vollem Exponentenvektor geordnet; Faktoren nach ihrer numerischen Folge
`((Exponentenvektor,ganzzahliger Koeffizient),...)`. Rohfaktorindizes beginnen
bei null, kanonische Faktor-IDs bei `f1`.

Die direkte Polynommultiplikation beginnt mit gamma und multipliziert jeden
Faktor so oft wie vorgeschrieben. Jeder Produktzwischenstand und jede
Koeffizientenzelle werden gespeichert. Kein explizites Zwischenpolynom darf
mehr als 200000 Monome besitzen. Die gesamte Expansion wird unabhängig von
der alten dünn besetzten Serialisierungsreihenfolge exakt mit jedem
Koeffizienten des unveränderten Originalzeugen verglichen.

Der Prüfer beweist die Produktidentität und die kanonische Normierung. Er
behauptet keine eigene algorithmische Irreduzibilitätsprüfung. Diese
Unterscheidung wird im Produktregister ausdrücklich erhalten.

Der erste erfolgreiche Produktlauf schreibt `Produktregister.json` und
anschliessend `PRODUKT_ERSTVERSIEGELUNG.json` mit tatsächlichen UTC-Zeiten,
Code-, Plan-, Faktor- und Ergebnishashes. Er muss vor dem gemeinsamen
Faktorintervallsiegel stattfinden. Kein Ausgabeartefakt wird überschrieben.

## 3. Gesonderte Intervallrechnung

`intervalle_pruefen.py` beginnt erst nach erfolgreicher Prüfung von
`Faktorversiegelung.json`. Dieses Siegel muss die drei unabhängigen
Codedateien, das Faktorenregister, den unabhängigen Produktbeleg und das
ursprüngliche Eingabenregister umfassen. Der erklärte Zähler neuer
Faktorbewertungen muss zum Siegelzeitpunkt null sein.

Vor der ersten Bewertung werden alle 32 kompletten `final_state`-Objekte
gegen ihre kompakten Originalhashes, ihre ursprünglichen Kovektorquellen und
die gespeicherten Antwort-Quellhashes geprüft. Die Variablenslots werden
selbst aus N rekonstruiert, einschliesslich tau/W am letzten Platz. y7 bleibt
ein eigener Platz. Alle 576 gehaltenen Intervallpaare und 128 festen
Nullgewichte bleiben unverändert; pbar-Intervalle werden nicht erzeugt.

Die Reihenfolge lautet N25, N26, jeweils heavy, light, jeweils m=20,...,27.
Jeder primitive Faktor wird genau einmal pro Fall als aufsteigende
lexikographische Monomsumme bewertet. Eigene rationale Intervalladdition,
Vier-Endpunkt-Multiplikation und ganzzahlige Potenzen verwenden ausschliesslich
exakte `Fraction`-Arithmetik. Bei einer geraden Potenz eines nullhaltigen
Intervalls ist die Untergrenze null. Anschliessend werden Vielfachheiten
durch exakte Intervallpotenzen und die Faktoren durch die vorher fixierte
Produktreihenfolge berücksichtigt.

Alle Variablenpotenzen, Monomprodukte, Teilsummen, Faktorintervalle,
Vielfachheitspotenzen und Produktzwischenstände werden gespeichert. Die alten
expandierten Endintervalle werden nur aus ihrer gepinnten Quelle übernommen
und separat aufbewahrt. Es gibt keine Intervallschnitte, Teilboxen,
Umgruppierungen, neuen Wurzeln, alternativen Minoren oder Punktmitten.

Statusregeln:

- Nullfreies Produktintervall: `CERTIFIED_RANK_6` unter der übernommenen
  Regularität der gemischten Karte und der oberen Ranggrenze sechs.
- Exakt `[0,0]`: `FIXED_WITNESS_IDENTICALLY_ZERO_ON_BOX`; Gesamtrang `OPEN`.
- Sonst nullhaltig: Zeugenstatus und Gesamtrang `OPEN`.
- Ein gebrochenes Siegel, unvollständige Eingaben oder eine fehlende Identität
  beendet den Prüfer ohne Ersatzresultat. Solche Fälle sind nicht zertifiziert.

Das unabhängige Intervallregister und sein tatsächliches UTC-Erstsiegel
entstehen vor dem Vergleich mit der Hauptrechnung. Die unabhängige
Reproduktion wiederholt die selben 32 Fälle und bildet keine neue Auswahl.

## 4. Lesender Replay und Anspruchsgrenze

Der Standardmodus und `--check` schreiben keine Dateien. `--write` ist nur
für die erstmalige Assemblierung vor dem Paketmanifest zugelassen und
verweigert das Überschreiben vorhandener Ergebnisse. Python-Bytecode ist
deaktiviert. Vollständige Paket-Replays prüfen zusätzlich Dateimenge, Bytes
und Änderungszeiten.

Dies ist eine getrennte interne Implementierung mit denselben unveränderten
Rohdaten und vereinbarten Austauschformaten; keine externe Replikation und
keine Beweisassistenz. Ausführungs-PASS und wissenschaftlicher Rangstatus
werden getrennt. P3 bleibt HOLD; acht Pilotradien und 60 Prüfpunkte bleiben
NOT_RUN. Ein verschwindender fester Zeuge beweist keinen Rangabfall der
gesamten Matrix und erlaubt in diesem Auftrag keinen Wechsel des Minors.
