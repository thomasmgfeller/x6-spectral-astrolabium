# N938 · Der Abruf gelingt einmal, der Speicher bleibt verstellt

30. Dezember 2026 · [Plan](Pruefplan.md) · [Kritik](Fachpruefung.md) · [Reproduktion](README.md)

| Schritt | Status | Befund |
|---|---|---|
| N929 | DONE | [Direktes Halten](Grenze.md) scheitert am positiven Zeugen nach spätestens 0,000130456948. Der Ausschluss betrifft die alten gemeinsamen Grenzen an B. |
| N930 | DONE | B speichert das Vorzeichen durch freien Lauf, bei kontrollierter Drift im Inneren. |
| N931 | DONE | [Elastische Kopplung](Elastik.md) an zwei gleich schwere Körper von C mit endlicher Kraft, Rückwirkung und idealen Abgriffen. |
| N932 | PASS | [Matrixnachweis](Reihe.md) und analytische Lösung bestätigen [13 320 Zuordnungen](schnitt.json). |
| N933 | PASS | [Eigener Beschluss](N933.md) zur einmaligen Übergabe nach wenigstens 0,0001324657 Speicherzeit. |
| N934 | PARTIAL | [Nocke und Rollkontakt](Freigabe.md) liefern unter weiteren Annahmen eine mechanische Steuerung. Exakte Nullführung und ideales Rollen bleiben wesentlich. |
| N935 | CONDITIONAL | [Beide Marken](Abruf.md) können vor dem Versuch gemeinsam im nachgewiesenen Bereich verschoben werden. Kein spontaner Abruf belegt. |
| N936 | NEGATIVE | [C bleibt eingabefähig](Nutzung.md), erreicht bis H aber keine Regeneration. B verfehlt beim Zeugen trotz neutraler Geschwindigkeit die Lagebox. |
| N937 | PARTIAL | [Energie und Restzustand](Rueckstand.md) eingeschlossen. Die gespeicherte Federspannung hängt vom Start ab, die Vergleichswärme nimmt strikt zu. |
| N938 | DONE | Keine Freigabe für Rekursion oder Skalierung. |

**Was die beiden Paare unterscheidet.** Am alten Paar B kann der Zustand nicht durchgehend gleichzeitig in beiden Eingangsgrenzen bleiben. Das neue Paar C ist bis zum Abruf isoliert und erhält die Relativbewegung durch eine Feder. Bei der Übernahme gilt |q₃| ≤ 2,249088·10⁻⁶. Bei den 232 Nein und 64 Ja stimmen alle Vorzeichen. Jede Unterbrechung liefert Null, eine einzelne Kreuzung kehrt die aktive Richtung um. Der Empfänger benötigt keinen Sollwert.

**Wo der Zyklus scheitert.** Für die ursprünglichen N933-Marken kann C seinen Zustand bis H = 0,010 halten. Selbst bei frühester Auslösung bleiben höchstens 0,000062695. Der Weg zur nächsten Rampe beträgt mindestens 3,750912 Millionstel, der mögliche Weg höchstens 0,640531 Millionstel. Beim B-Zeugen ist die Restlage nach dem Kontakt grösser als 3,4349 Millionstel. Die Rückkehr in die Eingangsbox ist daher nicht garantiert. N934 und N935 sind getrennte Entwürfe. Ihre günstigen Grenzen gelten nicht automatisch zusammen.

**Nächste Forschungsfrage.** Kann ein lokaler Rückstellmechanismus B unter Last zentrieren, die Feder entlasten und die alte Information kontrolliert abführen, während C seinen Zustand bewahrt? Ein solcher Versuch bräuchte ein konkretes Ziel für den Endzustand aller Hilfskörper, eine Senke für Wärme und ein neu begründetes Zeitbudget. Kein Folgeblock begonnen.

CST-DUST-MC-001 Variante II, Λ = 0 vorgegeben. N893 STOP, N905 offen, N906 Gegenbeispiel, N913 ideal, N915 offen, N916 bedingt, N917 Teilbilanz, N923 PASS mit idealen Schaltern, N924 teilweise, N925 und N926 negativ für die damalige Mechanik, N927 Teilbilanz. P3 HOLD. Interne Modellrechnung ohne experimentelle Evidenz.

SHA-256 von lauf.json `9a2cb6aed3b17a845d10e3ac126396da8ff8aeb0ba1ee73edfd74f79ba2017f0`
