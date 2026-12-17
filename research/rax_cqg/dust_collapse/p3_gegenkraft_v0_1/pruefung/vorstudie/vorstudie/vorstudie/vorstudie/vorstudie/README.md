# X6 · Gemeinsame Historie und materielle Grenze

17. Dezember 2026 · CST-DUST · Anschluss an [#547](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/547) · P3 HOLD

## Welcher Zustand trägt die Messung?

Der untersuchte Leitfall ist V25− mit W = 2042 und dem ausgewählten Federpaar aus #547. Auf diesem reproduzierten Feldzustand sind die positiven Stellen 18 und 19 zur Untersuchung der Stoffwege geeignet. Nur von 18 führen alle maximalen Fortsetzungen zur Hauptkette. Ein Nachweis, dass 18 die markierte äussere Staubschale trägt, fehlt. Die Modellgleichungen und die hypothetischen Stromzuordnungen sind getrennt ausgewiesen.

Die präziseste neue Aussage betrifft die Herkunft. Ein markierter Anteil kann zwei verschiedene Wege über 18 oder 19 nehmen, obwohl sich an keinem Link der gesamte ergänzte Transport ändert. Das Gegenpaar gilt im angegebenen konservativen Zusatzmodell. Für eine zusätzliche ungeteilte Marke reicht in diesem Beispiel ein Bit zur Unterscheidung. Der Nachweis einer solchen mitgeführten Anzeige aus der X6-Dynamik steht aus.

## Prioritäten für den weiteren Versuch

| Rang | Aufgabe | Kriterium und Stand |
|---:|---|---|
| 1 | Eine zulässige gemeinsame Historie finden | Ein referenzierter Feldzustand und 32 neu eingeschlossene Lösungen liegen vor. Der vollständige Zustand mit physisch begründeter Grenze fehlt. |
| 2 | Dieselbe materielle Grenze wiedererkennen | Herkunft der Randportion bis zum Schnitt samt Seitenbilanz ausweisen. Die Vertauschung bei 16 ist ein konkreter Gegenversuch. |
| 3 | Masse, Eigenzeit und Arealradius getrennt eichen | Eine positive Gravitationsmassenreferenz, eine mitbewegte Uhr ab Anfangsanker und eine Flächenauslese an dieser Grenze benötigen eigene Nachweise. |
| 4 | Gemeinsame Messung mit Rückwirkung prüfen | Für den Aufbau mit Messgeräten alle freien Gleichungen und die Bilanz neu lösen. Restfehler gegen den Aufbau ohne Messgeräte begrenzen. |
| 5 | Unveränderte Regeln übertragen | Eine zurückgehaltene zweite Präparation ohne Nachjustieren und ohne Wahl des günstigeren Zweigs prüfen. |
| 6 | Den klassischen Kollapsvergleich öffnen | Erst nach Erfüllung der übrigen P3-Bedingungen dieselbe Schale zu mehreren Eigenzeiten auslesen. Die acht frühen Radiuswerte gehören zu den 60 offenen Prüfpunkten. |

Als Nächstes wird eine vor der Verzweigung präparierte Stoffmarke benötigt. Die Frage lautet, ob ihre Weitergabe nach 18 bzw. 19 aus einer lokalen Gleichung oder einem eigenen messbaren Register folgt. Das Identifizieren eines Messereignisses mit der gesamten Aussenfläche bleibt eine eigene Aufgabe. Die Federoptimierung ist zurückgestellt.

## Lokale Reproduktion

Das vollständige Paket entpacken und im Ordner X6_Gemeinsame_Historie mit CPython 3.12 und der Standardbibliothek ausführen. Der Standardlauf benötigt keinen Netzwerkzugriff.

    python3 -I -B -S verify.py --jobs 4
    python3 -I -B -S verify.py --hash-only
    python3 -I -B -S verify.py --with-base --jobs 4

Der erste Befehl kontrolliert alle Prüfsummen und wiederholt die neuen Rechnungen, einschliesslich sämtlicher Federzustände. Der zweite prüft ausschliesslich die Integrität. Der dritte wiederholt zusätzlich die Rechenläufe von #547 und #546. Keine Ausgaben in den Prüfordner schreiben. Ein bis acht Prozesse sind zulässig. Die Leseansicht X6_Gemeinsame_Historie.html funktioniert offline. Die verlinkten GitHub-Quellen benötigen eine Verbindung.

## Dateien

- Katalog.json enthält 26 fachlich ausgewählte Hinweise. register.py gleicht die Fundstellen mit der auf den Commit ab1a535 festgelegten Übersicht ab. daten/Fundstellen.json erfasst die expliziten N-Bezeichnungen in Übersichtszeilen und Ordnernamen. Die Suchliste ist kein Verzeichnis aller möglichen Zustände.
- quellen/Herkunft.json ordnet die Eingaben den Dateien auf GitHub zu. Archiv.md ist die unveränderte Projektübersicht. Ihre relativen Links beziehen sich auf den Ursprungsordner im Repository. Ordner.json ist der Auszug der unmittelbaren Verzeichnisse aus dem Lizenzmanifest für den Staubkollaps.
- quellen/Strombilanz.zip enthält die ursprünglichen Eingaben der 32 älteren Zustände. station.py liest das verschachtelte Register als Daten, löst die stationären Gleichungen an den Randmittelpunkten neu und schliesst die Lösungen ein. daten/Stationaer.json nennt je Fall das Referenzsiegel und die rationalen Zentren. sol enthält erst alle Zeiten und dann alle Gewichte in Ereignisreihenfolge. Q, B, S, S_Q, die b-Summen und x sind ganzzahlige Intervallgrenzen in Einheiten von 10⁻²⁴.
- pfade.py rekonstruiert die Ordnungen und schreibt im Prüflauf keine Dateien. daten/Pfade.json enthält Pfadzahlen, Beispiele und erreichbare Maximalereignisse. Die Kontrolle für N15 benutzt die Radien des archivierten Gegenpaars und rechnet die untere Fehlerschranke nach.
- vorstudie enthält die 216 unveränderten Einträge aus dem entpackten Archiv von #547. h_modern.py prüft 252 eingespannte und 13 104 Federkonfigurationen. Die 126 Zeilen der Auswahl sind Teil der Federgruppe. Die Grenzen in daten/Neu.json haben den Faktor 10⁻¹⁵. Die Konfigurationen sind voneinander abhängig.
- identitaet.py prüft den Leitfall, zwei Stromkonstruktionen, die lokalen Vergangenheiten, den Rang der Markengleichungen sowie die Zeit- und Radiusgrenzen. daten/Identitaet.json enthält die vollständigen Eingaben des Markentauschs und das Feldzentrum. Nicht gemessene physische Grössen bleiben null im Sinne von JSON null, also ohne Zahlenwert.
- Nachweis.md erläutert Voraussetzungen und Beweise. Prueflauf.txt dokumentiert die interne Kontrolle. SHA256SUMS erfasst alle übrigen Dateien. Die Prüfung belegt Reproduzierbarkeit innerhalb der Modellannahmen.
