# CST-DUST · Seitensignal auf N22-Links und stationäre Sondenprüfung

Bei festgehaltener Präparation können zwei auf N22-Kausallinks gelegene Abtastorte die bekannten flachen Kontrollkugeln unterscheiden, wenn der Detektor dort die lokale Materieseite abfragen kann. Die beiden zugehörigen freien leeren N23-Sonden scheitern an derselben stationären Erweiterung der Ausgangsordnung. Die geometrische Unterscheidbarkeit und der dynamische Ausschluss wurden separat nachgerechnet. Der Vergleich verwendet die beiden nominalen Randpräparationen. Ein physisch geeichter positiver Massenwert ist offen.

## Offline nachrechnen

Im entpackten Verzeichnis mit Python ab Version 3.10 und Standardbibliothek ausführen.

    python3 -B pruefen.py

Vier deterministische JSON-Register enthalten die exakten Resultate. Der Hauptprüfer vergleicht die neu berechneten Register byteweise, kontrolliert die Eingaben und vergleicht zwei unterschiedliche Intervallrechnungen für alle fünf absoluten Schnitte. Die Dateien unter eingaben/n23 sind die Originalroutinen und Register, auf die der gezielte Zertifikatsnachweis zugreift. Der Einstiegspunkt für das beigelegte Gesamtpaket ist pruefen.py im Hauptverzeichnis.

## Fünf absolute Schnitte

Aus den 152 strikten Relationen der N22-Ordnung entstehen 32 Hasse-Links. Je Schnitt wird jeder Link ausgewählt, dessen Anfang sicher davor und dessen Ende sicher danach liegt. Das Referenzmodell verwendet die archivierten rationalen Ortskoordinaten und eine zwischen den räumlichen Endpunkten gerade Bahn, die in der normierten Modellzeit affin parametrisiert ist. Die Regel für die Auswahl der Links benutzt weder Kugelparameter noch Seitenbits. Die Simulation liefert das Seitenbit aus der jeweiligen Kontrollkugel. In einem Messgerät müsste ein eigener lokaler Materiedetektor diese Information liefern.

Für einen gleichverteilt gezogenen Link mit Außenbit b ist der Zeiger anfangs im Zustand |+⟩. Der bedingte π-Impuls wirkt als Z hoch b. In der X-Basis folgt P(−|b)=b und damit P(−)=Anzahl der Außenbits/Anzahl der Links. In der Z-Basis vollständig dephasiert ist die Dichtematrix I/2 und P(−)=1/2 für beide Kugeln. Für unvollkommene Sichtbarkeit V und sonst idealen π-Impuls gilt P(−)=(1−V)/2+V·P(außen). Eine klassische Seitenabfrage liefert dieselbe geometrische Information wie der ideale Zeiger. Dies ist ein zusätzlich postulierter Messzugriff, keine Ableitung eines π-Impulses aus der N22-Wirkung.

| Normierte Uhr | Links je Präparation | Schwer: P(−) für R=1 / R=1,785 | Leicht: P(−) für R=1 / R=1,785 |
|---|---:|---|---|
| 15/32 | 6 | 0 / 0 | 0 / 0 |
| 31/64 | 6 | 0 / 0 | 0 / 0 |
| 1/2 | 6 | 0 / 0 | 1/3 / 1/3 |
| 33/64 | 8 | 1/4 / 1/2 | 0 / 0 |
| 17/32 | 7 | 0 / 0 | 0 / 0 |

Der Hauptschnitt war 1/2. Die vier anderen Schnitte waren als Nebenprüfung festgelegt. Die Zahlen bezeichnen geometrische Modellwahrscheinlichkeiten und keine gemessenen Häufigkeiten. An jeder dieser Schnittzeiten gibt es innerhalb einer Präparation dieselben alten Endpunktseiten bei beiden Kugeln. Bei 33/64 liefern genau die Bahnen 17→21 und 20→21 die unterschiedlichen schweren Bits.

## Gemeinsames Uhrfenster

Nach Sichtung der fünf Schnitte wurde die Auslese relativ zu den Archivuhren untersucht. a ist die spätere der beiden Uhren der leeren Fensterereignisse 17, 20. b ist die frühere positive Fensteruhr aus 18, 19. Für t=(1−u)a+ub wurden neben drei Einzelpunkten alle 64 geschlossenen Zellen in u geprüft. Soweit sich Zeit- oder Seitenintervalle mit einer Entscheidungsschwelle überschneiden, bleibt die Zelle offen. Für schwer trennt der mittlere Zeigerwert auf 26 Zellen, 21 bleiben offen. Für leicht trennt er auf 8 Zellen, 16 bleiben offen. Vier Zellen sind gemeinsam zertifiziert, von u=5/16 bis 3/8. Die Aussage deckt jeden Zeitpunkt im geschlossenen Intervall und jede durch die Eingabeboxen zugelassene Uhrrealisierung ab. Die übrigen Zellen können weitere Teilfenster enthalten.

