# SW152 · Welche Grenze wirkt tatsächlich am Eingang?

[Plan](Pruefplan.md) · [Eigenständiges Programm](gegenrechnung152.py) · [Daten](gegenrechnung152.json)

Alle Zahlen sind Modellwerte. Zeit in ps, Lasten in fF, Widerstände in Ω. Die Spannung v ist auf den Logikhub U normiert. Die unabhängige Rechnung importiert keine Studienprogramme.

## 1 · Reguläre Ansteuerung, Last und Ladung

Seien R und C die alten Werte aus SW131 und c die zusätzliche Kapazität. Dann sind R′ = R + Rₛ, C′ = C + c und τ = R′ C′ / 1000. Für einen eingeschwungenen Sprung betragen die Zeit bis zur halben Höhe τ ln 2 und die zusätzliche Laufzeit gegenüber demselben SW131-Treiber

    Δt = (Rₛ C + R c + Rₛ c) ln(2) / 1000.

Die Kompensation von 1 ps bleibt in beiden Fällen gleich. Sämtliche Zuschläge sind monoton. 1792 Ecken der einzelnen Lasten und Widerstände liefern die folgenden Hüllen. Die letzte Spalte addiert nur Δt zur **bedingten** Hülle von 49,95 ps.

| Aufbau | C′ | τ | Δt maximal | P bei isoliertem Sprung |
|---|---:|---:|---:|---:|
| Rₛ | 21–139 | 0,42210–4,19780 | 0,01926949 | 49,96926949 |
| Cₛ | 21,5–140 | 0,43000–4,20000 | 0,02079442 | 49,97079442 |
| W | 21,1–139,25 | 0,42200–4,17750 | 0,00519860 | 49,95519860 |
| RCW | 21,6–140,25 | 0,43416–4,23555 | 0,04543580 | 49,99543580 |

Damit erlaubt das 0,05-ps-Budget am ungünstigsten Sprung für Rₛ allein höchstens 0,518955 Ω, mit 1,25 fF Zusatzlast höchstens 0,246950 Ω. Ein stärkerer Serienwiderstand wäre gegen das Zeitbudget neu zu belegen.

Aus dem eingeschwungenen Ruhezustand erfordert der halbe Hub eine Ladungsänderung C′ U/2. Die kleinsten Beträge in fC je Volt sind 10,50, 10,75, 10,55 bzw. 10,80 in Tabellenreihenfolge. Eine vollständige Rückkehr erfordert denselben Betrag mit umgekehrtem Vorzeichen. Die Nettoänderung am Kondensator ist null. Die Bewegung ist auf beiden Seiten des Hubs spiegelbildlich. Je zusätzlichem vollständigem Ausflug wächst die absolute Ladungsbewegung. Eine enge Folge nahe der Schwelle muss dagegen nicht jedes Mal beim Plateau beginnen. Bei intaktem Abstand m von der Schwelle beträgt der erforderliche Ladungsunterschied zur intakten Probe mindestens m C′ U.

Mit regulärem Treiber u in [0,1] und ohne parallelen Strom gilt τ v′ = u−v. Die Stromgrenze U/R′ beträgt für 1 V höchstens 49,7513 mA mit Rₛ bzw. 50 mA ohne. Die **tatsächliche** Steigung ist durch S = 1/τ beschränkt. Für die Differenz zweier solcher Verläufe bei gleichem τ genügt K = 2/τ. Nur für diese Differenz liefert der Mindestabstand m die untere Gesamtfläche m²/K, siehe [SW142](../sw141_sw150_v1_0/SW142_Gegenrechnung.md). Der Leser sieht keine kontrafaktische Referenzspannung.

## 2 · Zeit und nahe Folgewirkungen

Zwischen zwei Marken bei Abstand D ist die gemeinsame Phase bei Ortszeit s höchstens min(L+s/10⁶, 22+(D−s)/10⁶) im Betrag, auch bei Driftumkehr. Anfang L = 16, danach 22. Für 32 µs ergeben sich 35 ps im ersten und 38 ps in den inneren Abschnitten, im 60-ns-Schlussabschnitt höchstens 22,03 ps. Das Raster prüft alle 2 880 060 Punkte an 92 Marken mit vollem lokalem Ansatz 12 ps und erhält 49,999750 ps. Das ist eine Prüfung der Taktrechnung unter der Laufzeitforderung. P und Q liegen relativ höchstens 23 ps auseinander, W folgt der Anforderung mit eigenem Versatz bis 4 ps. Der früheste benötigte W-Eingang ist 750−50−12,6 = 687,4 ps ab Vorlauf. Die letzte W-Apertur endet mindestens 188 ps vor Schluss. Bis zur frühesten Meldung bleiben 190−64−12 = 114 ps. Der Mindestabstand der Anforderungen ist 975,999 ps. Erholung bis zur erneuten Leerprüfung hat an W mindestens 105,999 ps und an der Zelle 45,999 ps Reserve nach [SW132](../sw131_sw140_v1_0/SW132.md). Das Ende benötigt die Schlussmarke und die bisherige Freigabesperre.

