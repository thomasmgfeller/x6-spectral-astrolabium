# Autonomie 5 · Welche Information braucht die Anfangsordnung?

X6 · CST-DUST · 14. Dezember 2026 · Interne mathematische Modellprüfung

## 1. Fragestellung und Ergebnis

Die Anfangskette 0 ≺ 1 ≺ 2 hat nur den identischen Ordnungsautomorphismus. Die beiden Links lassen sich durch den Rang ihres Endpunkts unterscheiden. Auf das isolierte Zweierintervall eingeschränkt sind sie isomorph. Eine Umkehrung der Zeitrichtung wäre ein Antiisomorphismus. Aus der Kovarianz unter Umbenennungen allein folgt weder Gleichheit noch Gegensätzlichkeit der Kopplungen. Beliebige Konstanten a und b in einer linearen Wirkung auf den beiden Abständen illustrieren diese Freiheit.

Die offene Frage aus [Schritt 4](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e36a1c909d5734cbae062b6a7584fec5736f9a09/research/rax_cqg/dust_collapse/p3_autonomie_anfangsgesetz_v0_1/Nachweis.md) lässt sich deshalb schärfer stellen. Kann irgendeine geschlossene Präparation auf den drei Zeiten die stationären Gleichungen erfüllen? Und welche Daten reichen aus, um die Zeit eines inneren Ereignisses festzulegen?

**Satz.** Unter den Voraussetzungen in Abschnitt 2 gilt für jede zulässige Fortsetzung

1. S = δ₀ + δ₁ + δ₂ > 2,6. Damit ist jede Regel mit verschwindender Summe der drei Zusatzreaktionen ausgeschlossen.
2. Die spätere Wurzel bei 18 ist ausgeschlossen. Es gelten t₁₈ < 5,037, w₁₈ < 0,413 und 0 < d = (p₂₀−p₁₇)/ε < 0,08. Das gilt auch bei freien Anfangsreaktionen.
3. Bei 21 nimmt N25 die kleinere Wurzel, N26 die grössere. Für dasselbe Paar aus Reihe und k gilt t₂₁(N26) − t₂₁(N25) > 0,00002, wenn beide Lösungen existieren. Die sonstigen zulässigen Eingaben dürfen hier sogar verschieden sein.
4. Für d = 1/500 gibt es bei gleichem k, K, W, gleicher Reihe und gleichem p in beiden Ordnungen je eine Lösung mit jeweils eigens gewählten Anfangsreaktionen. Die Aussage der lokalen Eindeutigkeit bezieht sich auf die zwei angegebenen Würfel bei ihren jeweils festgelegten Eingaben.

Die Beweise sind deterministisch und computerunterstützt. Die Ordnungen, die speziellen Kopplungen und die Sollzeiten sind Modellvorgaben. Das ist keine Aussage über beliebige kausale Mengen, eine Kontinuumsgrenze oder physikalische Messwerte.

## 2. Vollständige Voraussetzungen

Verwendet wird Variante A mit offenem Ausgang aus Schritt 3. Alle Zahlen sind dimensionslos. E ist die strikte transitive Relation aus Modell.json für N ∈ {25,26}. Es gilt tᵢ < tⱼ auf jeder Relation i ≺ j. Für r strikt dazwischenliegende Ereignisse ist cᵢⱼ der Eintrag mit Index min(r,4) in (1,−9,16,−8,0), beginnend bei 0. Ziehe ε = 10⁻¹¹ auf (15,16), (16,18), (17,18), (18,7) ab, ziehe 89/8 auf (22,7) ab und addiere 19969/256 auf (22,21). Die sechs Änderungen werden übernommen. Ihre Ableitung aus der Ordnung bleibt offen.

    fᵢⱼ = cᵢⱼ wⱼ (tⱼ−tᵢ)
    Gⱼ = Σ_{i≺j} cᵢⱼ (tⱼ−tᵢ)
    Fⱼ = 19 + Σ_{i≺j} cᵢⱼ (tⱼ−tᵢ)²
    Jᵢ = Σ_{i≺j} fᵢⱼ − wᵢ Gᵢ

