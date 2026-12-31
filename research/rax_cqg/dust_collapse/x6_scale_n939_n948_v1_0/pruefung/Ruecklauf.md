# N939–N942 · Was die Feder zurückstellt

[Prüfplan](Pruefplan.md) · [Rechnung](ruecklauf.py) · [Zahlen](ruecklauf.json) · [Ausgangsnachweis N929–N938](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/1c688b2e7c9945d2aca068b52a35a3c5ea3efc73/research/rax_cqg/dust_collapse/x6_scale_n929_n938_v1_0/pruefung)

**Das Paar B wird langsam und die Feder entspannt sich. Der Ort, an dem die Feder wieder eingreift, bleibt jedoch im Endzustand erhalten.** Für die bereits bekannte zulässige Präparation 003120210/64 bleibt B bei jeder erlaubten Einstellung des neuen Rücklaufs ausserhalb der geforderten Lagegrenze. C hält sein Signal. Alle Zahlen verwenden Modellgrössen.

## N939 · Kontrolle am alten Horizont

Bis H = 0,010 ist der neue Schieber mechanisch getrennt. Die Marke kann erst nach H auslösen. Die Mechanik aus N933 bleibt bis H unverändert, einschliesslich der Lasten und der beiden Zusatzfolger. Ab H werden nur B, C, die gehaltene Feder und die neue Rückstellung weiterverfolgt.

Die [Vorgeschichte](grenze.json) des positiven Beispiels verwendet die Kantenkopien 3, 4, 5 ab null der Matrix 003120210, freien Antrieb und zwei direkte Verbindungen. Für B sind die Anfangslagen +10⁻⁶ und −10⁻⁶ und die Geschwindigkeiten +10⁻⁵ und −10⁻⁵. Aus dem früheren Versuch mit zusätzlicher Dämpfung werden ausschliesslich diese zulässigen Startdaten übernommen. Es gilt die freie Speicherung aus N933. Nach der ersten Übergabe liegt q bei mindestens 2,196000388·10⁻⁶. Mindestens 0,000132465742425757 freier Lauf bei u ≥ 0,009889999 bringt q vor dem elastischen Puls auf mindestens 3,50608644·10⁻⁶.

Die grösstmöglichen Gegenwege im Puls und danach sind durch die obere Relativgeschwindigkeit mal die jeweilige Zeit beschränkt. [N936](nutzung.json) liefert mit der [elastischen Lösung](elastik.json) bis H die untere Grenze 3,43492137·10⁻⁶ und nach dem Kontakt |u| ≤ 0,000360219. Bei unverändert freiem Weiterlauf ohne Rückstellung ergibt sich selbst zum spätesten neuen Endtermin q ≥ 3,42406066·10⁻⁶. Das Ziel liegt bei 3,40925·10⁻⁶.

## N940 · Lokaler Schieber und unabhängige Fehler

Mit ε = 10⁻⁶, η = 10⁻⁵, ℓ = 5·10⁻⁸ überquert der Schieber jede Marke M einmal in positiver Richtung. Einschliesslich Nachlauf liegt der Schaltzeitpunkt zwischen (M−2ε)/(1+η) und (M+2ε)/(1−η)+ℓ. Für die Dauer fällt die gemeinsame Anfangslage heraus. Mit D = 0,000024 gilt

    (D−2ε)/(1+η)−ℓ ≤ Δt ≤ (D+2ε)/(1−η)+ℓ.

| Grösse | Untere Grenze | Obere Grenze |
|---|---:|---:|
| Beginn | 0,01000189998 | 0,01000615007 |
| Ende | 0,01002589974 | 0,01003015031 |
| Dauer | 0,00002194978 | 0,00002605027 |

Der Schieber bleibt unter 0,010032 Wegbetrag und 0,500011 kinetischer Energie. Beim Start des Eingriffs hat der Zeuge selbst unter maximalem freiem Rückweg noch q₀ ≥ 3,43270600·10⁻⁶. Aus [N937](rueckstand.json) gilt nach geschlossenem Kontakt |h₀| ≤ 4,568332·10⁻⁶. Die ideale örtliche Klemmung ändert weder diesen Hub noch die Geschwindigkeiten sprunghaft.

## N941 · Dämpfung, Federhub und Bewegung

Für A = ±a setze z = √(k/μ) h, ω = A√(k/μ) und β = γ/2. Dann hat x = (z,u) die Gleichung

    x′ = M x,      M = ((0,ω),(−ω,−2β)).
    (μ‖x‖²/2)′ = −μγu².

Die getrennten Vorzeichen von A haben dieselben Schranken. Aus den gemeinsamen Anfangshüllen folgt ‖x‖ < 0,00231 während des ganzen Eingriffs. Mit 493 < √(k/μ) < 497 bleibt |h| < 4,685599·10⁻⁶. Es gilt 491000 < |ω| < 499000 und 500000 ≤ β ≤ 510000. Damit ist 0 < d² = β²−ω² < 138000². Aus (M+βI)² = d²I erhält man

    exp(Mt) = exp(−βt) [cosh(dt) I + sinh(dt) (M+βI)/d].

Für t ≥ 0 sind cosh(dt) ≤ exp(dt) und sinh(dt)/d ≤ t exp(dt). Die euklidische Operatornorm von M+βI ist höchstens β+|ω|. Für die ganze Endzeitspanne folgt daher

    ‖exp(MΔt)‖ ≤ (1+1009000 Δt_max) exp(−362000 Δt_min) < 0,009663.

