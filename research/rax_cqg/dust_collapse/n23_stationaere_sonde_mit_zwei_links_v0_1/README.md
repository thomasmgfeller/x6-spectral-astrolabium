# CST-DUST · Eine stationäre N23-Sonde mit zwei gekoppelten Links

Auf der von den beiden früheren Linksonden induzierten N23-Ordnung ist ein zusätzlicher Term allein auf 22→21 für jede reelle Kopplung λ ausgeschlossen. Fügt man einen zweiten Term auf 22→7 hinzu, existiert für beide archivierten Randpräparationen je eine stationäre Lösung mit der Sonde im frühen Uhrfenster. Dieselben zwei Koeffizienten funktionieren für beide Präparationen. Auf den nachgewiesenen Lösungszweigen verfehlt die Sonde jedoch die frühere Abtastzeit. Die archivierten flachen Ortskoordinaten zusammen mit den neuen Uhren reproduzieren die alte Ordnung ebenfalls nicht.

## Modell und Ergebnis

Der Test übernimmt die beschriftete N22-Ordnung und setzt 22 mit Vergangenheit {0,1,17,20} und Zukunft {7,8,9,10,21} ein. Es gelten die bisherigen Kragenboxen und Gerätekorrekturen. Die Gewichte der Ereignisse 15, 17, 20 und 22 sind null. Die übrigen inneren Gewichte sind positiv. Über die Lösungen entscheiden elf Dichte- und fünfzehn Uhrgleichungen. An den Kragen sind die Randfelder vorgeschrieben. Die normierte Uhr lautet xᵢ=(Yᵢ−Y₃)/(Y₇−Y₃), das frühe Fenster [15/32,17/32].

Die beiden zusätzlichen Terme der Wirkung sind

    ΔS = λ w₂₁ (Y₂₁−Y₂₂)² + η w₇ (Y₇−Y₂₂)².

Beide ungestörten Linkkoeffizienten sind 1. Am Nennpunkt (λ,η)=(100,−89/8) werden sie also 101 und −81/8. Ereignis 7 gehört zum fest vorgegebenen Zukunftskragen. Das Vorzeichen des **gesamten** Koeffizienten auf 22→7 kehrt sich um. Der Versuch verwendet diese Änderung der Wirkung ausdrücklich als Modellannahme.

| Geänderte direkte Links an Sonde 22 | Stationarität mit 22 im frühen Fenster |
|---|---|
| Nur einer der Eingänge 1→22, 17→22, 20→22 | Im festen Nullgewichtssektor hat der Zusatzterm keine Wirkung auf die freien Gleichungen. Die freie Sonde ist ausgeschlossen. |
| Nur 22→7 | Die vier für den Ausschluss in PR 421 benötigten Zeilen bleiben unverändert. Alle η sind ausgeschlossen. |
| Nur 22→21 | Die neue Bilanz schliesst alle reellen λ aus, auch den bisher offenen Bereich λ > 68/13. |
| 22→21 und 22→7 | Beide Präparationen besitzen zertifizierte Lösungen am selben Nennpunkt und für alle Kopplungen im gemeinsamen Rechteck ±10⁻⁷ um beide Koeffizienten. |

Damit sind in der hier geprüften Klasse von Änderungen der Koeffizienten **direkter, an der leeren Sonde inzidenter Links** zwei Änderungen notwendig und hinreichend für die Existenz im Fenster. Für diese Klasse gelten λ > 68/13 aus den vier Zeilen von PR 421 und η < −0,548 aus der neuen Bilanz als notwendige Bedingungen. Für den übrigen Parameterraum gibt es keine vollständige Klassifikation.

## Was die Lösungen zeigen

