# SW34 · Zwei verschiedene Zählerschwellen reichen nicht

[Prüfplan](Pruefplan.md) · [Suchprogramm](kritik.py) · [Ergebnisse](kritik.json)

**Gegenbeispiel ohne Defekt.** Auf der anfangs entladenen START-Leitung beginnt ein 3-ns-Impuls bei 4,50 ns. Verglichen werden dieser Impuls allein und derselbe Impuls mit einem zweiten ab 7,74 ns. H und W schalten bei 250 mV. Z1 und Z2 liegen an den entgegengesetzten Enden der zulässigen Schwellen. Zeitfehler null.

| Beobachtung | Ein Impuls | Zwei Impulse |
|---|---:|---:|
| Steigende Querungen bei 250 mV, ns | 4,638937 | 4,638937 und 7,808130 |
| H und W, je eine Marke in ns | 5 | 5 |
| Z1 bei 225 mV | 1 | 1 |
| Z2 bei 275 mV | 1 | 1 |

Beide echten START-Flanken liegen im Fenster [2,8) ns. Die Zeit unter der jeweiligen Schwelle beträgt beim Paar nur 0,131066 ns und 0,211340 ns. Die beiden Zähler sehen je zwei steigende Querungen am Komparator, speichern jedoch nur eine. Die 2-ns-Sperre allein wäre bereits abgelaufen. Eine stabile, doppelt ausgelesene Eins ist in beiden Fällen korrekt nach Zählerregel. Bei einer Aufnahme mit einer ID und sonst identischen Leitungen, Ruhezeiten und Quittungen erhält der Prüfer denselben vollständigen Datensatz. Die zweite Flanke ist sogar bei gegenläufigen Zeitfehlern von −0,5 und +0,5 ns unsichtbar. Dann lauten die beiden akzeptierten Marken 4 und 5 ns.

## Unabhängige Rechnung

Das Programm benutzt nur die Standardbibliothek und rechnet mit 48 Dezimalstellen. Für die beiden Rechtecke aus Ruhe gelten ein Leitwert von 40,2 mS, ein Endwert A = 20000/40,2 mV und eine Zeitkonstante τ = 8/40,2 ns. Sei s der Abstand der Quellenstarts in ns. Für s ≤ 3 bleibt die Quelle zusammenhängend hoch. Sonst ist der Spitzenwert P = A (1 − exp(−3/τ)) und der Tiefpunkt B = P exp((3−s)/τ). Für eine Schwelle q mit B < q ergeben sich relativ zum ersten Quellenstart

- der fallende Durchgang bei 3 + τ ln(P/q),
- der zweite Anstieg bei s + τ ln((A−B)/(A−q)).

Ihre Differenz bestimmt die Tiefzeit. Bei B ≥ q fehlt die getrennte Tiefphase. Die Entscheidungsfunktion erhält nur die beiden Markenlisten, Zählerstände und den Leitungstyp. Sie prüft den lokalen Vergleich für die hier betrachteten Fälle mit höchstens einer gespeicherten Marke je Zeitpfad. Die Referenz dient ausschliesslich dem nachgelagerten Vergleich. Die vollständige Systemprüfung erfolgt getrennt.

## Suche und Kontrollen

Das Raster variiert s von 3100 bis 3380 ps in 1-ps-Schritten. Die Tabelle nennt diejenigen Rasterpunkte, an denen der nominelle Bezug zwei Flanken und die Aufzeichnungen übereinstimmend nur eine melden. Der erste Quellenstart bleibt bei 4,50 ns.

| Z1/Z2 in mV | Quellenabstand in ps | Anzahl |
|---|---:|---:|
| 225/225 | 3137–3330 | 194 |
| 250/250 | 3137–3298 | 162 |
| 275/275 | 3137–3267 | 131 |
| 225/275 | 3137–3267 | 131 |

Das Raster liefert Beispiele, keine Häufigkeiten oder exakten Intervallgrenzen. Der einzelne Innenpunkt bei 3240 ps genügt zur Widerlegung.

- Bei 6 ns Abstand widersprechen beide Zähler den Zeitpfaden. Ein überlappendes Paar bei 2 ns erzeugt nur eine Referenzflanke.
- Bei 3,30 ns sperrt im gemischten Schwellenfall allein Z2 mit Stand zwei. Ein stabiler Unterzählfehler nur dieses Zweigs vor der Auslesung verdeckt den Konflikt. Bei 3,34 ns zählen beide korrekt zwei.
- Bei 3,15 ns und 225/230 mV fällt der Verlauf zwischen den Pulsen unter 250 mV, aber unter keine der beiden Z-Schwellen. Selbst eine auf null verkürzte Tiefzeit erzeugt dort keine zweite Komparatorflanke.
- Auf jedem Datenport erzeugen Quellenstarts bei 22,50 und 25,74 ns dieselbe Kollision im gültigen Takt. Verschiebung des Paares um 6 bzw. 56 ns führt über die 30-ns-Taktgrenze bzw. die 80-ns-ID-Grenze. Diese beiden Stressfälle liegen ausserhalb der regulären Offsetreserve und werden separat ausgewiesen.
- Auch die START-Fensterprüfung allein hat eine Grenze. Querungen bei 1,838937 und 2,188937 ns in zwei getrennten Einpulsläufen ergeben beide die Marke 2 ns. Die erste ist ein fehlerhafter START, die zweite liegt im Fenster.

Alle Aussagen betreffen das elektrische Ersatzmodell. Die Kollision mit zwei intakten Zählern benötigt weder einen Fehler der Verwahrung noch eine Störung beim Löschen. Sie belegt keinen Laborbefund.