Für isolierte 5-ns-Pflichtkontrollen im Toleranzband gilt nach [SW92](../sw91_sw100_v1_0/SW92.md) mindestens 411 ps Abstand zwischen regulärer Komparatorflanke und Sollprobe. Nach Abzug von 50 ps, 20 ps Fenster und der Kompensation bleiben konservativ 330 ps Einschwingen. Die deterministische Restabweichung ist durch exp(−330/4,23555) < 1,46·10⁻³⁴ begrenzt. Dort ist m ≥ 1/2 − 1,46·10⁻³⁴ möglich. Für frei verschiebbare Anregungen mit regulärer Flanke nahe t fehlt diese Schranke. Für einen intakten W genügt zur sicheren Freigabe des richtigen Bits beispielsweise ein Plateauabstand unter 0,20 auf der ganzen Apertur. Das ist keine Forderung an sämtliche gesperrten Serien.

**Folgenprobe mit zwei externen Datenpulsen.** Verwende 3 ns Hoch aus Ruhe, Pause p, erneut 3 ns Hoch. Im [SW92-Anschlussmodell](../sw91_sw100_v1_0/SW92.md) seien B = 2 000 000/4023 mV, T = 1 100 000/4023 ps, q = 250 mV, H = B(1−exp(−3000/T)). Eine C-Treiberlücke g = 2,891 ps entsteht für

    p = T ln[(H/B) (1 + (B/q−1) exp(g/T))] = 189,394306836332 ps (gerundet).

Das folgt aus dem Abfall nach T ln(H/q) und dem Wiederanstieg ab der Restspannung H exp(−p/T). Bei maximalen Altwerten und τ = 4,17 fällt D bis 0,49993091 und unterschreitet 1/2 für etwa 0,00115243 ps. Mit maximalen Zuschlägen liegen die Minima bei 0,50223152 (Rₛ), 0,50241273 (Cₛ), 0,50055355 (W) bzw. 0,50532374 (RCW). Die kurze Querung entfällt. Ein identischer Bezug auf jede alte Flanke ist somit nicht allgemein möglich. Ob diese Folge freigegeben wird, entscheidet das Gesamtprotokoll. Dieser lokale Test belegt keine Verletzung der ±50 ps bei einer Freigabe.

## 3 · Was die Wächter bedingt garantieren können

Sei b das **gespeicherte** Bit und y = |v−b|. Da b eine der beiden Schienen bezeichnet, ist der Mittelwert von y der Abstand der mittleren Spannung zu b. Falls das Bit am Eingang verschieden ist, gilt y(0) ≥ 1/2 mit s = 0 an der Anforderung. Diese Prüfung benötigt keinen Zugriff auf das intakte Vergleichssignal.

**M.** Für 32 ps Mittelung, Fehler ±0,01 und Achtelrundung meldet M bei einer Fläche unter 32(1/16−0,01) = 1,68 ps garantiert die zulässige Stufe. Über 32(1/16+0,01) = 2,32 ps ist das Veto garantiert. An den Grenzen ist die Rundung nicht eindeutig. Wegen |δ| ≤ 4 enthält jedes Fenster [−12,12]. Bei tatsächlicher Steigung ≤ S ist die Fläche allein dort mindestens

    ∫ max(0, 1/2−S|s|) ds = 12−144 S  für 0 ≤ S ≤ 1/24,
                           = 1/(4S)    sonst.

S < 1/9,28 ≈ 0,107759 je ps genügt für das Veto. Die reguläre Steigungshülle allein erbringt diesen Nachweis nicht.

**W bei reiner Steigungsgrenze.** Die Dreieckshülle aus dem vorigen Absatz ist symmetrisch und nach aussen fallend. Für Fenstermitten |r| ≤ 0,1 ist der Mittelwert bei |r| = 0,1 am kleinsten. Das Flächenintegral bei r = 0,1 minus 0,25a ist konkav in a, denn die beiden Randbeiträge zur Ableitung fallen für a ≥ 0,4. Bei S* = 5(√5−1)/4 sind die Integrale an den Enden 0,2−0,05 S* > 0,10 und 0,1−0,02 S*+1/(8 S*) = 0,15. Für S < S* liegen alle Mittel strikt über 0,25. Stetigkeit verlängert die Überschreitung über 0,20 ps hinaus. Für S > S* fällt das Minimum bei a = 0,6 unter 0,25, auch bei geringfügig erhöhter Spitze. Diese Aussage über die reine S-Klasse nutzt die Einpolgleichung noch nicht.

