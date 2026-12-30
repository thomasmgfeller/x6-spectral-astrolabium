# N928 · Eine belastete Übergabe gelingt, eine zweite Regeneration scheitert bis H

30. Dezember 2026 · [Prüfplan](Pruefplan.md) · [Fachprüfung](Fachpruefung.md) · [Reproduktion](README.md)

| Schritt | Status | Ergebnis |
|---|---|---|
| N919 | DONE | [Direkter Wiedereinsatz](Geometrie.md) nach aktivem Austritt verfehlt die bisherige Lagebox um mindestens 7,59075·10⁻⁶. Andere Mechanismen bleiben möglich. |
| N920 | DONE | [Getrenntes Paar](Kontakt.md) mit zwei Massen zu 10⁻¹⁰, unabhängiger Vorbereitung und endlicher Last. |
| N921 | DONE | Fünf lokale Federfolger und zwei zeitlich begrenzte viskose Kontakte. Ideale impulsfreie Schalter vorausgesetzt. |
| N922 | PASS | [Vorstufe](Vorstufe.md), [Kontaktlösung](Kontakt.md), [Gegenrechnung](Vergleich.md) und [Abgleich](abgleich.json) bestätigen die vollständigen Fehlerboxen, 296/296 sowie beide Eingriffe. |
| N923 | PASS | [Eigener Beschluss](N923.md) für die einmalige Übergabe im festgelegten Modell. |
| N924 | PARTIAL | [Mechanische UND-Lage](Verriegelung.md) bedingt. Reale Endkanten, prellfreie Auslösung und Ausgangslast offen. |
| N925 | NEGATIVE | [Zweite Regeneration](Wiederholung.md) bis H ausgeschlossen. Selbst bei idealer Freigabe erreicht kein aktiver Empfänger die Rampe. |
| N926 | NEGATIVE | [Freies Ja](wiederholung.json) verletzt beim Warten mit zentraler Dämpfung bis H zugleich die Lage- und die Geschwindigkeitsgrenze. |
| N927 | PARTIAL | [Wärme und Impuls](Speicher.md) im Modell bilanziert. Rückstellung ohne Abfuhr ausgeschlossen. |
| N928 | DONE | Keine Rekursions- oder Skalenfreigabe. |

**Der Zeitpunkt entscheidet.** Im lokalen Übergabefenster liegt |q₂| unter 2,866114·10⁻⁶ und das aktive Tempo über 0,00988999 in der richtigen Richtung. Das gezielte Trennen der Kontakte macht B neutral. Das Kreuzen kehrt die Richtung um. Dagegen hat dasselbe B beim freien Ja der Matrix 003120210 im N926-Versuch bei H eine Lage über 3,96950·10⁻⁶ und ein Tempo unter 0,009237. Wer erst am Ende prüft, würde den früheren Erfolg übersehen. Wer nur die Übergabe prüft, übersieht das Scheitern der Wiederholung.

Als nächster Forschungszweig bietet sich ein lokal ausgelöster Speicher an, der den übernommenen Zustand unter endlicher Ausgangslast bis zur nächsten Freigabe bewahrt. Zuerst wären die mechanische Kopplung an beide tatsächlichen Enden, der zulässige Haltebereich samt gemeinsamer Drift, die verfügbare Regenerationszeit und die Rückführung von Wärme und Potential gemeinsam festzulegen. Jede Verlängerung von H erfordert eine neue Rechnung der gesamten belasteten Vorstufe. Kein weiterer Block gestartet.

CST-DUST-MC-001 Variante II mit vorgegebenem Λ = 0. N893 STOP, N905 offen, N906 Gegenbeispiel, N913 PASS ideal, N915 offen, N916 bedingt, N917 Teilbilanz. P3 HOLD. Interner Modellnachweis ohne experimentelle Evidenz.

SHA-256 von lauf.json `6e95b68da62e45fea94c169dd0bbb8f3a59e3325537f2ace07decf6083cdafe1`
