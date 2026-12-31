# N950–N952 · Die beiden Paare nähern sich einander

[Prüfplan](Pruefplan.md) · [Rechnung](modell.py) · [Ergebnis](modell.json)

B erreicht sein neutrales Band in allen geprüften Fällen. Die freie Referenz weicht dabei aus. Beim Fall 003120210/64 liegt sie am Schluss mindestens 1,713930 Millionstel vom Ursprung entfernt. Erlaubt ist ein Millionstel.

## Zeiten und Eingänge

Die Rechnung setzt die unveränderten Schranken von [N940](ruecklauf.json) am tatsächlichen zweiten Schaltende t₂ ein. Mit ε = 10⁻⁶, η = 10⁻⁵ und ℓ = 5·10⁻⁸ liegt t₃ zwischen (0,010035 − 2ε)/(1+η) und (0,010035 + 2ε)/(1−η) + ℓ. Für die Dauer T fallen die gemeinsamen Startfehler des Schiebers weg. Es bleiben die beiden Markenfehler und die Differenz der Verzögerungen.

    T₋ = (7ε−2ε)/(1+η) − ℓ ≤ T ≤ (7ε+2ε)/(1−η) + ℓ = T₊

Der Eingriff dauert zwischen 4,949950 und 9,050091 Millionsteln. Er endet vor 0,010037151. Das alte Gegenbeispiel verfehlt ohne neue Stufe bei t₂ die B-Lage mit und ohne N940-Eingriff. Für den neuen Versuch werden der geschlossene und der unterbrochene zweite Zweig mit gemeinsamen Obergrenzen eingeschlossen. Bei t₂ gelten |q| ≤ Q₀, |u| ≤ U, |r| ≤ R₀ = ε + η max(t₂), |v| ≤ η. Q₀ und U sind die jeweils grösseren Werte aus den beiden alten Hüllen. Der vorgehaltene Hub bleibt mit |h| ≤ ε geklemmt.

## Was der Abgriff dämpft

Schreibe X = Q₀ + R₀, P = U + η. In der Zeit τ seit t₂ ist q+r exakt die Anfangssumme plus τ mal Anfangssumme der Relativgeschwindigkeiten. Für die Differenz z = q−r und w = z′ gilt mit J = (exp(−aτ)−exp(−bτ))/(b−a)

    z = exp(−aτ) z₀ + J (a z₀ + w₀)
    w = exp(−bτ) w₀ − a J (b z₀ + w₀).

Die Indizes 0 in diesen Gleichungen bezeichnen den Beginn der neuen Stufe. Aus dem Mittelwertsatz folgt 0 ≤ J ≤ τ exp(−a₋τ). Weil a₋ T₋ > 1, fällt auch die rechte Seite ab T₋. Die Rechnung ersetzt exp(−a₋T₋) nach oben durch den Kehrwert der positiven Exponentialsumme bis Grad 60. Alle weiteren Schritte rechnen mit Brüchen, die Ausgabe rundet nach aussen.

Für das Ende ergeben sich |z| ≤ Z < 5,601·10⁻¹² und |w| ≤ V < 0,000021211. Während des Eingriffs nimmt w² + ab z² ab oder bleibt gleich, also |z| ≤ X + P/a₋. Die Summe bleibt im Betrag unter X + PT₊. Halbieren von Summe plus oder minus Differenz liefert die Grenzen.

| Grösse | Obergrenze | Einordnung |
|---|---:|---|
| Betrag von q und r während des Eingriffs | 6,063093·10⁻⁶ | Weg eingehalten |
| Betrag von q und r bei t₃ | 3,031620·10⁻⁶ | B im Band, R separat prüfen |
| Betrag von u und v bei t₃ | 0,000026766 | B im Band, R-Tempo mit dieser Hülle offen |
| Betrag der C-Lage seit Übergabe bis t₃ | 3,269174·10⁻⁶ | C im Band |

