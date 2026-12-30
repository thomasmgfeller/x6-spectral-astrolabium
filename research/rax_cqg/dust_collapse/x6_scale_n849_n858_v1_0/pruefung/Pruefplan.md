# N849 · Zeitliche Auslese bei gleicher Anfangsuhr

Interne Festlegung am 30. Dezember 2026 vor der systematischen Rechnung. Basis ist PR #688, 5e475011e3e5facfe344539039828573497d8aeb. Die Vorzeichen −, +, + der Anfangsbeschleunigung sind aus einer explorativen Überlegung bekannt. Sie motivieren die kurze Messdauer und die Richtung des Tests. Sie belegen kein Zeitfenster. Keine externe Präregistrierung.

## Ein Versuch für alle Eingaben

Variante II, Λ = 0 vorgegeben. Stämme und Zusatzanschlüsse wie N840. Zwei gehaltene Stämme zu 99 Orten, neun freie X bei T und ein freies Z bei T+1/2. Alle Geschwindigkeiten null. Z hat die drei verschiedenen gewählten X und die beiden C-Enden r als unmittelbare Eltern. Alle 55 Matrizen und alle 84 Dreiermengen je Matrix einschliesslich gleicher Kopien. Ausschluss allein bei redundanter direkter C-Kante. Alle 296 anwendbaren Eingaben einschliesslich der 16 ohne freie stationäre Lösung müssen bestehen. Die Zielklasse Ja bedeutet mindestens einen gemeinsamen unmittelbaren Elternort der drei X.

N850 prüft die einheitliche Gewichtsvariation ohne externe Einstellung anhand des Zielbits. Identische externe Vorgaben sind erforderlich. Unterschiedliche abgeleitete Gewichte sind offenzulegen, auch wenn sie selbst das Bit verraten. N851 verwendet ausschliesslich für die Prüfung die Hilfsmechanik t″ = R aus N590 mit gehaltenen Stämmen wie N847, einschliesslich aller Rückwirkungen. Die Hilfszeit λ ist keine hergeleitete physikalische Uhr.

## Vorab festes Fenster und Fehlerkontrolle

Gemessen wird allein die Differenz d = tZ(λ) − tZ(0) im **geschlossenen Fenster [1/200, 1/100]** der Hilfszeit. Der Leser erhält weder Gewichte noch Ortsnamen, Auswahl, Graph, Klasse oder Beschleunigung. Für jede Zeit im Fenster müssen alle Nein-Fälle d < −1/2000 und alle Ja-Fälle d > 1/2000 erfüllen. Damit ist selbst bei additivem Gesamtfehler der Differenz bis 1/2000 das Vorzeichen eindeutig. Die Zeit darf innerhalb des Fensters beliebig sein. Keine Wahl eines günstigen Zeitpunkts. Die Dauer ist als kurzer Test der Startbewegung gewählt, ohne Optimierung.

N852 verlangt auf [0, 1/100] Existenz, Eindeutigkeit, strikte Zeitordnung, 0 < w < 1, Schutz der 118 frühen Reaktionen, der 36 Ziele und beider p sowie |R| ≤ 25 000 überall. Belege durch exakte oder nach aussen gerundete Einschliessungen mit unabhängiger Gegenrechnung und kritischer Prüfung, einschliesslich Kopientausch und Transport der Zusatzanschlüsse. Keine punktweise Simulation als Nachweis.

## N853 · Verbindliche Entscheidung

PASS ausschliesslich bei vollständigem Nachweis aller obigen Bedingungen für alle 296 Fälle im Hilfsmodell. Andernfalls STOP, bei unzureichender Evidenz ausdrücklich offen und ebenfalls STOP. Keine Anpassung von Fenster, Schwellen, Präparation oder Fallmenge. Beschluss nach Gegenprüfung getrennt festhalten. Davor keinerlei abhängige Arbeit. Nur nach PASS folgen N854 lokale Auslese, N855 Robustheit, N856 Weitergabe und N857 Energie-, Informations- und Rückwirkungsbilanz, soweit begründbar. Sonst alle vier NOT_RUN. N858 immer mit Grenzen und Einzelstatus. Alle früheren Sperren und P3 HOLD bleiben bestehen.