J ist eine Reaktion der stationären Zeitgleichungen. Eine Identifikation mit Energie, Masse oder einem physikalischen Staubstrom ist unbegründet. Die Summe aller J verschwindet identisch, weil jede Kante zweimal mit entgegengesetzten Vorzeichen eingeht.

- t₀ = 0, t₁ = 1, t₂ = b = 2 + k/2²¹. In Reihe H gilt 1 ≤ |k| ≤ 32, in G gilt 1 ≤ |k| ≤ 6, jeweils ganzzahlig. Die Sollzeiten τ sind diejenigen der zugehörigen Tabellenzeile. Es gilt τ₁₇ = τ₂₀.
- T = N−1. Die Gewichte 0 bis 3 sind 1/8. w₇ = 786361718748578919257229775609 / (2·10³²) und w_T = 2⁻²⁰. An Z = (15,17,20,22) verschwinden die Gewichte. An allen anderen Plätzen gilt 0 < wᵢ < 1.
- Für i ∈ Z ist Jᵢ = pᵢ und tᵢ = τᵢ + (pᵢ + Σ_{j∈Z} pⱼ)/K. Untersucht werden sämtliche |pᵢ| ≤ 10⁻⁷ und K ≥ 2²¹.
- 0 ≤ W ≤ 4096 wird vorgegeben. J₃ = 2²¹(t₃−19/6) − (W−2048), J₇ = 2²¹(t₇−7). Die ersten drei J sind zunächst frei. Die übrigen inneren J sind null. Fⱼ = 0 für j ∈ {4,5,6,11,12,13,14,16,18,19,21,23} sowie 24 bei N26.
- Bei 8, 9, 10 und T werden weder J noch F vorgeschrieben. Alle vier Ausgangszeiten und die Gewichte 8, 9, 10 bleiben frei.
- Die drei internen Reaktionen der Anfangskette sind jˢ = ((1−9b)/8, (b−2)/8, (8b+1)/8). Für i = 0,1,2 gilt δᵢ = Jᵢ−jˢᵢ. Wegen Σ jˢᵢ = 0 gilt S = J₀+J₁+J₂.

**Eingeschlossene Zeiten.** Aus [Schritt 3, Abschnitte 3 und 4](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1dccfd26df03f58c8c0ecad51f9578604804e2f2/research/rax_cqg/dust_collapse/p3_autonomie_startregel_v0_1/Nachweis.md) werden nur die äusseren Zeitgrenzen aus Robust.json benötigt. Die Herleitung verwendet die Ordnung, F, J₃ und |tᵢ−τᵢ| ≤ 5·10⁻⁷/2²¹ auf Z. Aus F₄, F₁₃ und den weiteren Vorgängerzeilen folgt zunächst |J₃| < 1050. Das Intervall [3,165 bis 3,169] für t₃ wird lückenlos in 100 Teile zerlegt. Bei 18 und 21 gehen beide zeitlich zulässigen Wurzeln ein. Eine Bedingung an δ wird dafür nicht verwendet. Für N26 haben 23 und 24 dieselben Vorgänger, dieselbe Gleichung und nur eine kausal zulässige Wurzel. Folglich gilt t₂₄ = t₂₃. Der Volltest berechnet die Einschliessungen erneut. Die alten Ausschlüsse aus Projektionen werden nicht als Prämisse benötigt.

## 3. Beweis der positiven Anfangssumme

### 3.1 Zeit bei 7

Alle Vorgängerzeiten von 7 liegen in [0,t₇). Setze Xⱼ = wⱼ tⱼ. Die Zeilen J₁₁, J₁₂, J₁₄ verschwinden. Ihre eingehenden absoluten Koeffizientensummen sind 26, 20, 43. Beispielsweise gilt

    8 w₈(t₈−t₁₁) = 16 w₇(t₇−t₁₁) + w₁₂(t₁₂−t₁₁)
                       − 9 w₁₄(t₁₄−t₁₁) − w₁₁G₁₁.

