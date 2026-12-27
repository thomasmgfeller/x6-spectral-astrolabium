# N122–N124 · Was kostet die Stabilisierung bei verzögerten Messungen?

Im linearen, gleichförmigen Innern mit Querwegen lassen sich beide Störungen durch eine aktive Zusatzregel in endlicher Zeit beseitigen. Der gleichsinnige Kanal braucht dabei eine sehr grosse Stelllast. Die Rechnung gibt weder eine physikalische Energiequelle noch eine Regel zum Erzeugen neuer Ereignisse an.

## Strecke und Messung

Wir verwenden unverändert die [beiden Zeilen aus N112](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/14990cc30f98a7f21a3797430b3a280a814a8481/research/rax_cqg/dust_collapse/x6_scale_n109_n118_v1_0/pruefung/quer/Herleitung.md) für die lineare Vorwärtsrechnung. x ist der Zeitfehler relativ zum vorgegebenen Hintergrund mit Schritt 1/16. Für x, Fremdlast p und Stelllast u nehmen wir jeweils die halbe Summe (+) und halbe Differenz (−) der zwei Armwerte. Eine Einheit pro Sektor entspricht damit zwei Armwerten von Betrag eins. Die Lasten sind in den Einheiten der Vorserie angegeben. Mit D(s) = Σ Dᵢ sⁱ, Dᵢ = D₈₋ᵢ gilt

    +   D₀…D₄ = −73240, −154481, 80682, −8261, 310600
    −   D₀…D₄ = 219720, −136431, 82980, −14105, 318216
    Σᵢ₌₀⁸ Dᵢ x[j+4−i] = 128 (p[j]+u[j]).

Die Berechnung von x[j+4] legt eine bestimmte Fortschreibung fest. Wir verlangen keine weitere Bedingung am Ende. Der Regler erhält keine direkte Meldung über p. Bei einem Impuls p[0]=1 aus Ruhe ist der erste geänderte Wert x[4]. Die Stelllast kann also frühestens bei Index d=4 reagieren, wenn nur die lokal vorliegenden Zeitwerte bis j beobachtet werden. Warten beide Stationen auf den vollständigen Messsatz bis j−3, ist d=7. Das sind Festlegungen der Schnittstelle. Ein direkter Impulseingang oder ein früherer Zugriff auf bereits rechnerisch bestimmte Zeiten würde die Schranke ändern.

## N122 und N123 · Notwendige Stelllast

Sei u vor d null, wie bei einer ruhenden, auf null abgeglichenen Steuerung. Die Aussage gilt auch für Differenzen zweier Verläufe mit identischer Anfangspräparation. Für beschränktes x und endliches L = Σ u[j]² konvergieren die erzeugenden Reihen für |s| < 1. Aus Ruhe gilt

    D(s) Σⱼ≥₀ x[j+4] sʲ = 128 (1 + Σⱼ≥d u[j] sʲ).

Für jede innere Nullstelle z von D muss Σ u[j] Re(zʲ) = −1 gelten. Die Cauchy-Schwarz-Ungleichung und die geometrische Reihe liefern

    L ≥ 1 / Σⱼ≥d Re(zʲ)²
      = 2 / ( |z|^(2d)/(1−|z|²) + Re( z^(2d)/(1−z²) ) ).

Bei unendlichem L gilt die untere Schranke ohnehin. Ein reelles z vereinfacht den Ausdruck zu (1−|z|²)/|z|^(2d). Für eine komplexe Nullstelle nutzen wir nur die reelle Bedingung. Die Grenze muss deshalb nicht optimal sein.

| Kanal | Kreismitte c | obere Grenze t für den Betrag | L bei d=4 | L bei d=7 |
|---|---|---:|---:|---:|
| N122 gleichsinnig | −0,364422 | 0,364424 | > 2 787,79 | > 1 190 198,09 |
| N123 gegensinnig | 0,652105 + 0,590880 i | 0,88 | > 1,06 | > 2,69 |

Der [Prüfer](test.py) rechnet mit Brüchen. Er entwickelt D(c+w) = Σ bₖ wᵏ und prüft für ε = 10⁻⁶ auf |w| = ε, dass der lineare Term alle übrigen zusammen im Betrag übertrifft. Nach dem Satz von Rouché liegt genau eine Nullstelle im Kreis. Bei reeller Mitte ist sie wegen der Konjugationssymmetrie reell. Aus |c| + ε < t folgt die erste Abschätzung. Für die komplexe Zeile begrenzen wir zusätzlich die Änderung von z^(2d)/(1−z²) gegenüber c durch ε mal die Ableitungsschranke 2d/(1−t²) + 2/(1−t²)².

Die Schranke gilt auch für nichtlineare Regler an dieser linearen Strecke. Wer dem Regler je Einheitsimpuls höchstens L=1 zugesteht, kann also keinen der beiden Kanäle unter diesen Beobachtungsbedingungen stabilisieren. L ist eine Summe von Lastquadraten. Ihre Gleichsetzung mit Energie würde eine gesonderte physikalische Kopplung und Normierung erfordern.

## N124 · Aktive Gegenkonstruktion

