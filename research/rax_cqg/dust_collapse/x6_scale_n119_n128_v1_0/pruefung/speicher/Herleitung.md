# N119–N121 · Wie viel kann ein lokaler Speicher leisten?

Ein gespeicherter Impuls kann nach drei Schichten die andere Station und nach sechs Schichten seine Quelle erreichen. In diesem Versuch bleibt die Summe aller normierten Energien erhalten. Das löst die Frage nach der rechtzeitigen Stützkraft aus N110 noch nicht.

## N119 · Welche Grösse wird gespeichert?

Wir übernehmen die beiden Stationsketten A und B, ihre lokalen Schritte und die Querwege mit Laufweite drei aus [N109–N111](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/14990cc30f98a7f21a3797430b3a280a814a8481/research/rax_cqg/dust_collapse/x6_scale_n109_n118_v1_0/pruefung/rand/Herleitung.md). Die folgende Ersatzregel benutzt die dortigen rationalen Mischkoeffizienten. Sie ist eine zusätzliche skalare Dynamik auf diesen Wegen. Der Oszillator aus N103 hatte dagegen zwei Phasenraumkoordinaten je Weg und eine zusätzliche Drehung. Eine Ableitung der neuen Regel aus der X6-Wirkung fehlt.

Pro Station i und Schicht t ab null bezeichnen z den lokalen Speicher vor dem Kontakt, u die ankommende Amplitude und y die auslaufende Amplitude. Der Index t zählt Schichten. Die Bezeichnung z für den Speicher ist unabhängig vom Faktor z der alten Wirkung. Wir wählen vor allen Versuchen

    a = 3/5, b = 4/5, z_A(0) = z_B(0) = 0,
    z_i(t+1) = a z_i(t) + b u_i(t),
    y_i(t)   = −b z_i(t) + a u_i(t).

Die Werte einer Station werden am gleichen Ereignis gemischt. Nur der Speicher geht zum eigenen Folgeereignis. Kein zweiter Ort der gleichen Schicht muss zuvor ausgelesen werden. Die Fortschreibung verwendet weder einen Horizont noch zukünftige Eingaben. Der lokale Kontakt ist umkehrbar, seine inverse Matrix ist die transponierte. Verloren gehen Informationen erst, wenn man Ausgänge verwirft.

## N120 · Unbekannte Folgeimpulse

Im offenen Versuch sind beide Eingänge von aussen vorgegeben, und die Ausgänge verlassen das System. Für einen Arm folgt durch Einsetzen

    z(t) = b Σ_{j=0}^{t−1} a^(t−1−j) u(j),
    |z(t)| ≤ 2 U (1 − a^t),
    |y(t)| ≤ U [3/5 + (8/5)(1 − a^t)]     für |u(j)| ≤ U.

Der leere Anfang liefert z(0) = 0. Gleichgerichtete frühere Eingaben der Grösse U erreichen die erste Grenze. Ein entgegengesetzter aktueller Impuls erreicht dann auch die zweite. Die scharfen zeitunabhängigen Faktoren betragen somit 2 und 11/5. Beide Arme sind im offenen Versuch getrennt. Ein einzelner Einheitsimpuls bei t = 0 bewirkt y(0) = 3/5 und y(t) = −(16/25) a^(t−1) für t ≥ 1. Der Speicher klingt geometrisch ab. Die abgeführte Energie bleibt im Ausgang enthalten.

### Was geschieht am offenen Ende von N110?

Betrachte jede sofortige endgültige Entscheidung aus dem lokalen Zustand und allen bis dahin beobachteten Daten. Zwei identische Eingangsfolgen bis A₁₄ geben per Induktion denselben Entscheidungswert c. Im ungeschalteten Beispiel von N110 verlangen die Enden bei Schicht 16 bzw. ab 18 die normierten Lasten 737953/2048 bzw. 0. Beide erlauben selbst am Ort 14 das gleiche Signal «weiter». Die Dreiecksungleichung ergibt

    max(|c|, |c − 737953/2048|) ≥ 737953/4096.

Der Mittelpunkt erreicht diesen Fehler für alle fünf tabellierten Lasten in H/(zk), sofern die Ausgabe frei wählbar ist. Auch für den späteren Schalter B₃ bleibt der Fehler bei A₀ für σ = +1 mindestens 81/10240000 in H/z. Diese Grenzen gelten für die alten Ziele. Eine Bindung des Ausgangs an eine reale Stütze könnte die Ausgabe weiter einschränken. Die drei Schichten Verzögerung beim nachträglichen Verbuchen in N110 und die Laufweite eines Querweges sind verschiedene Sachverhalte.

