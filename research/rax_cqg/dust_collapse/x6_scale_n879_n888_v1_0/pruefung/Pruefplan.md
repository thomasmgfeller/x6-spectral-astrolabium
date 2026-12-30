# X6-SCALE N879–N888 · Prüfplan vom 30. Dezember 2026

Vor der systematischen Auswertung. Ausgangspunkt [#691](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/691) auf 6e0e5fc33d18b0de7972dc02b4963f3b52ce6bbe. Variante II mit vorgegebenem Λ = 0. Feste Ordnung, Bewegung in Hilfszeit und Anschluss mit freiem Schieber sind Zusatzannahmen. P3 HOLD. Vorwissen sind N873, der einstufige Impulsleser und das Scheitern der passiven Wiederholung. Die unten genannten N879-Grenzen, die Wahl der Kopplung und die Erwartung einer führenden Verstärkung um etwa 1600 t/5 sind Vorüberlegungen. Keine nachträgliche Anpassung an Daten.

## Kontrolle und einziger Kandidat

N879 prüft unabhängig die aus N876 vermuteten Betragsgrenzen 2,45·10⁻⁹ und 2,29·10⁻⁶ für die Differenzen von Y-Änderung und Y-Impuls zur gemeinsamen Nullbahn bei 0,005. Unabhängige Messfehler von 10⁻⁷ und 10⁻⁵. Nur punktuelle Leser dieses Paars. N880 untersucht in der passiv belasteten Schaltung J_W = p_W²/2 − w″(0) ΔW samt Messfehlern und 10⁻⁸ Rechenfehler. Beide Ergebnisse dienen als Kontrollen. Der Antrieb verwendet weder J noch eine vom Leser gelieferte Entscheidung.

N881 übernimmt die 216 Orte aus N876, alle Startwerte, Gewichte und sechs geteilten Anschlüsse unverändert. 198 Stammorte fest, neun X bei T, Z bei T+0,50, erste U bei T+0,53, W bei T+0,55, zweite U bei T+0,58 und Y bei T+0,60. Schieber je 1000, U-Ausgänge und W,Y je Einheitsträgheit. Lokal am bestehenden W–Y-Kanal sitzt ein idealer geschwindigkeitsabhängiger Wandler mit freier Gegenmasse M=1000, Rotorträgheit 1 und Wärmespeicher. Alle Translationsgeschwindigkeiten, interne Wege und Wärme starten bei null, Rotorgeschwindigkeit Ω bei +10, also Energie 50. Mit Gegenmassengeschwindigkeit c, a=w′−c und b=y′−c sind die zusätzlichen Kräfte und Speicherflüsse

    F_W = −a,   F_Y = −160 a Ω,   M c′ = −F_W−F_Y
    Ω′ = 160 a b,   Wärme′ = a².

Nur Geschwindigkeiten am Anschluss, keine Steuerung von aussen. Der Rotor darf Energie aufnehmen und abgeben. Zulässig sind 0 < Ω < 12 und Wärme < 1. Bewegungs-, Last-, Impuls- und Arbeitsbilanz einschliesslich aller Gegenkräfte sind erforderlich. Die Leistungskopplung ist eine neue mechanische Annahme. Keinerlei Profilvorgabe, externe U-Stütze, zusätzliche Graphdaten oder Information aus der Referenz zur Steuerung.

## N882 · Messung und Nachweise

55 Matrizen mit je 84 Tripeln, alle 296 anwendbaren Fälle einschliesslich Kopien, 16 früherer Ausfälle und transportierter Umbenennungen. Wie N873 gelten A und B mit Z = T+0,50+βt², β = 0, −50, +50, +100, und C mit freiem Z. Bei identischem Z exakte Gleichheit der Ausgänge durch Eindeutigkeit beweisen. In B Vorzeichen beider Richtungen bei gleichem Unterbau trennen. In C die ursprüngliche Frage nach mindestens einem gemeinsamen direkten Elternort entscheiden. Alle Kopplungen samt Rückwirkung aktiv.

Gemeinsames, klassenfreies Referenzexperiment mit konstantem Z im selben aktiven Aufbau. Je Anschluss e gleich eigener Uhränderung abzüglich zeitgleicher Referenzänderung. Die gleiche Spezifikation an W und Y gilt im ganzen geschlossenen Fenster [0,005, 0,010] in Hilfszeit, für jeden Nichtnullversuch. Einheitsträgheit, gleicher lokaler mechanischer Geschwindigkeitszugang, |e| > 4·10⁻⁷ und |e′| > 2·10⁻⁵ mit gleichem Zeichen wie e. Ein Signal invertiert pro Stufe. In C Y positiv bei Ja und negativ bei Nein, W umgekehrt. In B gilt die Z-Richtung für Y. Zusätzlich |e_Y| ≥ |e_W| und |e′_Y| ≥ |e′_W| zu derselben Zeit, damit die wirklichen Kontraste mindestens wiederhergestellt werden. ΔZ bleibt im Betrag über 0,0005 mit richtigem Zeichen. Das ist eine endliche mechanische Signalspezifikation. Ob eine weitere identische Last sie erhält, ist eine eigenständige Frage.

Leser wie N873 nur mit Uhränderung und Referenz, keine Geschwindigkeit nötig. 10⁻⁷ absoluter Anzeigefehler der Änderung, 3·10⁻⁷ Zeitversatz der Referenz, 10⁻⁸ Rechenfehler, Gesamtbudget einschliesslich Näherung höchstens 2·10⁻⁷. Bis einschliesslich ±2·10⁻⁷ neutral, sonst Vorzeichen. Null bleibt neutral. Impulsfehler 10⁻⁵ bei direkter Zusatzablesung, kein Messkanal im Kraftgesetz. Nennpräparation wie N873. Ab Start bis Fensterende Existenz, Eindeutigkeit, strikte Ordnung, innere Gewichte einschliesslich Diagnose, 118/36/2 geschützt und Lastgrenze 25 000 für alle Reaktionen und Eingriffe. Exakte oder nach aussen einschliessende Rechnungen, unabhängige Gegenrechnung und kritische Prüfung.

## N883 · harte Entscheidung

PASS nur bei vollständigem Nachweis der aktiven Regeneration und aller Kontrollen. STOP bei Widerlegung, OFFEN mit Stopp bei fehlender Evidenz. Gesonderter Beschluss vor abhängigen Arbeiten. Ohne PASS N884 bis N887 einzeln NOT_RUN, keine Ersatzversuche. Nur danach bei PASS N884 Synchronisation und Steuerung, N885 Präparations-, Mess- und Speicherfehler, N886 dritte identische Stufe, N887 Zyklus und Rückstellung im belegbaren Umfang. N888 immer mit Rekursionsentscheid und Voraussetzungen eines Skalentests. Kein Folgeblock. Frühere Sperren bleiben in Kraft.