Jede Station empfängt mit drei Schritten Abstand die Messungen der Gegenseite und wartet ebenso lange mit der Nutzung eigener Werte. Beide führen den gleichen Rechengang für beide Kanäle aus. Sie speichern die sechs letzten eigenen Befehlsvektoren. Jeder setzt nur den für seinen Arm bestimmten Anteil um, also die Summe in A und die Differenz in B. Wir setzen ideale lineare Stellglieder, bekannte Koeffizienten, verlässliche Übertragung, unbegrenzte Genauigkeit und eine gemeinsame Schichtzählung voraus.

1. Bei j setze die acht Schätzwerte für j−10 bis j−3 gleich den Messungen.
2. Für h von j−6 bis j−1 berechne nacheinander die Schätzwerte für h+4 aus der Strecke mit p[h]=0, den gespeicherten u[h] und den bisher vorliegenden Schätzwerten.
3. Wähle u[j] = Σᵢ₌₁⁸ Dᵢ x̂[j+4−i]/128. Dies setzt die nächste Vorhersage auf null. Den tatsächlichen Wert bestimmt die Strecke mit p[j].

**Nachweis für beliebige Längen.** Sind die sechs gespeicherten Befehle korrekt, startet die Differenz aus echter und vorhergesagter Strecke mit acht Nullen. In den sieben folgenden Gleichungen heben sich alle Stellbefehle heraus, auch der aktuelle. Es bleibt nur die Antwort auf p[j−6] bis p[j]. Bezeichne mit B die ersten sieben Koeffizienten der Potenzreihe von 128/D als Polynom. Dann gilt

    x[j+4] = Σᵢ₌₀⁶ Bᵢ p[j−i].
    u[j]   = Σᵢ₌₇¹⁴ Cᵢ p[j−i],    C = D B /128 − 1.

Die zweite Zeile folgt durch Einsetzen, sobald alle neun Zeiten der ersten Zeile folgen. Aus Ruhe mit Nullvorgeschichte gelten beide sofort. Die Summen der Beträge der Koeffizienten begrenzen die Verstärkung beschränkter Eingaben unabhängig vom Horizont. Auch der Speicher und alle Zwischenrechnungen bleiben dann beschränkt. Der Regler kennt weder Folgeimpulse noch den Stopp. Ein einzelner Impuls verändert höchstens sieben Zeitwerte und acht spätere Befehle. Ein Ende während dieser Folge lässt offene Randlasten zu.

**Fehler in den zwei Kopien.** Bei gemeinsamen falschen Startbefehlen ist die Historie nach sechs neuen, identisch ausgegebenen Befehlen korrekt. Unterschiedliche Kopien verlangen ein Zusatzprotokoll. Beide Stationen melden den ganzen berechneten Vektor an die Gegenseite und vergleichen bei j die zwei zuverlässig protokollierten Meldungen von j−3. Bei Abweichung setzen beide ihre sechs Arbeitsvektoren vor der Rechnung auf null. Die Messungen und Protokolle bleiben erhalten. Sobald erstmals zurückgesetzt wird, sind alle neuen Vektoren identisch. Höchstens zwei alte Abweichungen können dann noch eintreffen. Sind die ersten sechs Vektoren ohnehin gleich, stimmen beide Speicher bereits überein. Dieser Nachweis betrifft endliche Anfangsfehler bei anschliessend exakter Rechnung. Das Löschen, die Meldekanäle und die Bereitstellung der Stellkräfte sind physikalisch offen.

**Interne Kontrolle.** Für Impulsfolgen der Längen 1, 32, 128 und 512 vergleicht das [Protokoll](Lauf.txt) die gekoppelte Simulation beider Stationen mit der Faltung, auch nach einem absichtlichen Unterschied im zweiten Speicher. In diesem Test liegen die Rücksetzungen bei 3, 4 und 5, danach gilt die erste Formel ab j=11 und die zweite ab j=19. Beim Einheitsimpuls ohne Fehler liegt L in [3 843 211, 3 843 212) bzw. [11, 12). Das zeigt den Preis der aktiven Regel. Der Einheitsimpuls ist eine Normierung der linearen Antwort. Bereits ihr gleichsinniger Spitzenwert von etwa 0,532 übersteigt den Hintergrundschritt. Endliche physikalische Auslenkungen, nichtlineare Stabilität und Toleranz gegen Modellfehler folgen daraus nicht.

## Kausale Auswertung der Strecke

Die skalaren Sektoren sind zunächst eine Rechenbasis. Beim Rücktransformieren kann x[t] auch von x des anderen Arms bei t−1 und t−2 abhängen. Diese Werte dürfen nicht direkt über einen Querweg der Länge drei gelesen werden. Für einen möglichen verteilten Algorithmus nimmt man die beiden Zeitreihen bis t−3 und die **Gesamtlasten** beider Arme bei t−6, t−5 und t−4. Die Strecke kann dann x[t−2], x[t−1] und x[t] nacheinander lokal rekonstruieren. Alle benötigten Daten sind alt genug. Dies setzt einen getrennten Transport der Gesamtlasten ab ihrer Entstehung und eine vorbereitete gemeinsame Vorgeschichte voraus. Der Regler erhält weiterhin nur die vereinbarten Messungen und seine Befehle. Die Aufteilung ist eine zusätzliche Rechenarchitektur. Ein im ursprünglichen Graphen physikalisch realisierter Kanal mit Energiebilanz ist damit nicht nachgewiesen.
