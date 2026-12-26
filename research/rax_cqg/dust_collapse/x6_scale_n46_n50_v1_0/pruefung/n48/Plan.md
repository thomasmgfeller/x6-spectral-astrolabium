# N48 · Prüfplan vor der Rechnung

Die Eingabe ist die feste N45-Endaufgabe mit sechs gleichen Armen, neun verschiedenen Armpaaren und Grad drei an jedem Arm. Die Wurzel ist optional. Es werden weder Zielgrade noch ein Horizont aus einem Wachstumsprozess abgeleitet. Zu prüfen ist Eindeutigkeit bei Kovarianz unter allen Armvertauschungen und Invarianz der Pfadmasse unter Vertauschen unvergleichbarer Kinder.

1. Erzeuge sämtliche einfachen kubischen Graphen aus den 15 Paaren und bestimme die beiden Bahnen der N45-Vertreter direkt über alle Permutationen. Abbruch der Zweiklassenrechnung, falls die Zerlegung fehlschlägt.
2. Vergleiche gleiche Masse je benannter Realisierung (L) und je Isomorphieklasse (U), jeweils mit gleichverteilten Reihenfolgen. Prüfe Normierung, Präfixkonsistenz, Kovarianz unter Erzeugern und Gleichheit aller Pfadprodukte pro Endgraph exakt. Stimmen die beiden Klassenverteilungen nicht überein, reichen die Bedingungen für Eindeutigkeit nicht.
3. Erfasse an jeder Tiefe die Präfixe beider Träger. Bestimme die erste Trennung der Gesetze über geordnete Stichproben und die Wahrscheinlichkeit, dass die ersten drei Paare ein Dreieck schliessen. Nutze als Gegenrechnung die Dreieckszahl im Endgraphen.
4. Suche am selben Präfix zwei unbenutzte Paare mit denselben Endpunktgraden, von denen nur eines eine kubische Vollendung erlaubt. Ein Treffer widerlegt eine gekapselte Auswahl nach Endpunktgraden mit vollem Träger aller Endgraphen und Reihenfolgen. Prüfe als Negativkontrolle, ob gleiches Gewicht für jede noch vollendbare Wahl pfadunabhängig ist. Ein Scheitern grenzt nur diese Regel aus.

Alle Vergleiche erfolgen rational mit der Python-Standardbibliothek. Der Vergleich zweier bedingter Masse ist eine Identifizierbarkeitsprüfung. Das Ergebnis kann keine physische Freigabe begründen.
