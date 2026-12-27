# N83 · Kann ein einziges zusätzliches Ereignis die Gabel ausgleichen?

**Ein Zwischenort kann die gemeinsame Uhr F von ihrer Last befreien. Fordern wir am selben Schnitt auch den Ausgleich des Zwischenorts Z, scheitern alle 13 675 geprüften Ordnungen für jede zulässige Zwischenuhr.** Das Ergebnis gilt für den festen alten Takt und die beiden vorgeschriebenen Quervergleiche. Es ersetzt keine gemeinsame Neuberechnung aller Uhren.

## 1 · Was bei einer Geburt lokal entschieden werden kann

Ausgangspunkt sind der [N79-Test](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e70c39acd71102eaa864f3e387a80c7ee13d3b4e/research/rax_cqg/dust_collapse/x6_scale_n73_n79_v1_0/pruefung/n79/Herleitung.md) und seine N68-Präparation. Die alten Modellzeiten sind −5/4, 0, 1, 2, 3 und danach je Arm 4, 5, 6, 7. Bei 3 liegt F. Wir suchen die kleinste Änderung der Zahl der Ereignisse. Das Motiv für die folgenden Regeln ist, dass bei mitbewegten Armen in der getesteten Staubfamilie mindestens die Kontakte A₁ ≺ B₄ und B₁ ≺ A₄ nötig sind. Diese Bedingung allein sichert keine Einbettung.

Ein markiertes, zeitgesteuertes Vorschlagsmodell erzeugt mögliche Erweiterungen. Drei unabhängige faire Münzen dienen als einfache, frei gewählte Kontrolle.

* F erzeugt entweder direkt zwei Armstarts bei 4 oder ein Relais Z bei 3,5, das seinerseits beide Starts bei 4 erzeugt.
* Jeder Armort vor der vierten Stufe erzeugt seinen Nachfolger einen Modelltakt später. Jeder erste Armort sendet mit Wahrscheinlichkeit 1/2 zusätzlich einen Kontakt zum vierten Ort des jeweils anderen Arms, der nach drei Takten eintrifft. Der Empfänger vereinigt die Vergangenheiten seiner direkten Eltern einschliesslich der Eltern selbst.
* Es gibt keine Prüfung künftiger Lasten bei der Geburt. Die Münzen sitzen an den Erzeugern. Armkanal, Gegenkanal, Restlänge, Laufzeiten und die Zusammenführung am Ziel sind Vorgaben. Die Regel ist lokal auf diesen Kanälen und unter Umbenennung der markierten Ereignisse kovariant. Sie liefert weder die Kanäle noch eine räumliche Lokalität aus der unmarkierten Ordnung. Ein Austausch der Arme vertauscht die beiden gleichverteilten Kontaktentscheidungen.

Die acht Ausgänge haben je Masse 1/8 vor dem Zusammenfassen spiegelgleicher Fälle. Ohne Querkontakt gibt es 70 lineare Erweiterungen pro Relaiswahl. Jeder Kontakt verbietet genau eine davon, nämlich einen ganzen Arm vor dem Beginn des anderen. Der Test baut alle 552 Abläufe aus den direkten Eltern erneut auf. Innerhalb jedes Ausgangs ergibt sich dieselbe Ordnung. Beide Kontakte zusammen haben Masse 1/4. Wer alle markierten Abläufe gleich gewichtet, erhält dagegen 136/552 = 17/69. Das wäre ein anderes Mass. Die linearen Erweiterungen sind alternative Auswertungsfolgen einer realisierten Ordnung. Sie sind keine Zeitmessungen. Die Erzeugung selbst verwendet den gesetzten Takt.

