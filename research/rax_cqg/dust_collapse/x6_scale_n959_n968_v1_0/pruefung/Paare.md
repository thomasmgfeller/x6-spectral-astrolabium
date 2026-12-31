# N962 · Was eine Nullanzeige verrät

[Programm](paare.py) · [Alle 296 Antwortzeilen](paare.json) · [Bilanz](Budget.md) · [Mechanik](Kraft.md)

## Vollständigkeit

Die vier linken oberen Einträge aus {0,1,2,3} bestimmen die fünf restlichen Einträge durch Zeilen- und Spaltensumme drei. Nach Ausschluss negativer Einträge bleiben 55 Matrizen. Aus den neun einzeln indizierten Kanten je Matrix werden alle 84 Dreierkombinationen in Reihenfolge des früheren Prüfdatensatzes gebildet. Sobald eine Kante die dritte Zeile oder Spalte berührt, ist das Tripel für diese Aufgabe ausgeschlossen. Für die übrigen zählt jede gemeinsame Zeile und jede gemeinsame Spalte einen Elternteil. Das ergibt 232, 48 und 16 Eingaben mit 0, 1 und 2 gemeinsamen Eltern.

Jede Zeile in assignment_rows hat 45 Zeichen. Die fünf Ansteuerungen sind freie Antwort, Null, −50, +50 und +100. Innerhalb jeder Gruppe von neun durchläuft die zweite Verbindung direkt, offen, gekreuzt, dann wechselt die erste in derselben Reihenfolge. Jede Kreuzung kehrt das Vorzeichen um. Bei Unterbruch liefert C null. Der Vergleich mit den überlieferten Kontaktprofilen, den elastischen Pulsen und den unabhängigen Geschwindigkeitsintervallen ergibt 2 368 positive, 8 584 neutrale und 2 368 negative Ausgänge. Die Dauer- und Zustandshüllen aus N960 und N961 gelten einschliesslich des offenen Zweigs für jede dieser Zuordnungen und kontinuierlich über die Fehlerboxen. Es sind keine statistischen Wiederholungen.

## Zwei Paarvergleiche

Für die freie synchrone direkte Teilfamilie gleiche Hebel 1000, gleiche Kontakte, C in Ruhe und h anfangs null, R im Ursprung in Ruhe. Beim Vergleich je eines Ja mit einem Nein bleiben alle nicht zur Eingabe gehörenden Daten einschliesslich Raten, Marken und Verzögerungen gleich. In jeder der beiden Präparationen vergleichen wir alle 64 × 232 = 14 848 Kombinationen. Beispiel 003120210/64 und 012111210/13.

1. B in Ruhe bei null. Aus [N942](wiederlesen.json) folgt σq₂ ≥ L > 1,22·10⁻⁶ für das Antwortvorzeichen σ. An t₂ haben beide Moden den Anfangswert q₂ und das Anfangstempo u₂. Für beide ist σ(a q₂+u₂) positiv, da a L > |u₂|. Im Lösungsausdruck für y in [Kraft.md](Kraft.md) sind beide Summanden nach Multiplikation mit σ positiv. Also hat q am Ende exakt das alte Vorzeichen. Dieser Schluss benötigt keine Vergleichsmessung an C.
2. B in Ruhe bei +2ε. Der alte Kontakt hängt bis t₂ nur von Geschwindigkeiten und dem beim Einrücken übernommenen Hub ab. Eine Anfangsverschiebung addiert sich unverändert zu q₂. Beim Nein grenzt die zweite Hilfsbahn mit Start −2ε die negative Flanke ein. Daraus folgen q₂(Ja) ≥ 2ε+L und 4ε−Q_c ≤ q₂(Nein) ≤ 2ε−L mit Q_c aus dem verbundenen Zweig. Im eigentlichen Vergleich starten beide bei +2ε. Mit r₂=0 ist V=(K_z+K_S)q₂²/2. Selbst die grobe Schranke exp(−λT) > 3⁻¹⁰ ergibt eine verbleibende W-Differenz über 6,9·10⁻¹⁴. [Die engere Bilanz](budget.json) verwendet eine Taylor-Restschranke.

## Gemeinsame Auslese

Unabhängig von der Präparation erlaubt die gemeinsame Messbox am Ende gleichzeitig null für q,r,h,μu,μv und die Hubgeschwindigkeit. Der Fehler eines Relativimpulses darf 5·10⁻¹⁶ betragen. Seine Modellgrenze liegt unter 2,709·10⁻¹⁶. Die Summe von Anzeigen übernimmt deren Fehler. Ein zusätzliches fehlerfreies Summeninstrument ist nicht vorgesehen. Die Schieberbahn und ihre Schaltstellungen sind bei gleichen Parametern gleich. Die weiteren Komponenten einschliesslich der Halter sind in [Budget.md](Budget.md) erfasst. Es wird keine vollständige Übereinstimmung der Mitten oder Klemmorte behauptet.

Der gesamte wiederverwendbare Zustand kann bei der zweiten Präparation unmöglich exakt unabhängig sein. Eine einzige verschiedene Projektion auf W genügt für diesen Schluss, auch bei ausschliesslich überlappenden mechanischen Anzeigen. W hat keine vorgegebene Sensorauflösung. Die Differenz ist ein Modellbefund, keine nachgewiesene technische Ablesbarkeit. Die mögliche gemeinsame Nullanzeige und die exakte Spur treten hier auch bei derselben versetzten Präparation auf.
