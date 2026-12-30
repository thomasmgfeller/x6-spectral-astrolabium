# N898 · Gemeinsame Drift verschwindet, Fehlanpassung bleibt

30. Dezember 2026 · CST-DUST-MC-001 · Variante II mit vorgegebenem Λ = 0 · P3 HOLD

| Schritt | Status | Ergebnis |
|---|---|---|
| N889 | DONE | [N885 und N886 rekonstruiert](Rekonstruktion.md). Startfehler und Zeitversatz sind verschiedene Ursachen. |
| N890 | DONE | [Symmetrie und Differenzmessung](Algebra.md). Bei konstantem Eingang und gleichen lokalen Starts verschwindet der synchrone Kontrast exakt. |
| N891 | DONE | Mechanisches Vergleichspaar mit freier Mitte, zwei zusätzlichen Rotoren und bilanzierten Gegenkräften konstruiert. |
| N892 | NEGATIVE | [Hauptrechnung](Einschluss.md) und [Gegenrechnung](Probe.md) bestätigen alle freien Antworten und widerlegen die robuste Nullregel. |
| N893 | STOP | [Gesonderter Beschluss](N893.md) nach [kritischer Prüfung](Fachpruefung.md). Schon bei idealer Messung ist eine falsche Anzeige möglich. |
| N894 | NOT_RUN | Lokale zeitliche Auslösung gesperrt. |
| N895 | NOT_RUN | Asymmetrische Belastung gesperrt. |
| N896 | NOT_RUN | Dritte differentielle Stufe gesperrt. |
| N897 | NOT_RUN | Vollständige Zyklusbilanz gesperrt. |
| N898 | DONE | Keine Freigabe für Rekursion oder einen Skalentest. |

Die in N889 ausgeführte frühere L-Rechnung gehört zur Rekonstruktion von N886. Die in N891 benötigte Impuls- und Arbeitsidentität betrifft nur die modellierte Bewegung. N894 bis N897 wurden weder begonnen noch ersetzt.

## Was sich aus der Prüfung ergibt

Bei symmetrisch gestarteten Vergleichsgruppen ersetzt die Dynamik den laufenden externen Zeitvergleich. Die Annahme eines lokalen Abgriffs bleibt bestehen. Besonders relevant ist der Unterschied zwischen dem Erkennen der beiden freien Klassen und dem Vermeiden einer Antwort bei konstantem Eingang. Der interne Vergleich kann alle 296 freien Eingaben trennen und gleichzeitig ein falsches Signal bei konstanter Vorgabe liefern. Die Zusatzzeugen innerhalb des festgelegten Fehlerbereichs zeigen auch den möglichen Verlust des Uhrkontrasts von W nach Y und die [mehrdeutige Y-Anzeige zweier positiver Vorgaben](Zeugen.md). Der STOP benötigt keinen dieser nachträglich untersuchten Zeugen.

Der Befund begrenzt den untersuchten Mechanismus. Er ist kein Verbot differentieller Messungen. Für eine wiederverwendbare Stufe müssten unabhängige Präparationsfehler und tatsächliche Messlasten unter den vorgesehenen Betriebsbedingungen verträglich mit der Neutralität und dem Signalabstand bleiben. Für einen Skalentest wären ausserdem eine unter weiterer Belastung geschlossene Ausgangsspezifikation, lokale zeitliche Auslösung, eine Bilanz der 198 Stammhalter und ein nachgewiesener Zyklus einschliesslich Aufbau, Auslese, Wärmeabfuhr und Rückstellung nötig.

Hilfszeit, freie Schieber, Wandler, Vergleichsmechanik und ideale Auslese bleiben zusätzliche Annahmen. Keine autonome Gesamtmaschine, experimentelle Bestätigung oder Skalierung nachgewiesen. N883 bleibt für seine Nennbedingungen gültig. Alle früheren Sperren bestehen fort.

SHA-256 von lauf.json `24ffbbbef9087da35c9f978a274a81aa2e488e0c431c43773ac143c9bf1659d4`
