# N12 · Wie weit tragen drei frühe Radien?

**Die quadratische Fortschreibung unterschreitet bei allen zwölf positiven Ziehungen 0,04 % Fehler beim Schrumpfweg.** Die Grenze im Prüfplan betrug 0,1 %. Schon ein Verfahren ohne Gravitationsterm erreicht diese Genauigkeit, wenn es drei sehr präzise frühe Radien bekommt. Ein kleiner Fehler in diesem Zeitfenster ist daher ein schwacher Beleg für ein bestimmtes Kraftgesetz.

## Was war vor der Öffnung festgelegt?

Eine separate Referenzstelle zog zwölf Massen mit Zurücklegen auf dem Raster von 0,15 bis 1,80 in Schritten von 10⁻¹², mischte eine Vakuumkontrolle ein und sicherte Startwert, Generator, Eingaben und Plan durch SHA-256. Der Prognoseteil erhielt nur Kennung und drei auf 10⁻⁹ gerundete Radien zu den Zeiten 0, 1/8 und 1/4. Der [erste GitHub-Commit](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/97f4a153ea9f578864e01c57aff5ced15969a415) hält den Auswerter, die 39 Zeilen mit je drei Vorhersagen und das Prognosesiegel fest. Erst danach erzeugte die Referenzstelle die Ziele für 1/2, 3/4 und 1. Die neuen Massen liegen zwischen rund 0,476 und 1,686, getrennt von den fünf positiven N6-Massen. Die Ziehung deckt das mögliche Intervall nur teilweise ab.

Die Agenten nutzten getrennte Programme und Dateien auf demselben Rechner. Der Generator war über die gemeinsame Ablage grundsätzlich erreichbar. Die Modellfamilie war bekannt. Die Eingaben enthalten bereits Information über die Masse. Die Verdeckung betraf neue Zielwerte. Sie liefert weder eine externe Präregistrierung noch eine externe Replikation.

## Die drei Schätzungen

Mit R₀, R₁ und R₂ in Radiustakten und k = 4, 6, 8 ergibt sich

    Halt ab dem letzten Messwert    H = R₂
    Gleichförmige Fortsetzung       L = R₀ + k (R₂−R₀)/2
    Konstante zweite Differenz      P = R₀ + k (R₁−R₀) + k(k−1)(R₀−2R₁+R₂)/2.

Für das Ziel Z messen wir |Prognose−Z|/(R₀−Z). Dies ist der relative Fehler des gesamten Wegs ab Zeit null. N10 verwendete zwei frühe Messungen und hielt für seine Ruhekontrolle den Anfangswert fest. Hier gilt ein späterer Informationsschluss für alle drei Methoden.

| Methode | Grösster relativer Wegfehler | Annahme |
|---|---:|---|
| Halt | 75,28187 % | Ab 1/4 bleibt der Radius gleich |
| Gerade | 1,12747 % | Mittlere Anfangsgeschwindigkeit bleibt gleich |
| Parabel | 0,03905 % | Mittlere Anfangsbeschleunigung bleibt gleich |

Die Maxima sind auf fünf Nachkommastellen aufgerundet. Alle 36 positiven Zeitvergleiche zeigen den verlangten Vorsprung der Parabel von mehr als 100 Radiustakten gegenüber beiden anderen Schätzungen. Die drei Termine pro Fall sind abhängig. Im Vakuum C12 bleibt die Anzeige bei allen Verfahren exakt zehn. Dort ist der relative Wegfehler undefiniert.

## Unabhängige Gegenrechnung im selben Projekt

Die zweite Implementierung bildet die Lagrange-Gewichte aus den Stützstellen. Sie reproduziert alle 117 Schätzungen exakt. Als nachträgliche Rundungskontrolle variieren wir sowohl die Eingaben als auch das Ziel um je einen halben Takt. Die Abweichung der quadratischen Fehlerbeträge beträgt höchstens 49 Takte. Der Vorsprung bleibt mindestens 299 737 Takte, der relative Fehler höchstens 391 Millionstel. Das schliesst keine Unsicherheit der physikalischen Messung ein.

## Herkunft der Zielwerte und Grenze

Nur die Referenzseite verwendet in Einheiten G = c = 1 die Beziehung

    R(τ)^(3/2) = 10^(3/2) − (3/2) τ √(2M).

Sie folgt für die marginal gebundene Bewegung aus [Gonçalves, Anhang A, Gl. A1 und A5](https://arxiv.org/pdf/gr-qc/0212124#page=23) mit a = 2M und b = 0. Die Auswertung mit 80 Dezimalstellen wird bei allen 78 Radien durch rationale Vergleiche mit beiden Rundungsgrenzen kontrolliert. Das Vakuum ist eine konstante Testanzeige. Die Studie enthält keine Aussage über einen realen Kollaps nach einem Horizontdurchgang. Sie endet vor dem ersten P3-Pilotschnitt.

Für einen eigenen X6-Versuch müsste dieselbe Historie die frühen Radien, die Uhr, eine Masseneichung und eine Dynamik für spätere Werte bereitstellen. Die Quellen der klassischen Ablesungen lassen sich durch das gute Ergebnis nicht ersetzen.