Durch Weglassen negativer Terme, Addition von 8 w₈t₁₁ und die Schranke w ≤ 1 folgt die erste Zeile. Analog isoliert man in den beiden nächsten Zeilen die Beiträge von 9 und 10.

    8 X₈  ≤ (16+1+26+8)t₇       < 8·7 t₇
    8 X₉  ≤ (16·7+1+20+8)t₇     < 8·18 t₇
    8 X₁₀ ≤ (1+16·18+43+8)t₇    < 8·43 t₇

Da die ausgehenden Koeffizienten bei 7 gleich 1, −9, 16 sind und die eingehende Absolutsumme kleiner als 120 ist, folgt |J₇| < (7+9·18+16·43+120)t₇ < 1000t₇. Aus der Stellergleichung folgt |t₇−7| < 7000/(2²¹−1000) < 0,0034. Der Beweis verwendet nach aussen erweitert [6,99 bis 7,01].

### 3.2 Linearkombination der Reaktionen

Für einen Vektor y mit y₀ = y₁ = y₂ = 1 und Nullen bei 3, 7, 8, 9, 10, T gilt durch Zusammenfassen der Kanten

    S + Σ_{i∈Z} yᵢpᵢ = Σ_{j≥3, j∉Z} wⱼ Dⱼ
    Dⱼ = Σ_{i≺j} cᵢⱼ (yᵢ−yⱼ)(tⱼ−tᵢ).

Die folgenden Einträge sind in Ereignisreihenfolge ab 0 angegeben und durch 1000 zu teilen.

    N25   1000 1000 1000 0 1640 1640 10435 0 0 0 0 −3984 1188
          −1240 −184 834 1206 1881 0 −2154 0 −15657 2333 4402 0
    N26   1000 1000 1000 0 1640 1640 10348 0 0 0 0 −3984 1194
          −1232 −167 844 1196 1925 0 −1956 0 2118 2118 −30000 −30000 0

Für L = {8,9,10,T} ist jede Zeit grösser als 6. Von L ausgehende Kanten haben yᵢ = yⱼ = 0. Setze daher für j ∈ L die Zielzeit auf 6 und ergänze σⱼ(tⱼ−6) mit σⱼ = Σᵢ cᵢⱼ(yᵢ−yⱼ). Sei Dⱼ° der verbleibende Ausdruck, für die anderen j unverändert. Jeder Ausdruck ist affin. Nach Zusammenfassung gleicher Variablen setzt man bei positiven Faktoren die untere und bei negativen die obere Zeitgrenze ein. Nenne das Minimum mⱼ.

In allen vier Fällen sind die σⱼ und alle verwendeten mⱼ ausser den separat berücksichtigten m₇ und m_T positiv. Es folgt

    S ≥ m₃/8 + w₇ m₇ + 2⁻²⁰ m_T − 10⁻⁷ Σ_{i∈Z}|yᵢ|.

| Reihe | N | Kleinstes geprüft positives m oder σ | Untergrenze S | Eckauswertungen |
|---|---:|---:|---:|---:|
| H | 25 | 0,036729 | 2,626838 | 7’516 |
| H | 26 | 0,028879 | 2,655484 | 11’228 |
| G | 25 | 0,025852 | 2,629064 | 7’516 |
| G | 26 | 0,039986 | 2,657988 | 11’228 |

Die Werte sind abgerundet. Die Gegenrechnung durchläuft je Koeffizient die Ecken der aktiven Zeitintervalle mit ganzen Zahlen. Die 37’488 Auswertungen sind weder verschiedene physikalische Konfigurationen noch statistische Versuche. Lineare Optimierung diente zur Suche der Multiplikatoren. Für die Gültigkeit genügt der ausgewiesene rationale Vektor. Optimalität wird nicht behauptet.

