# N245–251 · Wann endet ein Baum, wann trägt ein Netz?

[Prüfer](test.py) · [Protokoll](Lauf.txt) · [Grundgleichungen N216](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/60955f803fcc42b5a6501bf2f79c3d84660fcb1c/research/rax_cqg/dust_collapse/x6_scale_n209_n218_v1_0/pruefung/variation/Herleitung.md) · [Zeitnachweis N218](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/60955f803fcc42b5a6501bf2f79c3d84660fcb1c/research/rax_cqg/dust_collapse/x6_scale_n209_n218_v1_0/pruefung/kontrolle/Herleitung.md)

**Drei Ebenen sind in der geprüften Baumklasse möglich und maximal.** Lässt man Überlappungen zu, gibt es vorbereitete Ordnungen beliebiger endlicher Tiefe. Dafür muss ein Zeuge mehreren Nachfolgern dienen dürfen. Der gemeinsame Stamm trägt bei zunehmender Breite unbeschränkt wachsende Reaktionen.

## N245 · Was der nächste Zeuge noch spürt

Zeiten relativ zu 13. Für die Zahl n aller strikten Zwischenorte gilt c(n) = 1, −9, 16, −8, dann 0. A = 68,5, L = 4096·137/1062. An einem freien Ort j gilt

    Mⱼ = A + Σᵢ c(nᵢⱼ)(tⱼ−tᵢ)²,     wⱼ = Mⱼ/L,     0 < Mⱼ < L.

Ein Blatt s¹ schliesst eine Gruppe mit Paarwegen über h, je zwei k und ℓ, q und r sowie Seitenorten p ab. Ein Z der Ebene zwei erhält als direkte Eltern ausschliesslich Blätter mit getrennten Zweigen. Die Zahl n ist 0 bei s¹, 1 bei p und r, 2 bei q, 3 bei ℓ und mindestens 4 bei k und früher. Der direkte positive Beitrag jedes Blatts ist kleiner als der Betrag des negativen Terms seines früheren p. Jedes q hat zwei frühere ℓ mit je −8, die seinen Term mit +16 gemeinsam übertreffen. Alle r tragen negativ bei. Für jede streng geordnete Zeitwahl gilt also

    M₂ < A,    w₂ < 1062/8192 = 0,129638671875.

Bei ursprünglichen Sechsergruppen mit s¹ bei 5,5 und r bei 1,8 folgt bereits aus den drei r je Gruppe M₂ < 68,5 − 27·3,7² < 0. Über zwei solchen Gruppen ergibt der Vorschlag Z = 6 die verworfene Spalte M₂ ≈ −951,799106. Mit dieser Vorbereitung endet der direkte Versuch an Ebene zwei.

## N246–247 · Ein erreichbarer Baum

Vier Sechsergruppen teilen die 59 übrigen Altorte. Zeiten von q, r, s¹, s² und s³ sind jetzt 1,66, 4,60, 4,80, 4,90 und 10,50. Die p-Uhr folgt weiter aus u(68,5+6u²)=T der Grundlösung mit T ≈ 942,861002. Je zwei Blätter liefern ein s², beide s² ein s³. 226 Orte, 72 Zielnullen und zulässige Gewichte, auch bei unabhängigen Fehlern bis ±0,001 an q, r und allen Zeugen. M₃ ≈ 299,314610, R am letzten Zeugen ≈ −138175,158037 bei Sollzeiten. Zwei disjunkte Exemplare über demselben Altbestand mit einem vierten Zeugen bei 10,60 liefern M₄ ≈ −5938,327917. Das allein wäre nur ein abgewiesener Versuch.

## N248 · Ausschluss auch bei anderen Meldezeiten

Vorausgesetzt sind an jedem Blatt m = 4, 6, …, 16 Zweige, eine vollständige Paarung und eine Aufteilung derselben Zweige auf p-Blöcke der Grösse b ≥ 4. Die Grundzeiten v, λ von k, ℓ und die eindeutigen positiven Wurzeln u(b) der Seitengleichung mit demselben T sind fest. Die q-, r- und Zeugenzeiten dürfen beliebig streng entlang der Ordnung wachsen. Jeder höhere Zeuge hat mindestens zwei direkte Eltern der unmittelbar vorigen Ebene. Deren Teilbäume sind ab den Zielzweigen disjunkt. Keine weiteren Eltern oder Ebenensprünge.

Angenommen, ein zulässiges X auf Ebene vier existiert. Wähle einen seiner Elternorte Y auf Ebene drei. Seine Eltern heissen Z. Die Buchstaben stehen auch für die Zeiten. W(D) sei für jeden Zeugen D die Summe der Quadrate seiner Zeitabstände zu allen p und r im eigenen Teilbaum, P(D) die entsprechende Summe über q.

