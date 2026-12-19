# X6-SCALE · Kompensation bei einer neuen Geburt

19. Dezember 2026 · Interne Modellprüfung · Variante A · Fassung 1.0

Bei einer gewöhnlichen positiven Geburt unter [der Fortsetzungshypothese aus #580](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/580) lässt sich das alte stationäre Problem mit freien neuen Feldern nicht unverändert fortsetzen. Ein gemeinsamer Ausgleich mit 20 festgehaltenen neuen Uhren ist in einer der 52 geprüften Boxen möglich. Dort fällt die globale Eindeutigkeit der S2-Sonde weg. Eine autonome kausale Auswahl ist damit nicht belegt.

## Lesen und prüfen

Die HTML-Datei ist für das Tablet und enthält die Formeln als MathML. Der PDF-Bericht und die Satzquellen sind ebenfalls enthalten. Das gesamte Archiv entpacken und im Verzeichnis X6_SCALE_Kompensation ausführen.

~~~sh
python3 -IBS verify.py
~~~

Getestet mit Python 3.12.16, Standardbibliothek, ohne Netzwerk. Die Prüfung braucht Schreibzugriff auf einen temporären Ordner. Sie ändert die entpackten Belege nicht. Optimierung mit -O oder -OO ist ausgeschlossen, weil sie Prüfaussagen deaktivieren würde.

Der normale Lauf prüft die SHA-256-Verzeichnisse, entpackt die gebundenen Archive, führt den Kernlauf von #580 einschliesslich #579 und #578 durch, berechnet die 22 S1-Einschlüsse separat neu und vergleicht die sieben neuen Ergebnisdateien byteweise. Meldungen über ausgelassene Zusatzprogramme aus #580 beziehen sich auf die optionalen Softwarevergleiche. Sie sind keine Voraussetzung der vorliegenden Beweise. Der kürzere Aufruf mit dem Zusatz --kurz überspringt den Rechenlauf der Vorstudien und setzt dann deren A7-Einschlüsse voraus. Er wiederholt die 22 S1-Prüfungen und alle neuen Rechnungen.

Die alten Zustände sind ausgewählte Lösungen. Sie sind keine Zufallsstichprobe. Der bei negativer Komponente w6 verworfene Ast 26_8.45_4_+1 bleibt als Negativkontrolle im alten Paket enthalten. Der aktuelle Vergleich umfasst 30 zulässige A7-Boxen und 22 ältere S1-Boxen, mit möglichen Übereinstimmungen lokaler Daten. Ein nicht gefundener Ast wird dadurch nicht ausgeschlossen.

## Nachweise

| Frage | Beweis | Ausführbare Kontrolle und Daten unter daten/ |
|:--|:--|:--|
| Eine oder zwei positive Geburten | Zwei_Orte.md | doppel.py und erweiterung.py, Einzel_und_Paare.json |
| Beliebig grosse Blöcke mit gemeinsamer alter Vergangenheit | Virial.md und Block.md | block.py, Bloecke.json |
| Weitere notwendige Bedingungen und Grenzen | Randbilanz.md | Analytischer Anhang mit Beweisen, kein formaler Beweisassistent |
| Parallel angefügte Randorte und die Rolle 22 | Parallel.md | klassifikation.py, kompensation.py und rollen.py, Klassifikation.json, Randloesung.json, Rollen.json |
| Zusätzlicher direkter Nachfolger von 18 | Familie.md | erweiterung.py, Nachfolger_18.json |
| Kopie eines Apparats und gezielte Neukalibrierung | Zusatzversuche.md | quellen.py, Quellentest.json. Die Variablentransformation am Schluss wird algebraisch bewiesen. |

Die Nummern in den Listen der 20 beziehungsweise 21 Spalten sind keine alten Ereignisnummern. Das Feld Maximum bezeichnet die maximalen Elemente der jeweiligen alten Vergangenheit. In Nachfolger_18.json bedeutet Abzugsfaktor den Koeffizienten s in der Formel w = L a − η s. Der letzte Eintrag steht für das Ziel selbst. Die Dezimalgrenzen sind nach aussen gerundet. Für Beweise werden intern ganze Zahlen und rationale Brüche verwendet. Die ursprüngliche numerische Suche nach einer günstigen Auswahl von 20 Spalten ist für den Zertifikatsnachweis nicht erforderlich. Das Paket bestätigt die angegebene Auswahl und erhebt keinen Anspruch auf globale Minimalität.

## Herkunft

- [#572](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/572) ist die Quelle der drei Texte unter grundlagen/. Die dortige Datei S1_original_SHA256SUMS.txt enthält die vollständige ursprüngliche Liste einschliesslich weiterer Dateien des alten Pakets. Der Prüfer vergleicht die drei hier übernommenen Texte mit dieser Liste.
- [#573](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/573) liefert die retrospektive Rollenerkennung. Das Originalprogramm versuch.py liegt im verschachtelten Quellarchiv.
- [#578](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/578) enthält die neuen A7-Einschlüsse und die alten Quellen, [#579](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/579) die Zweigprüfung. Beide sind über das unveränderte Schnittstellenpaket zugänglich.
- [Stand der Schnittstellenprüfung auf main](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/a3e1ef9d5b3c7c4d0a8a66a7b94b5faa8395c8f2/research/rax_cqg/dust_collapse/x6_scale_schnittstellen_v1_0) mit SHA-256 des eingebetteten ZIP dd860371da18017e3863f16a47394b0eb7551d7bff7629223ffc2bc1826b573a.

Sämtliche Zusatzversuche und ihre Voraussetzungen sind von den ursprünglichen Regeln getrennt ausgewiesen. Es werden keine kosmologische Skalierung, keine externe Replikation und kein vollständiger Lean-Nachweis behauptet. Die PDF-Satzquelle kann optional zweimal mit XeLaTeX und den Schriften Lato, Latin Modern Roman und Latin Modern Math gesetzt werden.
