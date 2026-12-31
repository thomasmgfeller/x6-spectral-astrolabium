# N949–N953 · Prüfplan vor der Rechnung

31. Dezember 2026 · CST-DUST-MC-001 Variante II · Λ = 0 vorgegeben · P3 HOLD. Interne Modellgrössen. Grundlage [#698](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/c70519efd4a735f77da42567a29e84cba1d8cbdf/research/rax_cqg/dust_collapse/x6_scale_n939_n948_v1_0/pruefung). Die dortigen Vorabgrenzen und Fehlermengen gelten fort, einschliesslich der alten Vorstufe bis H. N943 STOP und N944–947 NOT_RUN bleiben bestehen.

## N949 · Frage und Kontrollen

Erlaubt ein lokal zugeschaltetes, frei bewegliches Paar mit eigener Nullpräparation die funktionelle Rückstellung von B ohne ablesbare Vorgeschichte im wiederzuverwendenden Teil? Bei der alten Rückstellung gilt für A ≠ 0 die Invariante q − h/A. Das Einrücken übernimmt die momentane Lage. Der alte Fall 003120210/64 und der Ablauf ohne neue Stufe dienen als Negativkontrollen. Die neue Stufe muss eine von h unabhängige Kraft auf die B-Relativlage q erlauben. B allein im Eingangsband genügt nicht. Auch eine gemeinsame Auslese mit der Referenz zählt.

## N950 · Feste Konstruktion

Unveränderte N933-Übergabe bis H und N940 einschliesslich tatsächlichem zweiten Schaltende t₂. Dann bleibt der alte Federhub h geklemmt, C läuft weiter frei. Statt eines starren Anschlags trägt ein zweites Paar R die Präparation. Beide Körper von R haben wie B je Masse 10⁻¹⁰, reduzierte Masse je Paar μ = 5·10⁻¹¹. Die Mittenlage und das Mittentempo von R sind null. Ab Gesamtstart r(0) ∈ ±10⁻⁶ und v(0) ∈ ±10⁻⁵ unabhängig, bis t₂ frei, r′=v. Keine neue Präparation bei t₂.

Der vorhandene Schieber schliesst bei t₂ zusätzlich einen Differenzabgriff und öffnet ihn bei t₃ an der Marke 0,010035, gleiche Schieberbahn, unabhängiger Markenfehler ±10⁻⁶ und Verzug [0, 5·10⁻⁸] wie bisher. Bis spätestens 0,010038 muss er öffnen. Nominell sieben Millionstel zusätzliche Zeit erlauben viele Abklingzeiten der schnellen Differenzbewegung und begrenzen die freie Drift von C. Alle Grenzen gelten am tatsächlichen Schaltende bzw. durchgehend wie unten.

Für t₂ bis t₃ mit u=q′, z=q−r, w=u−v und ν=μ/2 gilt

    a ∈ [3,4·10⁶, 3,6·10⁶], b ∈ [3,8·10⁶, 4,0·10⁶] unabhängig
    K = ν a b, D = ν (a+b), F = −K z − D w
    μ u′ = F, μ v′ = −F, Q′ = D w².

Die Parameter beschreiben die Herstellung über zwei reelle Abklingraten. Andere, unkorrelierte Fehler von K und D sind nicht abgedeckt. Die Kräfte auf die beiden Körper jedes Paares sind entgegengesetzt. Die Abgriffe idealisieren eine symmetrische, masselose Übertragung ohne Bewegung der Mitten. Positive Kinetik der vier Körper. Die neue Feder ist anfangs und nach t₃ entspannt. Der Eingriff kostet bei t₂ genau K z²/2 aus einem lokalen Arbeitsvorrat W mit W(0)=10⁻⁶. Beim Öffnen geht der volle Rest K z²/2 in dieselbe endliche Senke Q wie in N940. Keine Impulssprünge. Ideale, lastlos angesteuerte Schalter mit diesen endlichen Arbeitsbuchungen, ohne aufgelösten Schaltvorgang. W bleibt mit seinem Rest am Gerät und zählt zum Informationstest. Nur Q ist nach dem Eingriff ein isolierter Abfluss. Vorstufe wie N948 ab H getrennt, keine Rücksetzung oder Entsorgung ihrer Zustände behauptet.

## N951–N952 · Gemeinsame Kriterien

- Durchgehend seit Abruf C mit |q₃| ≤ 3,40925·10⁻⁶ und neutral |u₃| ≤ 0,00096 oder aktiv richtige Richtung und 0,0093 ≤ |u₃| ≤ 0,025. Am Ende |q| ≤ 3,40925·10⁻⁶, |u| ≤ 0,00096, |h| ≤ 10⁻⁶. R muss seine Startbänder |r| ≤ 10⁻⁶ und |v| ≤ 10⁻⁵ wieder erreichen. Während der neuen Stufe |q|, |r| < 10⁻⁵, |h| < 10⁻⁴, Einzelwege < 0,041, Einzelkräfte im Bewegungsgesetz < 25 000, Einzelenergien < 1. Schieberführung |x| < 0,011. W ≥ 0, Q wie zuvor anfangs in [0,10⁻⁶], am Ende ≤ 2·10⁻⁶. Impulse, Schaltarbeit, Klemmen, Wärme und Rückwirkungen einschliesslich Hilfszuständen ausweisen.
- Altinformation prüfen mit identischen Nicht-Signal-Präparationen und Parametern bei entgegengesetzten Antworten, insbesondere synchron direkt aus der Ruhe mit r(0)=v(0)=0. Die mechanische Lageauflösung wird durch die bereits angenommene Genauigkeit der Schiebermarken und die zulässige R-Präparation festgelegt. Je relativer Lage q,r,h gilt ein unabhängiger adverser Ablesefehler bis ±10⁻⁶. Das ist eine Modellannahme für einen Differenzabgriff, kein gebauter Sensor. Für jedes Relativtempo ±10⁻⁵ entsprechend der Tempotoleranz der Präparation, für Impulse der zugehörige Massenfaktor. Die Messboxen gemeinsam vergleichen, insbesondere auch Summen mit addierten Fehlern. Disjunkte mögliche Anzeigen für ein Ja/Nein-Paar reichen als Widerlegung. Mitten, Halter, Schalter und W ebenfalls bilanzieren. Wo keine Ablesegrenze definiert ist, für PASS exakte Unabhängigkeit dieser Hilfszustände fordern. Nur C und der ausdrücklich getrennte Wärmeabfluss dürfen die Antwort behalten. Überlappung allein beweist keine exakte Löschung.
- Gesamte gemeinsame Fehlermenge aus #698 einschliesslich aller 55 Matrizen, 296 anwendbaren Tripel und 13 320 Zuordnungen, Null-, Kreuzungs- und Unterbruchkontrollen. Exakte oder nach aussen begrenzte Rechnungen und unabhängige Gegenrechnung. Hüllen, die eine Grenze schneiden, genügen weder als Erfolgsbeweis noch als Gegenbeispiel.

## N953 · Verbindliche Regel

PASS nur bei gemeinsamem Nachweis aller Bedingungen. STOP bei einem zulässigen Gegenbeispiel für diesen Kandidaten. Sonst OFFEN. Keine Anpassung nach der Auswertung. Gesonderter datierter Beschluss vor jeder Folgeprüfung. Nur bei PASS folgen N954 Wiederverwendung, N955 zweiter Durchlauf mit wechselnden Eingängen und identischer Folgeeingabe zuerst Null, N956 kumulierte Reste und Wärme, N957 Wiederholungsgrenze. Andernfalls alle vier einzeln NOT_RUN. N958 dokumentiert unabhängig vom Ausgang Befund, Geltungsbereich und nächste Frage. Kein Nachweis eines geschlossenen Gesamtzyklus durch einen einzelnen Rücklauf.
