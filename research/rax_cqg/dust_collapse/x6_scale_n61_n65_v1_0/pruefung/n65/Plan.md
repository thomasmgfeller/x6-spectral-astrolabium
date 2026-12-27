# N65 · Prognose vor der Erzeugung der Prüfpaare

27. Dezember 2026. Die 64 Fälle von N62 sind bekannt. Die vier offenen Uhren der synchronen N59-Präparation mit Fünferprofil 112222 werden mit den Anlauflücken d, r·d, s·d untersucht. Die Zusatzannahmen r,s sind Eingaben. Wir prognostizieren die Zahl aller zulässigen Wege ab Schicht vier für neue Anfangszustände. Keine Wahl eines Weges und keine Aussage über physikalische Zeiten.

## Eingaben und Prognose

Sei H die kleingeschriebene 40-stellige Git-ID des ersten auf GitHub veröffentlichten Commits mit diesem Plan. Für Gruppen A bis E und j von 0 bis 7 verwende SHA-256 der ASCII-Zeichenfolge H gefolgt von Gruppenbuchstabe und Dezimalziffer ohne Trenner. Die ersten und zweiten vier Bytes, je als vorzeichenlose ganze Zahl in Big Endian, liefern für r und s je einen Versatz ((Z mod 10001)−5000)/1000000. Addiere sie zu folgenden Zentren. Keine Neuziehung. Prüfe auf Überschneidungen mit dem Raster und auf Duplikate. Bei Überschneidung betroffene Fälle offen lassen.

| Gruppe | Zentrum (r,s) | erwartete Anzahlen ab Schicht 4 bis einschliesslich erster leerer Schicht |
|---|---|---|
| A | (1/4,1/4) | 2 3 1 2 1 0 |
| B | (1/4,1/2) | 2 2 1 2 1 0 |
| C | (1,1) | 2 3 1 2 0 |
| D | (2,2) | 0 |
| E | (3/8,3/8) | 2 3 1 2 0 |

A–D prüfen lokale Beständigkeit um bekannte Zentren mit getrennten, einfach bzw. mehrfach belegten Schichten. E ist eine riskantere Interpolation in einer Zelle mit vier verschiedenen bzw. teils übereinstimmenden Randbefunden. Wir erwarten dort wie an beiden Ecken mit r=1/2 einen Weg bis Schicht sieben und keinen bis acht. Hypothese für jede Gruppe ist vollständige Übereinstimmung aller acht Folgen. Jede abweichende Folge widerlegt die jeweilige Prognose. Keine statistische Unabhängigkeit unterstellen.

## Auswertung

N62/test.py dieses Commits liefert one(4r,4s) mit rationalen Eingaben. Prüfe zuerst das ursprüngliche Raster gegen sein Laufprotokoll und insbesondere N59 (C ohne Versatz) und die Leerprobe D ohne Versatz. Bei Kontrollfehler Prüfung anhalten. Strikte Zeitordnung, 0<w<1 und Freigabe wie N62. Alle Zweige bis zur ersten leeren Schicht, maximal 24. Bei untrennbaren Intervallen oder Erreichen der Obergrenze Fall als offen melden. Ohne vollständige acht Entscheidungen kein bestätigtes Gruppenergebnis. Erhalte abweichende Resultate und veröffentliche alle Eingaben und Ausgaben. Dies ist ein interner bedingter Test der Übertragung auf neue Startdaten mit demselben Rechenkern. Eine autonome Wahl der Ausgangsgeometrie ist nicht verfügbar.