### 3.3 Konsequenz für eine Wirkung auf drei Zeiten

Ist Φ(t₀+a,t₁+a,t₂+a) = Φ(t₀,t₁,t₂) für alle kleinen a und bei festen übrigen Daten, so liefert die Ableitung bei a = 0 für δ = ∇Φ die Identität Σδᵢ = 0. Das widerspricht Abschnitt 3.2. Jede differenzierbare Wirkung auf den beiden Abständen scheitert deshalb, auch mit Rangabhängigkeit, beliebiger Nichtlinearität oder Kreuztermen. Die Untergrenze gilt für die ganze Menge der Lösungen mit den Voraussetzungen aus Abschnitt 2.

Als Negativkontrolle setze Φ = f(t₁−t₀)+f(t₂−t₁), f(s) = −7s + 31(s−1)/(1+2⁵⁰(s−1)²). Mit z = 256k² ist v = 7+31(z−1)/(1+z)² und δ = (−24,24+v,−v). Die drei alten Projektionen A = 0,8δ₀+δ₁+δ₂, B = −δ₁−5δ₂ und P = 2δ₀+3δ₁−9δ₂ liegen auf dem gesamten Gitter über 2,773, 1,707 und 4,032. Dennoch ist S = 0. Die gewählte Skala ist konstruiert. Das Beispiel zeigt die begrenzte Aussagekraft der alten Einzeltests.

Ein vierter Referenzzeitpunkt r könnte formal einen Term C(t₀−r) mit Summe C auf der Dreierkette und Gegenreaktion −C bei r tragen. Damit wäre eine andere Klasse von Präparationen definiert. Weder der Wert von C noch eine dynamische Realisierung folgt daraus. Im unveränderten System tragen alle übrigen Ereignisse gemeinsam die Bilanz −S.

## 4. Innere Gleichungen bei 21 und 18

### 4.1 Warum der Zweig bei 21 wechselt

Setze ν = N−24, L = w_T(t_T−t₂₃) > 0, x = t₂₃−t₂₁, y = t₂₃−t₁₉ und z = t₂₁−t₁₉. Die betreffenden Koeffizienten (a,b′) = (c₁₉,ᵀ,c₂₁,ᵀ) sind (16,−9) in N25 und (−8,16) in N26. Aus den Zeitquadern folgen

    1 < x < 1,5       0 < y < 1,5       z > 0,2
    G₂₃ > 19          |G₂₁| < 0,067.

Für 23 und gegebenenfalls 24 ist die einzige ausgehende Kante diejenige nach T mit Koeffizient 1. Also ist w₂₃ = L/G₂₃ und in N26 auch w₂₄ = w₂₃. Aus J₂₁ = 0 folgt

    w₂₁ G₂₁ = (b′ + ν x/G₂₃)L + b′ x w_T.

Beide Terme haben das Vorzeichen von b′. Der Betrag der Klammer ist grösser als 8, also 8L+9w_T < 0,067w₂₁. Insbesondere ist G₂₁ negativ in N25 und positiv in N26. Als Funktion der Zielzeit hat F₂₁ den positiven quadratischen Koeffizienten 15617/256 und die Ableitung 2G₂₁. Damit ist die Wurzelwahl erzwungen. Dieser Schluss verwendet weder J₀ bis J₂ noch deren Summe.

### 4.2 Ein gemeinsamer ausgeschlossener Zeitabschnitt

Die strikte Vergangenheit von 21 ist in beiden Ordnungen {0,1,2,15,16,17,19,20,22}. Die Ordnungen stimmen auf allen Ereignissen 0 bis 23 überein. Insbesondere sind die Vorgänger und Koeffizienten bei 16, 19 und 21 gleich. Bei festem (Reihe,k,K,p) sind auf dieser Vergangenheit alle Zeiten bestimmt. Die Zeiten auf Z sind vorgegeben, F₁₆ und F₁₉ liefern je eine positive Wurzel.