1. Bei X überwiegen die negativen Z-Terme mit −9 die direkten Y-Terme. Jedes Blatt trägt +16 bei und hat mindestens drei frühere p und r zusammen. Also ist die Summe der positiven Blattterme höchstens 16W(X)/3. Die p und r selbst tragen mit −8 bei. Aus 0 < M₄ ≤ A − 8W(X)/3 folgt W(Y) < W(X) < 3A/8.
2. Bei Y überwiegen die negativen Blattterme die direkten Z-Terme. Die Beiträge von p und r haben Faktor 16 und jene der q den Faktor −8. Somit M₃ < A + 16W(Y) − 8P(Y) < 479,5 − 8P(Y).
3. Bei jedem Z deckt der negative p-Term den direkten Blattterm. Nach Weglassen der negativen r-Beiträge erfordert M₂ > 0 somit P(Z) > Σ über seine Blätter (m/2)(Z − λ)² − A/16. Wegen Z > u(b) ≥ u(m) und λ < 1,655 ist jeder Blattsummand grösser als 26. Der Prüfer setzt sieben rationale Untergrenzen für u(m) in das streng steigende Polynom ein und prüft T > 942,86.
4. Unter Y liegen mindestens vier Blätter. P(Y) übertrifft die Summe der P(Z). Selbst bei einem Abzug A/16 je Blatt statt je Z ergibt sich P(Y) > 4(26 − A/16) = 86,875. Damit wäre **M₃ < −215,5**, im Widerspruch zu seiner Zulässigkeit.

## N249–250 · Geteilte Vorgänger bei fester Breite

Wir ändern genau die Trennung der Teilbäume als topologische Voraussetzung und wählen neue Zeiten der hohen Zeugen. Über n getrennten Sechsergruppen der N246-Präparation erzeuge n Zeugen je Ebene. Jeder übernimmt alle Vorgänger der unmittelbar darunterliegenden Ebene ausser einem. Die ausgelassenen Vorgänger sind durch eine Bijektion festgelegt. Für Ebene j gilt dⱼ = 4,8 + 0,1(j−1). Jede Elternliste innerhalb der Zeugen ist verschieden. Die Bijektion und die gemeinsame Gruppenliste sind zusätzliche Eingaben.

Bei n = 3 scheitern bereits alle drei Vorschläge der Ebene drei mit M ≈ −453,285675. Unter anderem wirken sechs q mit Koeffizient −8. Bei n = 6 hat jedes s² fünf Eltern und M₂ ≈ 46,237142. Jeder Grosselternort liegt über vier oder fünf verschiedene Zwischenorte vor dem höheren Zeugen. Frühere Beiträge verschwinden ebenfalls. Somit folgt für jede Ebene j ≥ 3 exakt

    Mⱼ = A + 5·0,1² = 68,55.

Bei den Sollzeiten trägt jeder innere Zeuge ab Ebene drei genau R = 0. Fünf gleiche eingehende und fünf gleiche ausgehende Beiträge heben sich auf. Die sechs Endzeugen tragen je −34,275. Die 323er-Rechnung erreicht vier Ebenen und 108 Zielnullen. Durch Wiederholung entstehen beliebig viele innere Nullreaktionen, während die unteren Lasten bleiben. Jede weitere Schicht ändert die Wirkung um 6·(16 − 1024·(68,55/L)²) < 0. Damit ist die freie Minimierung auch entlang dieser verschachtelten Folge mit unterschiedlichen Zeugenlisten nach unten unbeschränkt.

## N251 · Wachsende Breite mit einem gemeinsamen Abschluss

Für D ≥ 3 wähle B = 2^(D−2) Pakete mit je n Sechsergruppen. Die erste und zweite Zeugenebene liegen wie in N250 innerhalb der Pakete. Ab Ebene drei vereinige jeweils zwei Pakete zu einem Paket mit n Zeugen. Jeder nimmt aus **beiden** vorigen Paketen je alle ausser einem Vorgänger. Die Auslassungen bilden pro Paket eine Bijektion. Nach Ebene D vereinigt ein einzelner Schlussort alle n letzten Zeugen zur Zeit d(D+1). Jeder frühere Zweig liegt in seiner Vergangenheit.

Bei n = 6 bleiben nach Ebene zwei nur die zehn direkten Beiträge, also M = 68,60. Am Schluss gilt M = 68,56. Bei n = 5 sind es acht direkte Beiträge und je Grosselternpaket vier Grosseltern mit drei Zwischenorten, einer mit vier. Für s³ gibt es zwei Grosselternpakete, ab s⁴ vier. Noch frühere Orte haben mindestens vier Zwischenorte, auch p und r vor s³. Es folgt

    M₂ ≈ 50,689714,   M₃ = A + 8·0,1² − 8·8·0,2² = 66,02,
    Mⱼ = A + 8·0,1² − 8·16·0,2² = 63,46   für 4 ≤ j ≤ D.