C erhält nach der alten Übergabe keine Kraft. Aus beiden früheren Rechnungen [Elastik](elastik.json) und [Reihe](reihe.json) gehen die früheste Freigabe, der grösste Startbetrag und das grösste Tempo in die freie Drift ein. Das Skript erzeugt alle 55 Tabellen über ihre Zeilensummen neu. Die drei Kontakte müssen unter den zulässigen Eltern liegen. Die Mächtigkeit des gemeinsamen Schnitts ihrer Elternmengen beträgt 0, 1 oder 2 bei 232, 48 bzw. 16 Auswahlen. Je Tripel ergeben fünf Ansteuerungen und zweimal drei Anschlussarten 45 Prüfungen. Die 13 320 Zuordnungen enthalten 2 368 negative, 8 584 neutrale und 2 368 positive Ausgänge. Aktive Beträge liegen zwischen 0,00946791 und 0,01021674, neutrale unter 0,00033245. Die Schranken gelten gemeinsam mit den Zuordnungen, ohne statistische Interpretation.

## Gegenbeispiel für die Referenz

Beim alten direkten Fall 003120210/64 mit r(0)=v(0)=0 gilt q(t₂) ≥ 3,428069·10⁻⁶. Deshalb

    r(t₃) ≥ [q_min(t₂) − U T₊ − Z]/2 > 1,713930·10⁻⁶.

Das widerlegt die reale Lagebedingung für R unabhängig von einem späteren Messfehler.

## Zusätzliche Spur im Arbeitsvorrat

Wähle für beide Antworten direkte, synchrone Kontakte, die beiden B-Körper an +ε und −ε in Ruhe und die Referenz im Ursprung in Ruhe. Sämtliche anderen unspezifischen Präparationen und Parameter einschliesslich der neuen Raten bleiben gleich. Bis t₂ verschiebt eine Änderung der anfänglichen B-Relativlage allein q um denselben Betrag. Das folgt aus dem [ortsunabhängigen viskosen Kontakt](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/c70519efd4a735f77da42567a29e84cba1d8cbdf/research/rax_cqg/dust_collapse/x6_scale_n919_n928_v1_0/pruefung/Kontakt.md), dem [Einkuppeln am jeweiligen Ort](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/c70519efd4a735f77da42567a29e84cba1d8cbdf/research/rax_cqg/dust_collapse/x6_scale_n929_n938_v1_0/pruefung/Elastik.md) und h′ = A u bei N940. Die Schaltzeiten hängen bis dahin nicht von q ab.

Für den Start im Ursprung gibt [die frühere Vorzeichenrechnung](wiederlesen.json) in dieser Familie σ q(t₂) ≥ L mit L > 1,227405·10⁻⁶. Beim fest verschobenen Start gilt also q_Ja ≥ 2ε + L und q_Nein ≤ 2ε − L. Eine untere Grenze für q_Nein folgt aus einer weiteren zulässigen Hilfsbahn mit Startlage −2ε und sonst gleichen Daten. Dort gilt q ≥ −Q_c für die geschlossene Hülle Q_c aus N940. Die Prüfpräparation liegt genau 4ε höher. Somit gilt q_Nein ≥ 4ε − Q_c. Die Hilfsbahn liefert nur die Schranke und wird beim Paarvergleich nicht anstelle einer der beiden Präparationen verwendet.

Damit sind bei t₂ q_Ja > 3,227405·10⁻⁶ und |q_Nein| < 0,901869·10⁻⁶. Für alle 64 Ja- und 232 Nein-Fälle dieser Teilfamilie folgt mit r(t₂)=0 bei gleichem K

    W_Nein − W_Ja = K (q_Ja² − q_Nein²)/2 > 1,550848·10⁻⁹.

Die Öffnungsenergie geht in Q. Der Vorrat W behält die Differenz. Das verletzt die geforderte exakte Unabhängigkeit von W. Welche Auflösung ein realer Energiesensor erreichen würde, bleibt offen.