## N121 · Wohin fliesst die Energie?

Wir setzen E(x) = x²/2 in normierten Modelleinheiten. Aus a² + b² = 1 folgt an jedem Kontakt

    E(z(t+1)) − E(z(t)) = E(u(t)) − E(y(t)).

Mit e = (u+y)/√2 und f = (u−y)/√2 erhält man e = √2 (z(t+1)−z(t)), f = (z(t+1)+z(t))/(2√2). Das Produkt e f ist genau die übertragene Energie je Schritt. Diese Bilanz definiert ein verlustfreies diskretes Speicherelement. Eine Zuordnung von e und f zu tatsächlicher Kraft und Bewegung wäre eine weitere physikalische Annahme.

**Offen.** An jedem Schnitt nach T Kontakten je Arm gilt

    Σ_i E(z_i(T)) + Σ_{i,t<T} E(y_i(t))
      = Σ_i E(z_i(0)) + Σ_{i,t<T} E(u_i(t)).

Eine Quelle muss den Zufluss bereitstellen, ein Empfänger den Abfluss aufnehmen. Ein Stopp mit Restladung verlangt deren Verbleib im Speicher oder eine explizite Ausleitung. Bei dauerndem Antrieb kann der kumulierte Zufluss unbeschränkt wachsen.

**Geschlossen.** In einem getrennten Versuch kommt jeder Ausgang drei Schichten später am Gegenarm an. Ein Zustand enthält z_A, z_B und zwei Leitungen zu je drei Plätzen, ältester Wert zuerst. A liest den Kopf von B→A, B jenen von A→B. Nach jedem Kontakt rücken beide Leitungen vor, und die neuen Ausgänge gehen an die jeweiligen Enden. Das Fortschreiben ist das Produkt aus zwei orthogonalen Mischungen und einer Permutation. Die Summe von E über **alle acht Plätze** bleibt für beliebig viele Schritte erhalten. Auch der Abstand zweier Zustände bleibt erhalten. Das ist neutrale Stabilität, eine Rückkehr zur Ruhe folgt daraus nicht.

Die Leitung B→A startet mit (1,0,0), A→B mit (0,0,0). Zusammen mit den leeren lokalen Speichern beträgt die Anfangsenergie 1/2. A erhält bei t = 0 den Impuls 1. B erhält bei t = 3 den Wert 3/5. A erhält bei t = 6 den Rücklauf 9/25. Diese Rückwirkung läuft vollständig über die Querwege. Von leeren Leitungen und Speichern aus gäbe es ohne Quelle keine Anregung. Die anfängliche Leitungsbelegung ist eine Randbedingung.

**Grenze der Bilanz.** Die Kopplung ist fest. Im geschlossenen Versuch gibt es nach der Präparation weder einen Umschaltvorgang noch ein externes Eingangssignal. Der offene und der geschlossene Versuch werden getrennt aufgebaut. Für die alte Konfiguration bleiben die 28 Zeitlasten, die vier Gewichtsreaktionen bei Einbezug der Stammwirkung und der optionale Schalter aus N110 ohne mechanisches Modell. In einer erweiterten Bilanz bräuchte man ihre Energieänderungen, die Arbeit an den Stationen und die Kosten der Ansteuerung. Die neue Abbildung enthält keine Bewegungsgleichung für diese Freiheitsgrade und keine Kopplung an die alten Zeitfelder. Ihre Beiträge werden daher nicht als null verbucht. Physikalische Gesamtbilanz und Stabilisierung der alten Zeitgleichungen durch diesen Speicher bleiben offen.

## Nachrechnung

[test.py](test.py) verwendet rationale Arithmetik. Es prüft alle 9 840 nichtleeren Eingangsfolgen bis Länge acht über {−1,0,1} je identischer skalarer Regel inklusive der scharfen Grenzen. Es kontrolliert die 64 Einträge der Gram-Matrix der geschlossenen Abbildung, 384 Schnitte aus acht Basiszuständen, die ersten Rückläufe und die Fehlergrenzen aus den übernommenen N110-Zielen. Die allgemeinen Schranken folgen aus den Gleichungen oben. [Laufprotokoll](Lauf.txt)