Am Schluss weist jeder Grosselternort vier Zwischenorte auf, also M = 68,55. Die Gleichungen beweisen Zulässigkeit für jedes endliche D bei Sollzeiten. Pro Sechser bis s¹ kommen zum gemeinsamen Altbestand 41 Orte. Hinzu kommen n(2B−1) Zeugen und ein Schlussort. Somit m = 6nB und N = 60 + 43nB − n. Die vollständigen Rechnungen für D = 4 ergeben

| n | N | Zielnullen | Gesamtwirkung | R am Schluss |
|---:|---:|---:|---:|---:|
| 5 | 915 | 360 | −24091,092949 | −34,275 |
| 6 | 1086 | 432 | −28848,323901 | −41,136 |

Das ist eine Familie separat vorbereiteter endlicher Ordnungen. Eine bestehende Endabnahme wird nie nachträglich aufgetrennt. Eine fortlaufende Erzeugung der wachsenden Breiten aus einem festen Stamm ist offen.

**Preis der Überlappung.** Die unteilbare Weitergabe eines ganzen Blattpakets an genau einen Zeugen entfällt. Sind dagegen zwölf gesetzte Einheiten je s¹ getrennt übertragbar, kann jeder Zeuge seinen Bestand gleichmässig auf n−1 Ausgänge verteilen. Bei n = 5 sind das zunächst je drei Einheiten. Ab Ebene drei verdoppelt sich der Bestand pro Zeuge bei jeder Vereinigung, der Gesamtbestand bleibt 12nB. Der Schlussort sammelt alles ein. Bei n = 6 erfordert diese symmetrische Aufteilung bereits 12/5 je erster Kante. Das Verfahren liefert weder die Kontaktlisten noch eine physische Sperre oder eine Zerlegung vollständiger Information.

**Lastgrenze.** Für A₄ und B₄ gilt je R(m) = C − 1080m mit C ≈ −11661,759746. Von jedem neuen Zielzweig wirkt hier nur e bei drei Zwischenorten mit −8·6·22,5. Die 59 Altreaktionen bleiben jeweils gegenüber dem Start derselben Breite erhalten. Bei wachsender Breite ist ihre Norm unbeschränkt. Über eine physikalische Energie sagt dies nichts aus.

## Reproduktions- und Fehlergrenzen

Wie in [N238](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/60955f803fcc42b5a6501bf2f79c3d84660fcb1c/research/rax_cqg/dust_collapse/x6_scale_n229_n238_v1_0/pruefung/kontrolle/Herleitung.md) nutzt das Programm das N218-Zentrum für v, λ, u(6) mit Radius 10⁻²⁴ und neue Bisektion für die g-Zeiten auf dem Gitter 10⁻⁴⁰. Der Schnitt von Zukunft und Vergangenheit zählt jeden Zwischenort genau einmal. Die exakten Zielnullen folgen aus N218 je Sechser und der für jedes Ziel geprüften Abschirmung ab q. Der Gitterrest allein wäre dafür unzureichend.

Mit z = 1062/137 und Dⱼ = Mⱼ − A ist die volle Einzelwirkung 1024(wⱼ−1/8)² − wⱼ(19+zDⱼ)/2. Vier Anfangsgewichte bleiben 1/8. Der Test prüft den Ausdruck an allen freien Orten auch gegen 16−1024wⱼ². Jeder frühere Ort i erhält +c(n)(tⱼ−tᵢ)Lwⱼ und j den Gegenwert. Alle R werden summiert und alle neuen Rollen auf innere Gleichheit kontrolliert. Abgewiesene Spalten sind aus Wirkung und Reaktionen ausgeschlossen.

In den sieben Testordnungen gelten höchstens 1100 Orte, Abstände unter 26 und |M| < 6000. Bei Zeitfehler je Ort höchstens 10⁻²⁴ beträgt der Fehler je M höchstens 1100·16·53·2·10⁻²⁴ < 2·10⁻¹⁸. Die obigen Formeln begrenzen dann den Fehler pro R auf unter 10⁻¹¹ und der gesamten akzeptierten Wirkung auf unter 10⁻¹². Für die gesonderten Uhrfehler an q, r und allen Zeugen summiert das Programm pro Spalte |c|ε(2|Δt|+ε), wobei ε die Summe der beiden Fehlerradien ist. Die Gewichtsbereiche im Lauf gelten für die geprüften Tiefen. Eine dynamische Stabilitätsaussage folgt daraus nicht.
