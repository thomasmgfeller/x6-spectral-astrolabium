# N158 · Weshalb genau 18 Spitzen erforderlich sind

[Programm](test.py) · [Protokoll](Lauf.txt) · [Fragestellung N154](../auswahl/Herleitung.md)

Die drei Kandidaten und das Gleichungssystem aus N154 waren bekannt. Diese interne Gegenrechnung verwendet einen eigenen Zählweg ohne Einlesen der Matrizen oder des ersten Prüfprogramms. Die Klasse sind nichtnegative ganzzahlige Vielfachheiten für Elternränge 5 bis 9 bei denselben alten Lasten und stationären Gewichten.

Für die Zeilen und Spalten sind die gewichteten Randsummen r = (82,172,270,188,98) vorgegeben. Jeder Summand gᵢⱼ = 4(i+j)−11 hat Rest eins bei Division durch vier. Für die Anzahl nᵢ der Spitzen mit erstem Elternrang i gilt daher

    ⌈rᵢ/(4i+25)⌉ ≤ nᵢ ≤ ⌊rᵢ/(4i+9)⌋,    nᵢ ≡ rᵢ (mod 4).

In jedem Intervall bleibt genau eine Zahl. Schon vor der Suche stehen die Zeilenanzahlen (2,4,6,4,2) und damit die Gesamtzahl 18 fest. Die zentrierten Momente Σⱼ (j−7) Mᵢⱼ = [rᵢ−(4i+17)nᵢ]/4 ergeben (2,2,0,−2,−2). Analog gelten beide Bedingungen für die Spalten. Zusammen sind sie äquivalent zu den geforderten gewichteten Randsummen, da die Anzahl bereits erzwungen ist.

Der Prüfer füllt die Zeilen von 9 bis 5. Er erzeugt alle aufsteigend sortierten Multimengen der geforderten Länge und des richtigen Moments. Jede Belegung kommt dadurch genau einmal vor. Nach Einfügen der Zeile i muss in jeder Spalte die offene Anzahl c ≥ 0 sein. Das offene zentrierte Moment t muss zwischen −2c und (i−8)c liegen, weil die verbleibenden Ränge zwischen 5 und i−1 liegen. Diese Schranke entfernt keine mögliche Fortsetzung. Bei i = 5 lässt sie ausschliesslich c = t = 0 zu.

Einschliesslich des leeren Anfangs bleiben auf den sechs Stufen **1, 2, 3, 3, 3, 3** Belegungen. Erst am Ende wird die Symmetrie geprüft. Alle drei Lösungen sind symmetrisch und haben verschiedene M₈₈. Der [Automorphismusbeweis aus N155](../wachstum/Herleitung.md) gilt auch für III, weil die positiven Randsummen in allen Zeilen und Spalten insbesondere beiden alten Enden Nachfolger sichern. Für III folgt 2 · 4! · (3!)² = 1 728. Der Vergleich im Protokoll ist nach M₈₈ geordnet, also I, III, II.
