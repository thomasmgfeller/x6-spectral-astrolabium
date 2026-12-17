# X6 · Mehrere direkte Vorgänger und selbsttätige Rückgewinnung

**17. Dezember 2026 · CST-DUST · Anschluss an [#555](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/555) · P3 offen**

## Forschungsbefund

Ein neuer Kontakt kann den negativen Materialimpuls an Ereignis 10 bereits mit der bisherigen lokalen Feldwirkung teilweise abbauen. Entscheidend ist, welche weiteren Ereignisse direkte Vorgänger des neuen Ortes X sind. Die stärkste freie Entlastung ergibt sich in N26 mit den Vorgängern 10, 23 und 24. Der Betrag sinkt dort um rund 20,6 bis 21,5 %. Bei 10 als einzigem direktem Vorgänger wächst der Betrag weiterhin. Damit ist der Befund aus #555 bestätigt und sein Geltungsbereich abgegrenzt.

Eine selbsttätige Schaltung ist aus der unveränderten Feldwirkung allein nicht eindeutig ableitbar. Wir konstruieren als zusätzliche Modellhypothese einen lokalen Antrieb, dessen Übersetzung unmittelbar aus den Ableitungen dieser Wirkung stammt. Ein vorhandenes Schwungrad steuert einen einzelnen Hub. Die drei neuen Felder reagieren während des ganzen Hubs auf Rotorlast und Federenergie. Die Rechnung berücksichtigt eine Schaltbarriere, Schaltwärme, Federwärme und gebundene Feldenergie.

| Versuch | Entlastung von Kanal 10 | Nettoenergie im Vorrat steigt | Vollständige Entladung |
|---|---:|---:|---:|
| Freier Folgekontakt mit der Bank aus #555 | 108 von 276 | 164 von 276 | 0 |
| Zusätzliche Schaltung mit Λ = H | 276 von 276 | 276 von 276 | 0 |
| Gleiche Schaltung mit Λ = 4H | 276 von 276 | 248 von 276 | 0 |

Eine Zeile zählt kontinuierliche Lastbereiche. Die Bereiche unterscheiden sich in Präparation, früherer Feldregel oder direkten Vorgängern. Die Anzahlen sind keine Wahrscheinlichkeiten. Vier weitere Bereiche sind bereits am freien Start zeitlich unzulässig. Der Prüfstand besitzt zusätzliche zunächst leere Rotorplätze für Seitenkontakte.

**Die Rückstellung bleibt eine Grenze.** Die Zahlen zur Schaltung gelten am Ende eines einzigen Hubs bei beibehaltener Kopplung. Ein vollständig gespiegelter Hin- und Rückhub im noch offenen Kontakt gibt den Impulsgewinn wieder ab und verliert zwischen 0,125 und 0,126 Energieeinheiten als Wärme. Ein wiederholbarer autonomer Generator ist damit nicht hergeleitet.

## Zeit und Reichweite

Die Reihenfolge der Ereignisse und die Dauer des mechanischen Hubs sind verschiedene Prüfungen. Würde eine Einheit mechanischer Laufzeit genau einer Einheit der Feldzeit entsprechen und der Hub erst beim letzten Vorgänger starten, reichte die Zeit für 252 der 276 zulässigen Bereiche. In 24 Fällen mit N25 und den direkten Vorgängern 10 und 24 wäre der Hub zu langsam. Diese Umrechnung ist eine nachträgliche Empfindlichkeitsprüfung. Sie ist nicht unabhängig geeicht.

Die Feldreaktion ist vollständig innerhalb der hier angegebenen lokalen, algebraischen Zusatzwirkung bei festgehaltenen Eingängen. Eine dynamische Stabilitätsgarantie, die Energiekosten der Entstehung einer Zelle, die autonome Wahl der Vorgänger und die gemeinsame Bestimmung von Masse, Eigenzeit und Arealradius bleiben offen.

## Nachrechnung

Im vollständig entpackten Ordner X6_Schaltung mit CPython 3.12 und der Standardbibliothek ausführen.

    python3 -I -B -S verify.py --with-base --jobs 4

Ohne `--with-base` werden die neue Studie nachgerechnet und die Dateiprüfsummen der Vorstudie geprüft. Mit der Option werden zusätzlich die eingebetteten Arbeiten #555 bis #549 nachgerechnet. `--hash-only` kontrolliert das äussere Verzeichnis. Protokolle ausserhalb des Paketordners ablegen. Die Berechnung benötigt keine Netzwerkverbindung. Die Option `--generate` von lauf.py ersetzt gezielt den Ergebnisdatensatz.

| Datei | Inhalt |
|---|---|
| Plan.json und Versuchsvorgabe.sha256 | Lokale Festlegung vor der numerischen Schaltungsrechnung. Erste freie Vorzeichen waren bereits bekannt. Kein externes Zeitsiegel |
| Nachweis.md | Wirkung, Ableitungen, Zeitordnung, Energie, Grenzen und Kontrollrechnung |
| seiten.py | Unabhängige Prüfung von 28 vorbereiteten Seitenzeiten |
| wege.py | Erhaltung der passiven Marke und Prüfung einer nachträglichen Umlenkung |
| zelle.py | Feldgleichungen, Intervallrechnung, Kontraktion, Energie |
| lauf.py | Ordnung, Lastbereiche, Steuerkurve, Verluste, Reserve und Rückhub |
| raster.py, test.py | Direkte Newton-Rechnung und Kontrolle aus der skalaren Wirkung mit komplexen Schritten |
| dauer.py | Zusätzlicher Laufzeitvergleich unter angenommener Gleichheit der Zeiteinheiten |
| daten/Bereiche.json | 280 zertifizierte Lastbereiche mit freiem und gekoppeltem Zustand |
| Prueflauf.txt, SHA256SUMS | Protokoll der internen Nachrechnung und Dateiprüfsummen |

Ein Schlüssel wie 26_2042/Quelle/10-25 bezeichnet Ordnung N26, Präparation W = 2042, die frühere Feldregel und die beiden direkten Vorgänger 10 und 25. Bindestriche trennen Kennungen. Die Schlüssel 1 und 4 stehen für Λ/H. Die Grenzen in den Zahlenpaaren und der Wert lip sind ganzzahlig in 10⁻²⁴ angegeben. Gerechnet wird intern in 10⁻⁷². Das Feld schicht enthält die ganzzahligen Schichtkoeffizienten vor dem kleinen Trägerzusatz. Bei zeitlicher Sperre sind mathematische Fortsetzungen ausdrücklich als Diagnose gekennzeichnet.
