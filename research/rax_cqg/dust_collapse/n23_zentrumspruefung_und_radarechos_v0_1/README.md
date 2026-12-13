# CST-DUST · N23-Zentrumsprüfung und Radius aus Laufzeiten

Ein statisches Kugelzentrum am Schwerpunkt der 19 positiven N23-Ereignisse widerspricht auf beiden stationären Zweigen aus PR 423 den archivierten Innen- und Aussenmarken. Die Schranken gelten für jede mit den Uhren verträgliche flache Einbettung. Eine andere geometrische Kontrolle rekonstruiert den Radius aus Laufzeiten an einer ruhenden Station. Dazu erhält die Auswertung je Puls zwei getrennte Empfangszeiten. Diese zusätzlichen Echos sind im N23-Archiv bisher ungemessen.

## Ergebnisse je Randpräparation

R bezeichnet den Modellradius bei Uhr 1/2. Die Ortsangaben stehen in normierten Einheiten mit Lichtgeschwindigkeit eins. Alle angegebenen Schranken sind nach aussen gerundet.

| Notwendige Bedingung | Schwer | Leicht |
|---|---:|---:|
| Untergrenze für jede statisch zentrierte Kugel mit den alten Marken 1, 15, 17 und 18 | R > 1,2349 | R > 1,2410 |
| Obergrenze bei Zentrum im Schwerpunkt der 19 positiven Gewichte | R < 0,49981 | R < 0,46279 |
| Mindestabstand eines möglichen Zentrums von diesem Schwerpunkt | > 0,7351 | > 0,7783 |
| Grösste Radiusobergrenze aus positivem Teil, negativem Betragsteil oder Gesamtbetrag des Wirkungsstroms als Schwerpunkt auf einem frühen Uhrschnitt | R < 0,51076 | R < 0,49784 |
| Notwendige früheste Uhr für eine Aussenmarke genau gegenüber Ereignis 17, soll sie von einem alten Ereignis kausal erreichbar sein | u > 0,8517 | u > 0,8586 |

Das frühe Fenster endet bei 17/32 = 0,53125. Eine genau gegenüberliegende Aussenmarke kann dort keine kausale Nachricht aus dem alten N23-System empfangen. Bei einer beliebigen erreichbaren äusseren Marke beträgt der Winkel zu 17 am gleichen statischen Zentrum weniger als 136°. Die bisherigen Aussenmarken 17 und 20 schliessen selbst weniger als 0,78° ein. Das Nullgewicht der Sonde 22 setzt kein zusätzliches Seitenbit voraus.

## Radiusrekonstruktion ohne Ortsangabe des Zentrums

Ein ruhender Empfänger sendet in eine Kugel mit ruhendem Zentrum. Der Radius schrumpft über den gesamten Versuch linear. Jeder erfolgreiche Strahl liefert ein zeitlich getrenntes sofortiges Rücksignal vom nahen und vom fernen Schnittpunkt. Die Auswertung erhält die Sendeuhren und die vier, sechs oder acht Empfangsuhren. Sie braucht weder die Strahlrichtungen noch die räumlichen Koordinaten der Station oder der Kugelmitte.

| Kontrolle | Ergebnis |
|---|---|
| Ein Puls, bekannte Schrumpfrate | Dieselben zwei Empfangszeiten des ersten Pulses erlauben bei einer anderen Kugelmitte auch den doppelten Radius. |
| Zwei Pulse, bekannte Rate 1/8 | Auf beiden Präparationen für R = 10, 1024, 2048 rekonstruiert. Bei einem beliebigen Fehler von höchstens 0,001 je Empfangsuhr liegt der relative Radiusfehler in allen sechs Fällen unter 0,59 %. |
| Drei Pulse, unbekannte konstante Schrumpfrate | 18 Fälle mit zwei Präparationen, drei Radien und den Raten 1/10, 1/8 und 1/6. Bei gleichem Uhrfehler beträgt die höchste zertifizierte relative Radiusabweichung weniger als 4,282 %. |
| Vierter Puls | Die ersten drei Laufzeitprodukte sagen das vierte voraus. Alle 18 simulierten vierten Pulse erfüllen den Test. Verschiebt man ausschliesslich das vierte Nahecho um +0,5, fällt die Kontrolle in allen 18 Fällen durch. |
| Zu kurzer zeitlicher Abstand | Bei R = 1024 und Sendeabstand 1 kann die Krümmung der Produktkurve unter dem angenommenen Uhrfehler auf beiden Präparationen nicht gegen null abgegrenzt werden. |

Die Fehlergrenzen beschreiben die geprüften Fälle mit exakten Sendezeitpunkten. Der Zwei-Puls-Test verwendet Sendeabstand 1. Beim Test mit unbekannter Rate wurden bewusst zwei längere Messpläne benutzt, Abstand 6 für die kleine Kontrolle und derselbe Abstand 64 für beide grossen Radien. Die Auswertung kennt den Messplan aus den Sendeuhren. Sie bekommt den Sollradius und die Sollrate zur Rekonstruktion mit drei Pulsen nicht übergeben.

Die Gegenstände mit R = 1024 und R = 2048 reproduzieren bei Rate 1/8 sämtliche frühen Vergleichssignale der jeweiligen Kugelfamilie aus PR 423. Ihre simulierten Fernsignale treffen erst lange nach dem letzten Archivereignis ein. Auch die zusätzlichen Raten und die Fortführung derselben Kugelgestalt über diese langen Zeiten sind Modellannahmen. Die eigene Bewegung der Stauboberfläche, ein rückstrahlender Materierand, eine geeignete Stationsweltlinie und eine physische Längeneinheit müssen für eine Anwendung aus der Dynamik oder aus unabhängigen Messungen folgen. Der physische Arealradius und die unabhängige positive Masseneichung sind offen. Acht physische Pilotradien und 60 P3-Prüfpunkte stehen auf `NOT_RUN`.

## Offline-Reproduktion

Im entpackten Archiv mit Python ab 3.10 ausführen.

```sh
sha256sum -c SHA256SUMS
python3 -B pruefen.py
```

Der Prüfer kontrolliert die eingebetteten Quelldateien, rechnet PR 423 mit seinen Vorgängern nach und vergleicht das neu berechnete Register byteweise mit `Ergebnisse.json`. Alle Zertifikate verwenden rationale Uhr- und Gewichtsintervalle. `Herleitung.md` erläutert die Schlüsse. `Herkunft.json` dokumentiert Eingaben und Modellannahmen. [Referenz auf GitHub, PR 423](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/423).