Für jeden der 76 Werte von (Reihe,k) wird die vollständige Impulshülle |tᵢ−τᵢ| ≤ 5·10⁻⁷/2²¹ auf Z verwendet. Die erste Rechnung schliesst die Wurzeln nacheinander mit rationalen Intervallen und ganzzahlig eingeschlossenen Quadratwurzeln ein. Die kleinste abgerundete Differenz zwischen der unteren Grenze der späteren und der oberen Grenze der früheren Wurzel beträgt 0,000020390953722585. Die örtlichen Grenzen stehen in Ereignis21.csv. Die letzte Spalte wird vor der Rundung der beiden einzelnen Intervalle gebildet.

Eine zweite Rechnung verwendet ausschliesslich Vorzeichen. F₁₆ und F₁₉ sind konkav oder linear, bei null positiv und fallen in ihren Suchintervallen. Durch Intervallhalbierung mit äusseren Vorzeichen erhält man ihre Wurzelintervalle. Sei u der Scheitelpunkt von F₂₁ bei den Mittelpunkten der Vorgängerintervalle. Für jede der 76 Zeilen wird an beiden Stellen u ± 10⁻⁵ das Supremum von F₂₁ über dem ganzen Vorgängerquader nach oben abgeschätzt. Es ist strikt negativ. Wegen Konvexität ist das gesamte Zwischenintervall frei von Nullstellen. N25 muss links und N26 rechts davon liegen. Die beiden Impulsvektoren müssen für diese Schranke nicht übereinstimmen.

**Informationsgrenze.** Bei denselben Werten von Reihe, k, K und p stimmen Ordnung und Zeiten der strikten Vergangenheit von 21 überein. Die von diesen Daten bestimmte Funktion F₂₁ ist identisch. Eine deterministische Abbildung allein dieser Informationen muss denselben Wert liefern. Sobald beide Fortsetzungen realisiert sind, beträgt ihr absoluter Fehler in mindestens einem der beiden Fälle mehr als 10⁻⁵. Das folgt aus der Dreiecksungleichung. Abschnitt 5 belegt, dass dieser Vergleich tatsächlich vorkommt. Gewichte der Vergangenheit, Anfangsreaktionen, eine vorher bekannte Gesamtordnung oder weitere Zustandsvariablen können zusätzliche Information enthalten. Für solche erweiterten Eingaben gilt der Schluss nicht ohne Weiteres. Die Abhängigkeit eines stationären Randwertproblems von späteren Randdaten begründet für sich keine physikalische Signalübertragung in die Vergangenheit.

### 4.3 Warum bei 18 nur die frühere Wurzel bleibt

Der gemeinsame Anteil der ausgehenden Kanten von 14, 18 und 19 definiert eine affine Funktion des Arguments s

    H(s) = w₇(t₇−s) − 9w₈(t₈−s) + 16w₉(t₉−s) − 8w₁₀(t₁₀−s).

Bei 19 ist zusätzlich

    B₁₉ = z w₂₁ + (a−9ν y/G₂₃)L + a y w_T
         > 0,2 w₂₁ − 10 L − 12 w_T > 0,11 w₂₁.

Der letzte Schritt verwendet 10 L+12 w_T ≤ (4/3)(8 L+9 w_T) aus Abschnitt 4.1. Aus den Intervallen folgen G₁₄ < −10, G₁₉ < −0,99 und t₁₉ < t₁₈ < t₁₄. Also sind H(t₁₄) = w₁₄G₁₄ und H(t₁₉) = w₁₉G₁₉−B₁₉ negativ. Affinität liefert H(t₁₈) < 0. Wegen der Änderung von c₁₈,₇ um −ε gilt

    H(t₁₈) = w₁₈G₁₈ + εw₇(t₇−t₁₈).