Alle acht Fälle haben zulässige Gewichte. Nur der Fall ohne Relais und ohne Querkontakt gleicht F aus. Es handelt sich um einen Test von Vorschlägen vor einer etwaigen Auswahl durch die Wirkung. Ein nachträgliches Verwerfen nach der Endlast wäre eine zusätzliche Auswahlregel. Zum Vergleich behandeln [Rideout und Sorkin](https://arxiv.org/abs/gr-qc/9904062) stochastisches sequentielles Wachstum unter eigenen Kausalitäts- und Kovarianzbedingungen. Deren vollständige Bedingungen sind hier weder vorausgesetzt noch nachgewiesen.

## 2 · Die Zwischenuhr freigeben

Wir halten die alten Zeiten fest und berechnen **alle** Gewichte ab F aus den neuen Intervallen. Verwende Vierteltakte T = 4t und u = 4(t_Z − 3). Sei cᵢⱼ für 0, 1, 2, 3 Zwischenorte der Reihe nach 1, −9, 16, −8 und sonst null. Für i ≺ j setze Δᵢⱼ = Tⱼ − Tᵢ. Die N79-Gleichungen mit z = 1062/137 lauten in ganzzahliger Skalierung

    Wⱼ = 1096 + Σᵢ cᵢⱼ Δᵢⱼ²
    wⱼ = 531 Wⱼ / (137 · 8 · 4096)
    Pₖ = Σᵢ≺ⱼ (δᵢₖ − δⱼₖ) cᵢⱼ Wⱼ Δᵢⱼ
    Rₖ = 531 Pₖ / (137 · 32 · 4096)       für k = F, Z.

Dies sind partielle Uhrableitungen bei festgehaltenen Gewichten, danach auf der Gewichtslösung ausgewertet. Die älteren Spalten vor F können zu diesen zwei Reaktionen nichts beitragen. Bei fester Ordnung hat W höchstens Grad zwei und P höchstens Grad drei in u.

Mit Z vor beiden Armstarts und ausschliesslich den zwei erforderlichen Querkontakten ergibt sich

    P_F = −273792 + 111992u − 5456u²
    P_Z =  599456 − 216640u + 22344u² − 676u³.

Der erste Ausdruck wechselt im Intervall (2,836798, 2,836799) das Vorzeichen und steigt dort strikt an. Rationale Einschliessung der Monome liefert überall in diesem Intervall 0 < w < 1 und 4,414 < R_Z < 4,415. Wir finden also t_Z ≈ 3,7092 für R_F = 0. Diese Uhr wurde nachträglich gelöst. Eine kontinuierliche Ziehung mit Dichte trifft den einzelnen Wert mit Wahrscheinlichkeit null. Spätere Fortsetzungen oberhalb der vierten Armorte haben bereits mindestens vier Zwischenorte über Z. Sie können diese Last in diesem Beispiel nicht mehr ändern.

## 3 · Was bleibt bei beliebigen Kontakten?

Die Einschränkung jeder erweiterten Ordnung auf die alten Ereignisse ist transitiv. Von den 196 transitiven N79-Tabellen haben 169 beide erforderlichen Quervergleiche. Wir lassen alle 169 zu, auch wenn ihre Gewichte vor der Erweiterung unzulässig waren.

Fordere F ≺ Z und 3 < t_Z < 7. An jedem Arm sind die Vorgänger von Z zwingend ein Präfix und die Nachfolger ein Suffix. Bezeichne mit a,b die beiden Präfixlängen und mit c,d die Längen vor dem jeweiligen Suffix. Dann gilt

    g = max(a,b) ≤ 3,   g ≤ c,d ≤ 4,
    3 + g < t_Z < 4 + min(c,d),   t_Z < 7.

Diese Zahlen legen sämtliche Vergleiche mit Z fest. Umgekehrt bleibt nach der Transitivitätsprüfung für jede so erzeugte Tabelle ein nichtleeres Zeitfenster. Gleichzeitig mit einem unvergleichbaren Ort auftretende Geburten sind mit erfasst. Die Zahl der Ordnungen unterscheidet die beiden Arme und zählt jede Tabelle einmal.

| g | Erweiterungen | Davon mit gemeinsamer Nullstelle |
|---|---:|---:|
| 0 | 3 003 | 0 |
| 1 | 4 971 | 0 |
| 2 | 3 685 | 0 |
| 3 | 2 016 | 0 |
| Gesamt | 13 675 | 0 |

Für jedes Paar P_F, P_Z endet die euklidische Polynomdivision über den rationalen Zahlen mit einem konstanten, von null verschiedenen Rest als letztem Nichtnullrest. Der Code multipliziert vor jedem Abzug mit dem führenden Koeffizienten des Divisors. Dies vermeidet Brüche und erhält den gemeinsamen Teiler bis auf konstante Faktoren. Damit fehlt sogar eine gemeinsame komplexe Nullstelle. Eine zweite Auswertung prüft beide Polynome an vier verschiedenen Argumenten durch zentrale Wirkungsdifferenzen. Diese Argumente dürfen ausserhalb des physikalischen Zeitfensters liegen, weil nur die Polynomidentität bei fester Tabelle geprüft wird.

## 4 · Reichweite

Die Aussage betrifft den Schnitt nach vier Schichten. Ein noch offenes Z darf eine Last tragen. Eine spätere Entlastung ist in anderen Tabellen denkbar. Mehrere Zwischenereignisse und veränderte alte Uhren sind offen. [Bewegliche Testteilchen](../bewegung/Herleitung.md) sind ein getrennter Vergleich. Wir haben den Kontaktgraphen variiert. Aus X6 folgt bisher kein Bewegungsgesetz für die räumlichen Positionen. Die neue Schranke beruht auf den Uhren und den Ordnungen und benötigt keine ausgedachten Raumkoordinaten.