| Randpräparation | Uhr der Sonde x₂₂ | Uhr des positiven Empfängers x₂₁ | x₂₂−x₁₇, gerundet | Abweichende alte Ereignispaare in der flachen Kontrolle |
|---|---:|---:|---:|---:|
| Schwer | 0,494282 | 0,518131 | 0,107522 | 23 von 231 |
| Leicht | 0,504109 | 0,526453 | 0,095949 | 22 von 231 |

Die Tabelle zeigt die Nennpunktlösungen. Die normierten Uhren und die individuellen Abstände zu 17 und 20 stehen als rationale Einschliessungen in Ergebnisse.json. Auf beiden Lösungszweigen befinden sich genau 22 und 21 im frühen Fenster. Sie sind kausal geordnet, 22≺21. Der frühere Test eines verankerten Kontakts zu einem kausal unvergleichbaren positiven Ereignis im selben Fenster ist somit auf diesen Zweigen nicht erfüllt. Eine globale Aussage über alle Lösungszweige folgt daraus nicht.

Die frühere Startverzögerung betrug 7/1024 ≈ 0,006836. Bei den neuen Lösungen liegt der Abtastpunkt deutlich später. Beide alten positiven Fensteruhren 18 und 19 liegen jetzt sogar vor der neuen Sondenuhr. Das frühere relative Abtastband auf diesen vier Uhren erreicht die Sonde nicht. Der Gegencheck setzt alle 22 archivierten Ortskoordinaten mit den neu gelösten normierten Uhren in den flachen Kegeltest ein. Sämtliche 231 Paare sind entscheidbar. Beispielsweise ist 1≺15 in der abstrakten Ordnung, mit diesen Koordinaten aber bei beiden neuen Präparationen raumartig. Mit den ursprünglichen Uhren und Ortskoordinaten bestätigt dieselbe Routine bei beiden Präparationen alle 231 Paare. Die räumliche Kontrolle betrifft diese eine Einbettungsvorschrift.

Der neue Kontaktterm verwendet weder Kugelzentrum noch Radius. Die Zweilink-Lösung begründet eine stationäre Uhr im endlichen Modell. Eine Auslese der lokalen Materieseite auf dieser neuen Lösung, ein physischer Arealradius und die unabhängige positive Masseneichung bleiben offen. Acht physische Pilotradien und 60 P3-Prüfpunkte stehen auf `NOT_RUN`.

## Nachrechnen

Im entpackten Verzeichnis mit Python ab 3.10 und seiner Standardbibliothek ausführen.

```sh
sha256sum -c SHA256SUMS
python3 -B pruefen.py
```

Der Hauptlauf reproduziert das Ergebnisregister byteweise. Er spielt das unveränderte Offline-Paket zu PR 421 erneut ab, rekonstruiert die Ordnungszeilen, prüft die vollständige Vorzeichenüberdeckung mit zwei Rechenverfahren, verifiziert vier Kontraktionen und kontrolliert das Bewegungsfenster und den flachen Kegelvergleich. Für beide Präparationen werden am Nennpunkt alle 676 Jacobi-Einträge zusätzlich gegen exakte zentrale Differenzen einer zweiten Implementierung der Gleichungen geprüft. Die archivierten Startwerte dienen als Vorschläge für die Lösungen. Alle Annahmekriterien werden anschliessend rational ausgewertet.

Die Beweissuche war explorativ. Die bisher offene Ein-Link-Frage ergab sich aus PR 421. Die Uhrzeilensumme wurde aus der Ordnung abgeleitet. Die zwei Kopplungswerte wurden nach numerischer Erkundung auf gemeinsame stationäre Lösungen gewählt. Sie wurden weder unabhängig kalibriert noch blind vorregistriert. Für die stationären Felder belegt der Test Eindeutigkeit innerhalb der jeweiligen Kontraktionsbox. Die dynamische Stabilität unter einer realzeitlichen Entwicklung wurde nicht geprüft.

[Ausgangsstand und archivierte Schranke · PR 421](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/421) · [Herleitung](Herleitung.md) · [Ergebnisregister](Ergebnisse.json)