Damit ist G₁₈ < 0. F₁₈ hat den positiven quadratischen Koeffizienten 2−2ε und Ableitung 2G₁₈. Nur die kleinere Wurzel ist möglich. Die obere Intervallgrenze von F₁₈(5,037) liegt in H unter −0,0189 und in G unter −0,00082. Also gilt t₁₈ < 5,037.

**Alternative Kontrolle.** Für die grössere Wurzel s gilt s > 5,30 wegen F₁₈(5,30) < 0. Setze u = (t₁₄−s)/(t₁₄−t₁₉). Die Zeiten liefern 2/5 < u < 4/5. Verwende die Multiplikatoren y₁₄ = 1−u, y₁₈ = −1, y₁₉ = u, y₂₃ = −1 und bei N26 zusätzlich y₂₁ = 3/5, y₂₄ = −1. Alle übrigen sind null. Auf 14,18,19 verschwinden sowohl die Summe als auch das erste Zeitmoment der Multiplikatoren. Folglich sind D₈, D₉, D₁₀ null und D₇ = ε(t₇−s) > 0. Es gilt D₁₈ = G₁₈ > 0. Alle übrigen benötigten D sind nichtnegativ, wie die Kontrolle der beiden Endwerte von u bei festen Zeiten und anschliessend der Zeitintervalle zeigt. Bei T ist auch die Steigung positiv. Damit wäre die gewichtete Summe strikt positiv, obwohl alle benutzten J verschwinden. Das ist ein zweiter Widerspruch für die spätere Wurzel.

### 4.4 Grösse der Impulsdifferenz

Verwende die Kantenidentität aus Abschnitt 3.2 mit neuen Multiplikatoren. Es sind nur y₁₅ = −43/200, y₁₆ = −1, y₁₇ = 1, y₂₁ = −1/10 in N25 bzw. +1/10 in N26 und yⱼ = −1/2 für 23 ≤ j < T ungleich null. Damit entfällt S auf der linken Seite. Setze bei 7,8,9,10,T jeweils den unteren Zeitwert 6 ein und prüfe die Steigungen. Sie sind sämtlich nichtnegativ. Die unteren Grenzen der Koeffizienten ausser 7 und 16 sind ebenfalls nichtnegativ. Für beide Wurzeln von 18 zusammen liefern die vier Zeitquader

    D₇° > −8,845       D₁₆ > −1,216        D₁₈ > 3,034.

Mit w₇ < 0,004, w₁₆ < 1 und |Σ yᵢpᵢ| ≤ 1,215·10⁻⁷ folgt

    3,034 w₁₈ < 1,216 + 8,845·0,004 + 1,215·10⁻⁷
    w₁₈ < 0,413.

Schreibe g = Σⱼ c₂₀,ⱼ wⱼ. Es gilt |g| ≤ 67. Die ausgehenden Kopplungen bei 20 und 17 unterscheiden sich einzig durch ε bei 18. Da t₂₀−t₁₇ = (p₂₀−p₁₇)/K, ergibt die Differenz J₂₀−J₁₇

    (1+g/K)d = w₁₈(t₁₈−t₁₇),     d = (p₂₀−p₁₇)/ε.

Die rechte Seite ist strikt positiv. Aus t₁₇ > 4,846 und Abschnitt 4.3 folgt d < 0,413·(5,037−4,846)/(1−67/2²¹) < 0,08. Somit gilt 0 < p₂₀−p₁₇ < 8·10⁻¹³. Die Grenze ist notwendig, ihre Schärfe ist unbekannt.

Die beiden früheren Vorgaben p = (0,−εd/2,+εd/2,0) mit d = 1/8 oder b/8 verletzen diese Bedingung. Die 76 Wertepaare, drei Exponenten m = 21,32,40 für K = 2ᵐ, zwei Impulswahlen und zwei Ordnungen ergeben 912 Kombinationen. Ohne jede Einschränkung an J₀,J₁,J₂ existiert für keine dieser Kombinationen eine Lösung unter den übrigen Voraussetzungen. Die in Schritt 4 für diese speziellen Fälle abgeleiteten notwendigen Reaktionsgrenzen sind damit Bedingungen für eine leere Lösungsmenge. Sie sind keine gemessenen oder realisierten Reaktionen.

