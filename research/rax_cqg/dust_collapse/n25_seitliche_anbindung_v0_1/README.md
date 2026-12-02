# Kann ein seitlicher Materiepfad Ereignis 21 fortsetzen?

**CST-DUST · N23 → N25 · 2. Dezember 2026.** Auf der schweren und der leichten archivierten Präparation scheitern sämtliche 42 114 beschrifteten Anbindungen der untersuchten Bauform. Zwei positive Orte sind neu. Der Seitenort a ist mit 21 kausal unvergleichbar. Der gemeinsame Empfänger b folgt beiden und ist terminal. Auch wenn der Seitenort vor alten Ereignissen eingefügt werden darf, erfüllen die notwendigen stationären Feldgleichungen auf keiner der beiden archivierten Rohuhrboxen die Anforderungen.

| Bauform | Anbindungen je Präparation | Auf der Archivbox ausgeschlossen |
|---|---:|---:|
| Der Seitenort hat keinen alten Nachfolger | 7 142 | 7 142 |
| Mindestens ein alter Ort liegt nach dem Seitenort | 34 972 | 34 972 |
| Gesamt | 42 114 | 42 114 |

In 27 236 der 42 114 Anbindungen gibt es eine alte, im Archiv positiv besetzte Marke, die mit 21 unvergleichbar ist und über zwei unmittelbare Links zum Empfänger führt. Auch diese Untermenge ist auf beiden Zweigen vollständig erfasst. Die direkte Kopplung 21 → b ist stets ein Link. a → b darf Zwischenorte haben.

## Wie empfindlich ist der Ausschluss?

Jede alte rohe Uhr darf sich unabhängig um den angegebenen Betrag über ihr archiviertes Intervall hinaus bewegen. Die archivierte Box selbst umfasst bereits das Parameterrechteck der Präparation. Die Rechnungen erlauben den neuen Uhren ihren gesamten kausal zulässigen Wertebereich.

| Zusätzlicher Uhrenradius | Schwer verbleibend | Leicht verbleibend | Prüfung |
|---|---:|---:|---|
| 0 | 0 | 0 | Zwei neue Dichtezeilen, eine terminale Uhrzeile und Zeitordnung |
| 1/8192 | 0 | 0 | Dieselben Bedingungen auf der grösseren Box |
| 1/1024 | 6 → 4 | 5 → 3 | Zusätzliche notwendige Uhrbilanz am Seitenort a |
| 1/128 | 128 | 86 | Nur die ersten drei Zeilen und Zeitordnung |
| 1/32 | 1 904 | 1 932 | Nur die ersten drei Zeilen und Zeitordnung |

Die grösseren Boxen sind ergänzende Sensitivitätstests. Die letzten beiden Zeilen zählen Fälle, die das jeweilige Prüfverfahren offen lässt. Sie messen weder die Zahl stationärer Lösungen noch einen kritischen Störabstand. Bis ±1/1024 scheiden sogar alle reinen Geburten und sämtliche 27 236 direkten Seitenanschlüsse der obigen Untermenge aus. Die sieben verbleibenden Kombinationen von Zweig und Anbindung verlangen eine Einfügung vor mindestens den alten Ereignissen 9 und 10. Die Zahl verschiedener Ordnungen ist von der Zahl der Zweig-Anbindungs-Kombinationen zu unterscheiden.

## Warum drei erfüllte Gleichungen noch zu wenig sind

Auf dem leichten Zweig gibt es bei höchstens 1/1024 Änderung von sieben freien Altuhrkoordinaten einen exakten Zwischenwertzeugen für die drei neuen Bedingungen D_a = D_b = G_b = 0. Am Anfang und Ende eines expliziten stetigen Wegs wechselt die Dichtezeile D_b von über +0,10606 auf unter −0,04189. Entlang des Wegs gelten D_a = G_b = 0 und alle benötigten strikten Zeitordnungen. Für diese reine Geburt ist die Uhrbilanz G_a am gesamten Weg für positive neue Gewichte strikt positiv. Damit ist die vierte Zeile unverträglich. Der Weg wurde nach Erkundung ausgewählt und seine Vorzeichen wurden anschliessend mit rationalen Intervallen zertifiziert. Seine Altuhrwerte sind frei gewählte Punkte der erweiterten Box.

**P3 bleibt auf HOLD.** Die Rechnung liefert auf N23 keine positive materielle Fortsetzung mit unabhängig gemessener Schalenseite oder Fläche. Die acht physischen Pilotradien und die 60 P3-Prüfpunkte stehen auf NOT_RUN. Für einen der verbliebenen Fälle wären insbesondere die durch die Einfügung geänderten alten Feldgleichungen und die konfigurationsabhängigen Randbedingungen gemeinsam zu erfüllen. Die geprüfte Klasse hat zwei neue positive Orte und einen terminalen Empfänger. Andere Kopplungen, nichtterminale Empfänger oder grössere Netze haben andere Gleichungen.

## Offline nachrechnen

Python ab 3.10, Standardbibliothek. In das entpackte Verzeichnis wechseln und ausführen.

```sh
sha256sum -c SHA256SUMS
python3 -B reproduzieren.py
```

Der Wiederholungslauf berechnet beide Präparationen, das CSV-Zertifikatsregister, alle vier Störungsgrössen und den Zwischenwertzeugen erneut. Ergebnisse.json enthält die Anzahlen, Zertifikate.csv die rational umschlossenen Eliminationsausdrücke in ganzzahliger Skalierung. Die Zusatzregister enthalten die offenen Gleichungsklassen mit ihren Vielfachheiten. Nachpruefung.json führt auch die einzelnen alten Zukunftsmengen auf. Herleitung.md enthält die Gleichungen und die vollständige Bedeutung der Bitmasken.

[Ausgangspunkt auf GitHub, PR 436](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/436)