Im gemeinsamen Band liegen jeweils 2 von 8 Abtastorten bei R=1 außen und 4 von 8 bei R=357/200. Die beiden unterschiedlichen Bahnen sind wiederum 17→21 und 20→21. Die Uhren der zwei Präparationen sind verschieden. Die Regel benutzt retrospektiv die frühe positive Fensteruhr. Als explorative Vereinfachung liefert eine Verzögerung von 7/1024 ab der jeweiligen Startuhr 17 oder 20 für beide Präparationen einen Punkt streng innerhalb dieses Bandes. Dazu wird keine künftige Uhr zur Festlegung des Abtastzeitpunkts benötigt. Die Präparation einer Bahn mit bekannter Richtung, die Synchronisation und das lokale Seitenbit sind eigenständige Annahmen. Auf jedem dieser beiden nachträglich gewählten Links ergibt das Bit in der kleinen Kugel 0 und in der großen 1. Die Kugelzentren unterscheiden sich ebenfalls. Diese Trennung zweier bekannter Geometrien begründet keine universelle Radiuseichung.

## Dynamik

Zum Zeitpunkt der startbezogenen Abtastung wird der flache Kausalkegel der neuen Stelle durch Intervallrechnung gegen alle 22 alten Ereignisse geprüft. Beide Kanäle ergeben bei beiden Präparationen dieselbe vollständige Vergangenheit {0,1,17,20} und Zukunft {7,8,9,10,21}. Für eine leere neue Sonde 22 ist G₂₂=Σⱼ k₂₂ⱼ wⱼ(Yⱼ−Y₂₂) eine notwendige freie Uhrgleichung. Bei den festgehaltenen archivierten Feldboxen ist G₂₂ in allen vier Fällen strikt negativ. Fügt man eine Quelle ausschließlich für diese neue Uhr hinzu, bleibt zudem die notwendige alte Dichtegleichung D₂₁ verletzt. Die Änderung beträgt etwa −9,46843 für schwer und −9,91726 für leicht. Sie wird aus der Änderung der Intervallkoeffizienten und dem neuen eingehenden Term k₂₂,₂₁(Y₂₁−Y₂₂)² berechnet. Die vier alten Gerätebeiträge ändern diese Differenz nicht.

Bei Neulösung der Innenfelder und Nullquelle gilt ein stärkerer vorhandener Nachweis. Für die identifizierte Ordnung wurde der Zertifikatsindex aus allen 2 240 kragenverträglichen Vergangenheits-/Zukunftspaaren erneut berechnet. Er beträgt 1339. Für schwer und leicht wurde nach der Projektion je ein rationaler Momentnachweis erneut verifiziert. Er schließt eine stationäre freie leere Sonde 22 auf genau dieser Ordnung im gesamten ursprünglichen Fenster [15/32,17/32] aus. Dabei gelten die ursprünglichen Kragen, die vier Gerätekorrekturen und der veröffentlichte Positiv-/Nullsektor. Der Schluss über eine Quelle an der neuen Uhr gilt nur bei festen alten Feldern. Ein gemeinsam neu gelöstes System mit einem an die Materie gekoppelten Apparat bräuchte eine eigene Dynamik und eigene Randbedingungen.

Grundlagen und Einordnung: Im N22-Wirkungszeugen sind die alten Felder und Wirkungswerte bei beiden Kontrollkugeln identisch. Ein zusätzlicher Zugriff auf das Innere eines interpolierten Links ist in diesen Eingaben nicht festgelegt. Der N15-Wirkungszeiger liefert ein Vorbild für einen konkret definierten Eingriff an einem vorhandenen Ereignis. Für eine physische Radiusmessung auf N22 fehlen ein hergeleiteter Materiekontakt und die unabhängige Kalibrierung. Die acht physischen Pilotradien und alle 60 P3-Prüfpunkte stehen auf NOT_RUN.

[Geometrische Ausgangsdaten](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/419) · [N22-Wirkungszeuge](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/420) · [N23-Enumeration und Nachweise](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/822a713cffc778147bd5dc018ef7e0fe95dbf99f/research/rax_cqg/dust_collapse/n23_alle_anbindungen_der_leeren_sonde_v0_1) · [N15-Dichtezeiger](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/822a713cffc778147bd5dc018ef7e0fe95dbf99f/research/rax_cqg/dust_collapse/n15_zeiger_an_der_verklebung_v0_1)

Herkunft.json nennt die Git-Pfade und SHA-256-Werte aller Originaleingaben am Merge von PR 420. Die beiden Prüfpläne wurden lokal vor ihren jeweiligen Auswertungen festgehalten. Das Kugelpaar war bekannt, ein unabhängiger Zeitstempel fehlt. Die Auswahl der beiden Links, der feste Startversatz und der gezielte N23-Abgleich erfolgten nach den ersten Ergebnissen.