**Stärkerer Nachweis für W am beschränkten Einpol.** Betrachte als Zusatzannahme einen intakten Widerstandspfad, u in [0,1] und einen lokalen Strom i mit |R′ i/U| ≤ λ. Rechne λ = 0 und λ = 0,05. Für den zweiten Fall genügt ein gemeinsames Limit von 1,6556 mA je Volt. Bei beiden W-Kandidaten gilt τ ≥ t₀ = 0,422 ps. Setze H = 1/2+λ. Der effektive Treiber für y bleibt in [−λ,1+λ]. Vorwärts aus dem kleinsten bzw. rückwärts aus dem grössten Treiber ergibt sich die untere Hülle

    y(s) ≥ max(0, 1+λ−H exp(−s/t₀))    für s ≤ 0,
    y(s) ≥ max(0, H exp(−s/t₀)−λ)       für s ≥ 0.

Sie gilt auch bei beliebig vielen Wechseln. Die Hülle wächst bis 0 und fällt danach. Auf jedem verschiebbaren Fenster, das 0 enthält, ist ihr Integral konkav in der Fenstermitte, weil der rechte Randwert fällt und der linke steigt. Rechts ist die Hülle mindestens so hoch wie im gleichen Abstand links, denn exp(x)+exp(−x) ≥ 2. Unter den Mitten von −0,1 bis +0,1 ps ist daher −0,1 am ungünstigsten.

Setze d = t₀ ln((1+λ)/H) < 0,3 und B = a/2−0,1. Am ungünstigsten Fenster liegt sein linker Rand vor −d. Der positive Teil rechts reicht mindestens bis B. Das Integral wird

    F(a) = (1+λ)d + t₀ λ − B λ − H t₀ exp(−B/t₀).

F(a)−0,25a ist konkav. Zur Prüfung genügen beide Enden. Für a = 0,4 und 0,6 betragen die unteren Mittelwerte bei λ = 0 rund 0,315064 und 0,268584. Bei λ = 0,05 bleiben 0,298724 und 0,255212. Das Programm sichert die strikte Grenze > 0,25521 zusätzlich mit rationalen Reihenabschätzungen und prüft je 40 401 Lagen und Breiten numerisch. Die kausalen Mittel enden bei r+a/2 zwischen 0,1 und 0,4 ps. Dieser Bereich liegt streng innerhalb jedes erlaubten W-Zeitfensters. Die Überschreitung dauert wegen Stetigkeit strikt länger als 0,20 ps. Das zu b gehörende Flag sperrt also selbst bei ungünstigsten Schwellen und Zeiten, sofern W selbst intakt ist.

## 4 · Grenze des Zusatzsatzes

Der Plan garantiert weder den intakten Ausgangswiderstand von C noch das lokale Stromlimit.

* Bei kurzgeschlossenem Treiberwiderstand vor Rₛ begrenzt allein Rₛ = 0,10 Ω den eingespeisten Strom bei 1 V auf 10 A. Mit 21,6 fF ergibt sich τ = 0,00216 ps. Ein 0,01-ps-Treiberpuls aus Ruhe erreicht 0,99024 Hub, seine ganze Fläche beträgt 0,01 ps. Das W-Mittel ist stets höchstens 0,025. Das ist eine lokale Modellgegenprobe zur W-Garantie, keine Behauptung über ein reales Bauteil oder eine vollständige Serie.
* Hinter Rₛ kann ein innerer Störstrom je Volt C′ dΔv/dt + Δv/R′ die Spannung ändern (Sekunden und Farad). Rₛ begrenzt hier nur den Beitrag über den Treiber. Cₛ erzwingt Ladungsbewegung, aber keine Mindestdauer ohne zusätzliche Stromgrenze. Auch für endliche glatte Störungen können die nötigen Spitzen von Fall zu Fall wachsen. Der Vertrag lässt dies zu. Eine neue, unabhängig garantierte Stromgrenze müsste die Summe aller örtlichen Pfade einschliesslich Entladung erfassen. Die vollständigen Beobachtungen sind Gegenstand von SW154.

Reproduktion ohne Zufallsauswahl unter Python 3.12 mit Standardbibliothek.

```sh
python3 -IBS gegenrechnung152.py | cmp - gegenrechnung152.json
```
