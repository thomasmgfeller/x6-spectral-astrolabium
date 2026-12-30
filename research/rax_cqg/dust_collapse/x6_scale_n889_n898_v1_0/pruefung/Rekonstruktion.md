# N889 · Zwei Ursachen einer falschen Nullanzeige

[Prüfplan](Pruefplan.md) · [Nachrechnung](alt.py) · [Einschlüsse](alt.json) · [Stand nach N888](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/ede11a0331ef4ed4cf12a2391cbaf8dbcd655aae/research/rax_cqg/dust_collapse/x6_scale_n879_n888_v1_0/pruefung)

Die zwei Gegenbeispiele sind Vorwissen. Für beide ist Z konstant. Der Leser soll im Bereich von −2·10⁻⁷ bis +2·10⁻⁷ einschliesslich neutral bleiben. Die Reproduktion benutzt die Originalgleichungen, ihre Intervallrechner und die über SHA-256 gebundenen Datensätze [fehler.json](fehler.json) und [dritte.json](dritte.json). Die Rechnung für L rekonstruiert ausschliesslich den bereits untersuchten Aufbau aus N886.

## N885 · Tatsächliche Änderung der Bahn

Anfangs seien w′ = 10⁻⁵ und c = −10⁻⁵. Sonst gilt die gewöhnliche Präparation des aktiven Aufbaus mit 216 Orten. Die Relativgeschwindigkeit a = w′−c beträgt 2·10⁻⁵. Der Mittelwert beider Fehler ist null. Der Rotor mit Ω = 10 erzeugt gegenüber der Nullbahn sofort eine Zusatzkraft

    −160 a Ω = −0,032.

Für Einheitsträgheit ist der führende Beitrag der entsprechenden Beschleunigung zur Y-Änderung bei t = 0,005 gleich −0,032 t²/2 = −4·10⁻⁷. Die Kraft bleibt nicht konstant. Für die belastbare Schranke integriert alt.py daher beide Bewegungen mit voller Rückwirkung. Dabei werden die Uhränderungen je ab der eigenen Startlage gerechnet. Die Differenz von gestörter und ungestörter Änderung liegt am linken Fensterrand in

    [−3,99684517 / −3,99684504] · 10⁻⁷.

Selbst die günstigste Verschiebung um 1,373·10⁻⁷ für die alte Auslese und 10⁻⁸ für den alten Startspeicher ergibt höchstens −2,52384504·10⁻⁷. Die Neutralität ist in diesem Versuch auch bei exakt bekannter Zeit verletzt. Die Messbudgets dieser Rechnung gehören zum alten Leser. Über die neue Zweikanalauslese wird damit noch nicht entschieden.

## N886 · Ungewissheit über die Ablesezeit

Bei 220 Orten wird dieselbe nominale Nullbahn an L zweimal abgegriffen. Die beiden Zeiten liegen beide im Fenster. Die Tabelle zeigt die Änderungen von L ab Start mit voller Rückwirkung beider Wandler.

| Tatsächliche Zeit | Mögliche Meldung | Eingeschlossene Änderung |
|---|---|---|
| 0,0099994 | 0,0099997 | [0,0027849417899024 / 0,0027849418681526] |
| 0,0100000 | 0,0099997 | [0,0027855000179411 / 0,0027855000962128] |

Bei zulässigem Zeitfehler 3·10⁻⁷ ist die Meldung in beiden Fällen identisch. Schreibe A und B für die beiden Änderungen. Durch direkte Auswertung der eingeschlossenen Taylorreihe im letzten Schritt und anschliessende Subtraktion vor dem dezimalen Runden folgt

    B − A ∈ [5,581497886 / 5,583063103] · 10⁻⁷.

Für jeden aus der gemeinsamen Zeitmeldung gebildeten Referenzwert r gilt max(|B−r|, |A−r|) ≥ |B−A|/2. Mindestens einmal entsteht ein Fehler von mindestens 2,790748943·10⁻⁷. Dieser Beweis erfordert weder Präparationsfehler noch Messrauschen. Er betrifft die zeitabhängige Subtraktion mit einem einzigen Referenzwert pro Meldung.

## Welche Fehler könnten sich aufheben?

Gleichtakt hängt davon ab, welche Grössen verglichen werden. Innerhalb eines Wandlers lässt eine gleichzeitig gleiche Verschiebung von w′ und c den Wert von a unverändert. Das allein beweist keine Gleichheit späterer Bahnen. Zwischen Signal- und Vergleichsweg verschwindet ein Anteil genau dann aus der Differenz, wenn er beide beobachteten Änderungen gleich verändert. So kann derselbe interne Geschwindigkeitsfehler in baugleichen, identisch präparierten Wegen bei identischer Eingabe und gleicher Last zu einer gemeinsamen Fehlbewegung führen. Auf nur einer Seite bleibt sein Beitrag erhalten.

Auch eine Verschiebung des gemeinsamen Ablesemoments hebt sich bei identischen Bahnen auf. Bei einem tatsächlichen Zeitunterschied δ zwischen den beiden Abgriffen bleibt dagegen selbst auf derselben Nullbahn f ein Beitrag f(t)−f(t+δ). Sein Betrag ist höchstens |δ| mal der grösste Geschwindigkeitsbetrag zwischen den Abgriffen. Der Zeitabstand 6·10⁻⁷ im historischen Beweis ist die Spannweite zweier möglicher Ablesezeiten bei einer gegebenen Meldung. Er ist keine Annahme über den lokalen Versatz der neuen Wege.

Die beiden Nachrechnungen wurden für alle drei Unterbauprofile ausgeführt. Die numerischen Intervalle stimmen jeweils mit den alten Zeugen überein. Exakte Profilunabhängigkeit folgt aus der bei vorgeschriebenem Z geschlossenen Ausgangsdynamik. Das erneute Ausführen der Originalverfahren ist eine Reproduktion. Die unabhängige Prüfung der neuen Konstruktion erfolgt gesondert.
