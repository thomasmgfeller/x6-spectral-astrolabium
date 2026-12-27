# Interne Gegenrechnung · Erste Deckungslücke und Auswahl einer Spitze

Die Vorserie und der [Plan](../Plan.md) waren bekannt. Die Rechnung entstand getrennt von den parallelen Hauptrechnungen. [Programm](test.py) und [Ausgabe](Lauf.txt) verwenden ausschliesslich rationale Eingaben. Die Kontrolle gilt für die folgenden Teilfragen und ersetzt keine externe Replikation.

## N139 · Gegebene Befehle, getrennte Konten

Wir normieren die beiden palindromischen Zeilen D aus N138 durch 128. Für die formale Variable t liefert dreimaliges Verdoppeln der Genauigkeit mit b ← b(2 − Db), beginnend mit dem Kehrwert des konstanten Koeffizienten, den Kehrwert modulo t⁸. Denn 1 − Db wird dabei quadriert. Nach Abschneiden auf Grad sechs sei B das Ergebnis. Dann sind C = DB − 1 und H = DC die beiden Filter der Vorserie. Für Impuls p und Rundungsfehlerfolge e lauten die Zeitwerte pB + Ce und die Befehle pC + He. Die Produkte sind Faltungen. C und H beginnen bei Grad sieben, die Fehler sind also strikt verzögert. Wir runden die Messwerte wie in N134 auf das nächste Vielfache von 2⁻²⁰, bei Gleichstand zum geraden Zähler. Alle weiteren Rechnungen bleiben exakt.

Die Leitung wird aus dem Sendeprotokoll rekonstruiert. Die Eins aus der Präparation gilt als Sendung von B bei −3. Vor jeder Zahlung prüfen wir die Identität

    2 (G_A + G_B) + z_A² + z_B² + Summe der Quadrate aller fliegenden Amplituden = 1.

G ist die kumulierte Gutschrift. Mit f = 1/(1+1024 u²) beträgt ihr Zuwachs (1−f)(1+f)h²/2, mit h aus der orthogonalen Mischung der Vorserie. Bei festem h geht das Verhältnis von Zuwachs zu Kosten u² für u → 0 gegen 1024 h². Beide Grenzwerte bei j=7 übersteigen eins. Das schützt spätere Zahlungen nicht. Der Test vergleicht je Arm G mit der kumulierten Sollarbeit einschliesslich des beantragten Befehls und endet beim ersten Defizit. Das ist eine nachträgliche Diagnose, kein Fernstopp.

Im Protokoll steht links die exakte, rechts die gerundete Messung. A und B bezeichnen defizitäre Arme, 32 bedeutet volle Deckung bis einschliesslich j=31. Gleichsinnig verschiebt sich für 1/5000 die erste exakte Lücke von 10 auf 12. Gegensinnig reicht die neue Entnahme für 49/500 bis zum Ende des Tests. Bei 20 Bits fällt der kleinere gegensinnige Impuls 1/16384 bei 28 aus. Die zusätzlichen Amplituden, Grenzwerte und Wiederholungen des alten Schalters dienen der explorativen Kontrolle. Die Rechnung bewertet ausschliesslich die Paararbeit.

## N137 und N146 · Was ist eindeutig?

Für den alten Schalter und +1/16384 kostet jeder Arm insgesamt W. Die Restregel für Marken ist Teleskopieren der ganzzahligen Überträge. In Einheiten E₀ ergibt sich zusammen 2 floor(W/q). Das liefert sechs und zwei Marken, mit 24 Nachkommabits 98 und 48. Beide Schwellen werden von aussen gesetzt.

Auf der Gabel mit Wurzel r und Spitzen a, b muss die strikte Vergangenheit eines neuen maximalen Punkts nach unten abgeschlossen sein. Neben der leeren Menge, der Wurzel allein und der ganzen Gabel kommen genau {r,a} und {r,b} in Betracht. Nur die letzten beiden werden unter dem Tausch der Spitzen vertauscht. Für alle sechs Beschriftungen testet das Programm die Automorphismen und alle acht Teilmengen. Bei exakt symmetrischer Eingabe kann keine deterministische umbenennungskovariante Regel genau eine Spitze auswählen. Eine Zufallswahl gleicher Wahrscheinlichkeit bei erzwungener Einzelwahl oder eine Erweiterung über beide Spitzen bleibt möglich. Der Test liefert keine physikalische Auswahlregel.