## 5. Positive Kontrolle mit vollständigen Gleichungen

Für beide Ordnungen wählen wir H, k = 32, W = 2048, K = 2²¹ und p = (0,−10⁻¹⁴,+10⁻¹⁴,0). Damit ist d = 1/500. Die folgenden Reaktionen sind exakte Dezimalzahlen. Die Zeiten in der letzten Spalte sind gerundet.

| N | J₀ | J₁ | J₂ | S | t₂₁ ungefähr |
|---|---:|---:|---:|---:|---:|
| 25 | −0,15303505 | 3,40154929 | 0,44458061 | 3,69309485 | 5,227124249 |
| 26 | −0,15129794 | 3,39691264 | 0,46230185 | 3,70791655 | 5,227252315 |

Der kleinere Impuls und die drei Reaktionen je Ordnung wurden explorativ gewählt. Bei zunächst angesetzten Zeiten wurden die linear auftretenden Gewichte und Produkte aus Ausgangsgewichten und Zeiten auf Zulässigkeit untersucht. Danach wurden die Steller einbezogen, die drei Anfangsreaktionen je Ordnung abgelesen, auf acht Stellen gerundet und das volle Gleichungssystem bei festgehaltenen Reaktionen neu gelöst. Weder die Wahl von d noch die Reaktionen sind eine Vorhersage aus dem Anfang. Der Nachweis verwendet nur die angegebenen Eingaben und rationalen Mittelpunkte. Die Suchheuristik ist keine Voraussetzung seiner Gültigkeit.

### 5.1 Fixpunktbeweis

Eliminiere die festen Zeiten und Gewichte sowie die vier über p bestimmten Zeiten. Bezeichne mit R den Vektor aller verbleibenden F-Gleichungen und aller J-Gleichungen ausser 8,9,10,T, jeweils nach Abzug der Sollwerte. Die unbekannten Variablen sind sämtliche freien Zeiten und Gewichte einschliesslich der vier Ausgangszeiten. Das quadratische System ist in N25 von Dimension 33 und in N26 von Dimension 35. Beide Male werden J₁₇ und J₂₀ getrennt geprüft.

Für den in Zeugen.json angegebenen Mittelpunkt c und Radius r = 10⁻²⁸ in der Maximumsnorm sei B eine rationale Näherung zur Inversen von M = R′(c). Eine Dezimalrechnung liefert nur den Vorschlag B. Alle Schranken werden anschliessend mit exakten Brüchen berechnet. Für Zeile l sei Hₗ eine obere Schranke für die Summe aller Absolutbeträge ihrer Hesse-Matrix. Pro quadratischer Zeitdifferenz reicht 8|cᵢⱼ| und pro Flussterm 4|cᵢⱼ|. Die linearen Stellergleichungen liefern keinen Zusatz. Dann gelten im gesamten Würfel

    e = ‖B R(c)‖∞
    q = ‖I−BM‖∞ + r · maxᵢ Σₗ |Bᵢₗ| Hₗ
    ‖I−B R′(x)‖∞ ≤ q.

| N | Obere Grenze e | Obere Grenze q | Kleinster Zeitabstand auf E | Abstand der positiven Gewichte zu 0 und 1 |
|---|---:|---:|---:|---:|
| 25 | 10⁻⁷¹ | 0,00000542 | > 0,09 | > 9·10⁻⁸ |
| 26 | 10⁻⁷¹ | 0,00000629 | > 0,09 | > 9·10⁻⁸ |