Der Code ersetzt exp(−x) für x ≥ 0 nach oben durch den Kehrwert der positiven Exponentialsumme bis zum Grad 40. Alle übrigen Operationen erfolgen mit rationalen Zahlen, die Ausgabe rundet nach aussen. Damit gelten |u_Ende| ≤ 0,00002232058 und |h_Ende| ≤ 4,527501·10⁻⁸.

Bei unterbrochenem zweiten Zweig ist A = 0. Dann bleibt |h| ≤ 10⁻⁶ und u(t) = u₀ exp(−γt). Mit |u₀| ≤ 0,010110001 folgt |u_Ende| < 2,966·10⁻¹². Die zusätzliche Verschiebung während des Dämpfens liegt höchstens bei |u₀|/γ. Auch der erste unterbrochene Zweig ist erfasst, weil die neutralen Eingangswerte innerhalb derselben Schranken liegen.

Bei angeschlossener Feder ändert sich q während des Eingriffs höchstens um (|h₀|+max |h|)/995 < 9,301·10⁻⁹. Vor dem Eingriff wird die freie Drift ab H hinzugerechnet. In beiden Varianten gilt nach H durchgehend |q| < 4,963·10⁻⁶. Die Einzelkräfte des Rücklaufs sind durch 1005 k_max max |h| + μγ_max max |u| < 5,736·10⁻⁷ beschränkt. Die Schwerpunkte laufen frei, da die Kräfte innerhalb von B entgegengesetzt sind und C getrennt ist. Die Schwerpunkttempi bleiben unter 2,02 für B und höchstens 10⁻⁵ für C. Zusammen mit den halben Relativgeschwindigkeiten und den älteren Einzelgrenzen liegen beide Paare bis zum Ende innerhalb von 0,020313 Wegbetrag. Der neue Wärmeeintrag ist höchstens 2,556·10⁻¹⁵, begrenzt durch die anfängliche relative Bewegungsenergie einschliesslich der freigegebenen Feder. Im offenen Zweig ist nur die Bewegungsenergie verfügbar. Das stellt weder den Schieber noch den Wärmespeicher in ihren Ausgangszustand zurück.

## N942 · Lagefehler und geschütztes Signal

Aus h′ = A q′ folgt für jedes feste A ≠ 0 eine exakte Erhaltungsgrösse

    q(t) − h(t)/A = q₀ − h₀/A.

Der Bezugspunkt q₀ wird beim Wiederankoppeln übernommen. Die Feder hat keinen Zugang zum früheren Mittelpunkt der Eingangsbox. Für 003120210/64 gilt allein unter der notwendigen Bedingung |h_Ende| ≤ 10⁻⁶

    q_Ende ≥ q₀ − (|h₀|+10⁻⁶)/995 ≥ 3,42710968·10⁻⁶ > 3,40925·10⁻⁶.

Die angegebene untere Grenze verwendet die ungekürzten Werte der Rechnung. Die dynamisch engere Endhülle liefert q_Ende ≥ 3,42806921·10⁻⁶. Um die Lagegrenze zu erreichen, wäre für diesen Zeugen ein Endhub von mindestens 18,77039·10⁻⁶ im Betrag nötig. Selbst während des gesamten Eingriffs bleibt q ≥ 3,42340557·10⁻⁶. Eine andere Ablesezeit im selben Rücklauf behebt das Problem daher nicht. Der Ausschluss für den Zeugen beruht auf dem festen Hebel, dem übernommenen Kontaktpunkt und dem erlaubten Anfangshub.

C bleibt ab der tatsächlichen Übergabe frei. Für die [analytische](elastik.json) und die [zweite](reihe.json) Rechnung werden die jeweils weiteren Grenzen verwendet. Bis zum spätesten Endtermin ergibt sich

    |q₃| ≤ 2,249088·10⁻⁶ + 0,010216734 · 0,000092844533 < 3,197657·10⁻⁶.

Die aktive Geschwindigkeit liegt im korrekten Vorzeichen zwischen 0,009467919 und 0,010216734 im Betrag, die neutrale höchstens bei 0,000332441. Das gilt auch während des Rücklaufs, weil das festgehaltene Federende keine Kraft an C weitergibt.

Die Rechnung rekonstruiert aus den 55 Matrixschlüsseln jeweils 84 Dreierwahlen mit Kopien und Sperren. 232 Nein, 48 Ja mit einem gemeinsamen Elternort und 16 Ja mit zwei gemeinsamen Elternorten bleiben anwendbar. Die fünf Betriebsarten und je drei Verdrahtungen der beiden Übergänge werden mit den Intervallen und Vorzeichen beider Vorgängernachweise verglichen. Von 13 320 Zuordnungen sind 8 584 neutral, 2 368 positiv und 2 368 negativ. Davon haben 4 440 einen unterbrochenen zweiten Zweig. Die Zahlen zählen Modellfälle. Die Prüfroutine liest die zertifizierten Eingangsgrenzen aus dem Vorgängerpaket und berechnet die neue Phase ohne Profilwahl am Gerät.

**Folgerung für den Entscheid.** Der direkte positive Zeuge verletzt eine notwendige Bedingung der Teilrückstellung. Der Befund gilt für die festgelegte Rückkopplung. Andere Zentriermechanismen und die Rückkehr der ganzen Vorstufe sind damit nicht beurteilt.
