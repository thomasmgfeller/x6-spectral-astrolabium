# Entscheidung nach N36 bis N39 · Prüfplan N40

Die geschlossene, selbst geometriewählende Weiterentwicklung wird nicht als gelöst vorausgesetzt. Das Elternhindernis besteht, N39 liefert keine Auswahl. Dieser Teil des ursprünglichen Ziels bleibt ausgesetzt. Für das offene Modell hat N38 die lokalen Gleichungen auch bei vertauschter Geburtsreihenfolge bestätigt. Daher begrenzter Dauertest der N37-Regel auf der festen Kette, ohne wechselnde Anfangslasten.

* t=(0,1,2,3) und p=w(32,−16,2,1), w aus {1/16,1/8,1/2}. Langläufe über 128 Schritte je Basis und allen 16 Ecken der Impulsbox mit relativer Störung jeder Komponente um ±1/64 ihres Betrags. Prüfe einen analytischen Bereich für unbegrenztes Weiterlaufen über die Erhaltung der Impulssumme.
* Unabhängig davon ändere genau eine der vier Anfangsuhren um ±10 hoch −k, k=2,4,6, mit N37-Basisimpulsen. Maximal 16 Schritte, bei singulärer Bestimmung, Zeitordnungsfehler oder Gewicht ausserhalb (0,1) sofort stoppen. Exakte Ganzzahlbrüche, bei mehr als 8192 Bits Zähler oder Nenner gesonderter Ressourcenstopp. Keine Anpassung. Analysiere die Linearisierung der Uhrregel.
* Direktkontrolle der freien Gewichte, aller abgeschlossenen Reaktionen, offener Ableitungen und beider Bilanzen pro Schritt. Nutze ausschliesslich den aktuellen Rand. Variiere den Rechenhorizont zur Präfixkontrolle. Keine räumliche Verfeinerung, keine physische Masse oder langfristige Aussage aus blossem Testbestehen.

## Nachtrag nach dem ersten Lauf

Bei zwei der 24 Uhrenstörungen griff die 8192-Bit-Grenze nach sieben Schritten (jüngste Uhr, ±10⁻⁶). Behalte den Lauf und teste diese beiden Fälle nochmals mit 65536 Bits und sonst identischen Kriterien. Geänderte Resultate separat ausweisen.