Wegen e+qr < r ist x ↦ x−B R(x) eine kontrahierende Selbstabbildung des abgeschlossenen Würfels. Aus ‖I−BM‖∞ < 1 folgt die Regularität von BM und damit von B. Der eindeutige Fixpunkt im Würfel ist eine Nullstelle des ursprünglichen Systems. Die Nebenbedingungen gelten im gesamten Würfel. Die Jacobi-Matrix wird zusätzlich durch exakte zentrale Differenzen einer zweiten Auswertung aus Kanten geprüft. Bei Polynomen vom Grad höchstens zwei gibt es dabei keinen Differenzenfehler.

In beiden Lösungen liegen t₁₈ zwischen 5,02042329 und 5,02042330 sowie w₁₈ zwischen 0,01375295 und 0,01375296. Der Unterschied bei 21 beträgt in diesem Paar mehr als 0,000127. Da die sieben Eingaben aus den drei Reaktionen und vier Impulsen wegen der Reaktionen verschieden sind, ist dies kein Nachweis zweier Lösungen bei identischen sieben Eingaben. Die lokale Eindeutigkeit gibt keine globale Eindeutigkeit oder dynamische Stabilität.

### 5.2 Einordnung der historischen Zentren

An den 3’210 gerundeten historischen Zentren wird J₁₅ neu aus den Kanten berechnet. Das Minimum von |J₁₅| liegt über 0,00198. Da w₁₅ = 0 und 15 keine direkte Kante mit von null verschiedenem Koeffizienten zum Endpunkt T hat, hängt diese Rechnung nicht von einer Rekonstruktion von t_T ab. Jeder dieser gespeicherten Punkte liegt bereits bei 15 ausserhalb der hier benutzten Impulsgrenze 10⁻⁷. Diese Diagnose überträgt sich ohne weiteren Beweis weder auf ganze Referenzfamilien noch auf andere Impulsbereiche.

## 6. Forschungsentscheidung und Grenzen

Die Rangordnung erlaubt, die beiden Abstände zu unterscheiden. Die geschlossene Dreierpräparation ist wegen der Summenbilanz ausgeschlossen. Unabhängig davon muss die bisherige Impulswahl aufgegeben werden, wenn das Modell unverändert bleibt. Die positive Kontrolle belegt, dass beide Ordnungen bei kleineren Impulsen mathematisch konsistent sein können. Ob ein vom späteren Ausbau unabhängiges Gesetz alle nötigen Eingaben erzeugt, bleibt offen.

**Nächste prüfbare Frage.** Für feste gemeinsame Präparationsdaten ist zu klären, ob sich die zulässigen Mengen der drei Anfangsreaktionen von N25 und N26 überschneiden. Die beiden gefundenen Punkte entscheiden das nicht. Ein positiver Nachweis müsste dasselbe Tripel für beide vollständigen Lösungen zertifizieren. Ein negativer Nachweis benötigt eine trennende Ungleichung über dem gesamten festgelegten Bereich. Getrennt zu prüfen wäre dann, ob lokal verfügbare Gewichte im gemeinsamen Vergangenheitsbereich die Wahl bei 21 schon kodieren. Ein erst aus der fertigen Lösung ausgelesener Wert wäre keine autonome Präparation. P3 bleibt auf HOLD.

Die Gegenrechnungen sind interne Prüfungen mit gemeinsamem Modellmaterial. Es gibt keine externe Replikation, keine verblindete Präregistrierung und keinen Nachweis eines physikalischen Effekts. Die Rang- und Intervallbegriffe orientieren sich am Kontext der kausalen Mengen. Zur fachlichen Einordnung dienen [Surya, The causal set approach to quantum gravity](https://arxiv.org/abs/1903.11544) und [Benincasa und Dowker, The Scalar Curvature of a Causal Set](https://arxiv.org/abs/1001.2725). Die sechs Änderungen, die stationären Randbedingungen und alle konkreten Schranken hier gehören zum X6-Modell. Keine der externen Arbeiten wird als Beleg für diese Resultate verwendet.
