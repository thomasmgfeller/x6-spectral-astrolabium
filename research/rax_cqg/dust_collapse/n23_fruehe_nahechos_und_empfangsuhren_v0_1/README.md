# CST-DUST · Frühe Nahechos und stationäre Empfangsuhren

Sechs winkelmarkierte Nahechos liefern in sechs flachen Kugelkontrollen den Radius zur Referenzuhr ½ mit weniger als 2,94 % relativem Fehler. Die Station sendet am archivierten Ereignis 17. Der Leser kennt die konstante Schrumpfrate ⅛ und erhält sechs Zeitstempel. Er braucht weder den Ort der Kugelmitte noch die Stationskoordinaten oder ein Suchintervall für den Radius. Ein siebter Strahl prüft den so rekonstruierten Zustand.

Die physische Lücke lässt sich nun in den diskreten Gleichungen lokalisieren. Erweitert man die archivierten stationären N23-Lösungen um die sechs Streuorte und sechs Empfangsereignisse, erzwingen die alten und neuen freien Uhrzeilen in allen sechs geprüften N35-Ordnungen für die zwölf neuen Ereignisse Staubgewicht null. Im archivierten Wirkungsansatz fallen dabei sämtliche zwölf neuen Uhren aus den Feldgleichungen heraus. Ihre Werte lassen sich innerhalb der strikten Ordnungsbedingungen bewegen. Der flache Vorwärtsversuch liefert ihre Werte als zusätzliche geometrische Eingabe.

## Welche Genauigkeit aus den sechs Laufzeiten folgt

Die Tabellenwerte sind nach oben gerundete Schranken des relativen Radiusfehlers bei einem frei wählbaren Fehler bis 0,00005 je Empfang. Die Sendeuhr darf ihre vollständige archivierte Box durchlaufen. Die wahre Strahlneigung darf je Ring im kalibrierten Intervall liegen.

| Präparation | R = 1024 | R = 2048 | R = 2048, gemeinsamer verschobener Mittelpunkt |
| --- | ---: | ---: | ---: |
| Schwer | 0,47 % | 1,00 % | 0,98 % |
| Leicht | 1,37 % | 2,85 % | 2,94 % |

Der späteste der simulierten sechs Rückläufe liegt bei höchstens 1,768464. Die letzte archivierte Ereignisuhr ist ungefähr 1,782609. Das siebte Echo fällt in allen sechs Fällen in das vorausberechnete Fenster. Eine Verzögerung dieses Echos um 0,05 fällt jeweils auf. Bei einem Zeitfehler bis 0,001 liegen die Schranken desselben Sechsstrahlverfahrens zwischen 8,22 % und 52,44 % (jeweils aufgerundet). Die erforderliche Mindestpräzision bleibt offen. Die sechs Kontrollen decken zwei Präparationen und drei festgelegte Kugeln ab. Alle Zeiten und Radien sind normierte Modellgrössen.

## Was die diskrete Prüfung entscheidet

| Versuch | Ergebnis |
| --- | --- |
| Station auf der alten N23-Ordnung | Von den vier möglichen Aussenmarken sind nur 17→22 und 20→22 vergleichbar. Selbst bei Zulassung aller vier fehlt eine Kette von drei verschiedenen Stationsereignissen für einen Puls mit getrenntem Nah- und Fernempfang. |
| Ein freier terminaler Empfänger | Alle 434 möglichen Vergangenheiten je Präparation wurden anhand der stationären lokalen Gewichts- und Uhrgleichung geprüft. Ein einzelnes neues Endereignis mit positivem Staubgewicht ist bei festgehaltenen Archivfeldern in jedem Fall ausgeschlossen. |
| Ein Nahecho bei bekannter Lage der Tangentialebene und Achse | Für alle Radien im geschlossenen Bereich [1024, 2048] bleibt der relative Fehler bei höchstens 0,001 Uhrfehler unter 1,62 % (schwer) bzw. 3,56 % (leicht). Auf der zugehörigen N25-Ordnung erzwingen schon die alten Zeilen 4 und 12 für Kontakt und Empfang jeweils Gewicht null. |
| Ein Nahecho bei freier Mitte | Ein gemeinsamer Zentrumsversatz für beide Präparationen verbirgt die Verdopplung von 1024 auf 2048. Je Präparation unterscheidet sich das neue Nahecho um weniger als 0,000022. Auch die geprüften früheren Seitenkontrollen und die Reihenfolge der positiven Radialargumente stimmen überein. |
| Retardierter Test auf den Kontrollordnungen | In allen 24 Zwei- und Vierpuls-Kontrollen aus PR 424 erreicht ein Signal mit vorgegebenem, markiertem Einzelstreuer zuerst die passende Stationsmarke. Die normierten ersten Amplituden sind +1 (nah) und −8 (fern). Auf den sechs N35-Kontrollen ist der erste Wert jedes der sechs einzeln ausgelesenen Nahstreuer +1. Es handelt sich um ein separates lineares Testfeld mit vorgegebenem Streuort. |

Die bisherigen acht physischen Pilotradien und 60 P3-Prüfpunkte stehen auf `NOT_RUN`. Der nächste dynamische Test braucht eine unabhängig festgelegte Stationsuhr und eine Kopplung, die einen Streu- oder Empfangsvorgang an der Materie auslöst. Ein solcher Ansatz kann vor der Radiusanpassung am siebten, zurückgehaltenen Empfang geprüft werden. Die absolute Längeneinheit und die positive Masseneichung bleiben offen.

## Reproduktion

Das Archiv enthält alle Eingaben. Im entpackten Verzeichnis unter Python ab 3.10 ausführen.

```sh
sha256sum -c SHA256SUMS
python3 -B pruefen.py
```

Der Prüfer rechnet PR 424 samt Vorgängern nach und vergleicht das neue rational berechnete Ergebnisregister byteweise mit `Ergebnisse.json`. Dieses enthält sämtliche Ordnungen, Zeitfenster, Gewichtsreduktionen und Fehlergrenzen. `Herleitung.md` erklärt die Gleichungen und die Prüfumfänge. `Herkunft.json` dokumentiert den Ursprung der Daten und die explorative Wahl der Versuchsgeometrie. [Ausgangspunkt auf GitHub, PR 424](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/424)
