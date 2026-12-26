# N45 · Prüfung des kleineren Zweigs

## Berechnung und Kriterien

N44 erlaubt eine lineare Aussage nach Reduktion. Hier bleibt die absolute Zeit im Rechenzustand, auch wenn P variiert. Die Wahl der kleineren Wurzel wird durch die Nähe zum Einheitsraster motiviert und vor jedem Lauf fest vorgegeben. Sie folgt nicht aus Stationarität. Der Algorithmus benutzt nur den eingehenden Rand. Er braucht weder Nachkalibrierung noch Kenntnis der geplanten Laufdauer. Die Formel für d ist

    (A−√(A²−kBp₀/2))/(2B),  A=C+kb.

Im Kontrolllauf k=0 verwenden wir stattdessen N37 mit d=C/B auch für negatives B≠0. Nicht zulässige Übergänge werden nicht gezählt.

Die Intervallenden sind ganze Vielfache von 2⁻²⁰⁴⁸. Produkte und Kehrwerte werden mit ganzzahliger Division nach aussen gerundet. Für die Wurzel wird die ganzzahlige Untergrenze verwendet und für das obere Ende eine Einheit addiert. Ein unentschiedener Vergleich würde den Prüfer stoppen. Jede geprüfte Gleichung hat ein Restintervall, das null enthält und schmaler als 10⁻³⁰ ist. Die Identitäten selbst folgen algebraisch aus N44. Für jeden abgeschlossenen Ort summiert das Programm die eingehende Reaktion bzw. Anfangssteigung und sämtliche späteren Spalten nach Abstand erneut. Bei mehr als vier Schritten Abstand ist der Koeffizient null. Ein nachträglicher Seitenast ist damit nicht abgedeckt.

## Protokoll

Eine Datenzeile enthält k, Index der Präparation (0 bis 2), Uhr (0 bis 3, −1 ohne Störung), vorzeichenbehafteten Exponenten e für sign(e)·10^(−|e|), erfolgreiche Schritte, Stoppgrund und obere Grenzen für die maximalen Absolutfehler von Lücke gegen 1 und Gewicht gegen 1/8 in Milliardsteln. Die Lücke schliesst die Eingabe ein. Eine Zeile summary fasst k, |e|, Stoppgrund, Anzahl, minimale, maximale und gesamte Schrittzahl und beide oberen Grenzen zusammen. limit bedeutet Erreichen von 128 Schritten.

| Störung | k=0, Schritte je Fall | k=2048, Schritte je Fall | maximaler Lückenfehler bis höchstens | maximaler Gewichtsfehler bis höchstens |
|---|---:|---:|---:|---:|
| keine, 3 Fälle | 128 | 128 | 0,000140118 | 0,000001777 |
| ±0,01, 24 Fälle | 1–3 | 128 | 0,021310706 | 0,000292585 |
| ±0,0001, 24 Fälle | 4–6 | 128 | 0,000305891 | 0,000004215 |
| ±0,000001, 24 Fälle | 7–8 | 128 | 0,000140612 | 0,000001799 |

Die beiden rechten Spalten gelten nur für den Zusatz. Bei k=0 enden alle 72 Uhrenstörungen mit einem Ordnungsfehler. Die drei Präparationen pro Störung haben im Kontrollgesetz dieselbe Uhrfolge. Die 75 Läufe pro Regel sind gezielte Modellfälle. Sie sind keine statistisch unabhängigen Messungen. Die 9 600 zulässigen Schritte mit Zusatz geben keine Garantie für die unendliche Laufzeit oder andere Parameter.

Bei zwei getrennten Ketten werden die Zustände aller 24 nichtleeren Zwischenstände für 70 Reihenfolgen verglichen und mit anderen Namen wiederholt. Die Übergänge wirken auf getrennten Faktoren und kommutieren. Dies sagt nichts über die Wahl dieser Faktoren. Die Prüfungen in [geometrie](../geometrie/Herleitung.md) behandeln getrennt die freie stationäre Endschicht. Ohne Gesetz zur Wahl der Vorgänger entfällt die autonome Fortsetzung einer verzweigten Geometrie. P3 HOLD.
