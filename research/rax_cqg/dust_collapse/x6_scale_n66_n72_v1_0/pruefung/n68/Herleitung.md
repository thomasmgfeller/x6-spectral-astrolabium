# N68 · Welche Last trägt eine Gabel?

Eine dauerhafte Trennung kann die gesamte Reaktionssumme über die Einzelgrenze heben. Eine frühe Wiedervereinigung scheitert dagegen bereits an lokalen Gleichungen des Fünferstarts. Die Präparationen unterscheiden sich.

## Gleiche Bilanz für jede neue Spalte

Es gelten H = 19/3528 und C(0…3) = (1,−9,16,−8), sonst null, wie in N61–N64. Das Argument von C zählt die strikt zwischen zwei vergleichbaren Orten liegenden Ereignisse. In Einheiten a schreiben wir t = u/a, z = Ha² und R = p/a. Ein neuer Ort x mit cᵢ = C(Anzahl Zwischenorte) zu jedem Vorgänger liefert

    D = Σ cᵢ(x−tᵢ)²,      w = (531+zD)/4096,
    ΔRᵢ = cᵢw(x−tᵢ),     R_neu = −Σ ΔRᵢ,
    Σ ΔRᵢ + R_neu = 0,    Σ tᵢ ΔRᵢ + x R_neu = −wD.

Am festen linken Rand darf w wie bei N61 vorgegeben werden. Die Änderung betrifft auch alle noch gekoppelten linken Orte. Die obere Bilanz gibt für beliebige Anbauten jede Reaktion einzeln an. Der Test rekonstruiert die Intervalle aus Elternlisten und prüft Summe und Moment bei jeder Einfügung.

## Satz für k getrennt weiterlaufende Ketten

Nach einer endlichen Übergangszone sollen k reine, unendliche Ketten ohne weitere Querverbindungen verbleiben. Alle zurückgelassenen inneren Orte müssen frei sein, also Reaktion null tragen. Feste linke Zeiten bleiben erlaubt. Jede Kette habe nach oben beschränkte positive Lücken und gültige Gewichte. Die Summe P der rechten Reaktionen in Skalenzeit ist dann höchstens k Pmax. Denn nach Auslaufen der gemeinsamen Vorgänger hat jede Kette ihre eigene erhaltene Summe Pⱼ. N66 gibt Pⱼ ≤ Pmax. Die Spaltenbilanz gibt Σ Pⱼ = P = −Σ p_links. Es ist unerheblich, in welcher Reihenfolge die k offenen Ränder weiterwachsen. Unendlich viele Teilungen, bleibende Querverbindungen oder ein fortlaufender Austausch mit einem äusseren Reservoir sind durch diesen Satz nicht abgedeckt.

Die Grenze ist scharf. Fixiere vier gemeinsame Uhrzeiten 0,1,2,3 mit Gewichten 1/8. Jeder Arm beginnt bei 4 direkt über 3 und wird mit Schritt eins nur über sich selbst fortgesetzt. Wähle z = 531/57. In jedem neuen Intervall liegen die relevanten Vorgänger auf derselben Linie. Damit gelten D = −19 und W = (531−19z)/4096. Jeder neue Ort trägt bei Geburt R = W. Seine nächsten vier Nachfolger tragen nacheinander W, −18W, 48W und −32W zu seiner Reaktion bei. Der vierte schliesst sie mit null ab. Folglich liegen nach mindestens vier Orten pro Arm die letzten vier Reaktionen dort bei W(32,−16,2,1). Der Arm trägt 19aW = Pmax. Die festen linken Randreaktionen ergeben sich aus den Beiträgen der vier Eingangsorte und k identischen Abgängen. Die zusätzliche Last gegenüber nur einem Arm wird also vollständig vom linken Rand getragen. Die Geometrie wird von Anfang an vorgegeben.

## Beispiel mit einer freien gemeinsamen Uhr

Jetzt setze die vier festen Zeiten auf −5/4,0,1,2, ihre Gewichte auf 1/8. Die Uhr bei 3 wird im Inneren bilanziert. Zwei getrennte Arme folgen ab 4 wie oben. Wähle z = 1062/137. Bei 3 ist D = 109−8(17/4)² = −71/2. Ihre Geburtsreaktion beträgt

    3(531−71z/2)/4096 = 2W,    W = (531−19z)/4096 = 52569/561152.

Jeder Arm liefert an 3 genau W(1−18+48−32) = −W. Die gemeinsame Uhr ist nach den beiden vierten Nachfolgern endgültig frei. Die linken Endreaktionen in Einheiten a lauten

    (280797/140288, −92573/17536, 617949/140288, −1315135/280576).

Ihre Summe beträgt −38W. Rechts gilt P = 38aW ≈ 135,058605, also Pmax < P < 2 Pmax. Der Einzelgrenzwert wird für keinen Arm überschritten. Takt, Verzweigung, Präparation und vier offene Plätze je Arm sind zusätzliche Eingaben. Die Existenz folgt induktiv. Weder ein dynamisch gewählter Übergang aus N62 noch Stabilität oder räumliche Entfernung folgen daraus.

## Ausschluss am synchronen Fünferstart

Betrachte den einzelnen Anbau von N62 mit Profil 112222. Wie dort müssen die Reaktionsänderungen der fünf Kinder am Ende einzeln null sein. Die Armreaktionen bleiben offen. Hier verwenden wir a = 144/35, t = (u−64)/a, q = 8/a und z = Ha². Der erste Ort liegt bei 1 und wird mit Reaktion null geboren. Vor einer Gabel an Schicht vier liegen die nächsten Orte bei x = 1+r und y = 1+r+s mit r,s > 0. Aus der Intervallzählung in N62 folgen für Uᵢ = 4096wᵢ

    U₂ = U₂(0) + z[(−122−64q)r − 60r²],
    U₃ = U₃(0,0) + z[(128−32q)(r+s) + 55(r+s)² + s²].

Die Konstanten sind 265809907/540225 und 283967827/540225. Folglich gilt für zulässige Anläufe 0 < U₂ < 493 < 525 < U₃. Dies gilt auch für jede dritte Uhr einzeln, wenn schon die dritte Schicht verzweigt.

**Gabel an Schicht drei.** Jeder Ast beginnt direkt über x. Alle späteren Orte seien über mindestens zwei der unvergleichbaren Gabelspitzen. Die Reaktionsänderung je Kind beträgt nach der Gabel w₁ − 9xw₂ + 16 Σ yⱼw₃ⱼ > 0. Schon ein einziger positiver Summand mit yⱼ > x gibt zusammen mit dem negativen Term mehr als (16·525−9·493)x/4096 = 3963x/4096. Später liegen mindestens vier Zwischenorte nach jedem Kind. Die Änderung bleibt bestehen.

**Gabel an Schicht vier.** Jetzt beginnen die Äste direkt über y. Bei beliebigen Zeiten bⱼ > y und beliebigen positiven Gewichten vⱼ muss zur Freigabe der Kinder

    8 Σ bⱼvⱼ = A = w₁−9xw₂+16yw₃

gelten. Wegen bⱼ−1 > bⱼ(y−1)/y ist die Reaktion der ersten Uhr nach der Gabel

    R₁ = r w₂ − 9(y−1)w₃ + 16 Σ (bⱼ−1)vⱼ
       > r w₂ + (y−1)/y [2w₁ − 18xw₂ + 23yw₃] > 0.

Selbst ohne exakte Freigabe lässt sich der Rest begrenzen. Setze R_K = A − 8 Σ bⱼvⱼ. Die gleiche Rechnung ergibt

    R₁ + 2(y−1)R_K/y > (23·525−18·493)(y−1)/4096 = 3201(r+s)/4096.

Also gilt max(|R₁|,|R_K|) > 1067(r+s)/4096. Dies ist eine Schranke in normierten Einheiten. Sie ist unabhängig von der Zahl der Spitzen und wird bei verschwindenden Anfangslücken schwach.

Auch hier liegen bei jeder Fortsetzung über wenigstens zwei Spitzen mindestens vier Zwischenorte nach Uhr 1. Keine solche Fortsetzung kann sie freigeben. Unverzweigte Nebenwege unmittelbar nach der Gabel sind eine andere Klasse. Das Argument verlangt unveränderte alte Felder und schliesst einen nachträglichen Ausgleich durch andere Stränge aus. Es trifft keine Aussage über eine Gabel erst ab Schicht fünf.

## Nachrechnung

Mit Python 3 und der Standardbibliothek im Ordner n68 ausführen.

    python -IBS test.py

Lauf.txt zeigt zuerst zwei absichtlich nicht freigegebene Gabeln mit r = s = 1. Die fünf Kinder verbinden auf sechs Armen jeweils benachbarte Armpaare des Pfades 1 bis 6. Die Zeiten der Spitzen sind j und j + 1/2, der gemeinsame Nachfolger liegt bei j + 1 für j = 3,4. Die Reaktionsänderungen stehen in der Reihenfolge Wurzel, sechs Arme zu je vier Orten (17,32,48,56), fünf Kinder, einzelne Folgeorte, beide Spitzen, gemeinsamer Nachfolger. Alle nicht ausgewählten Kinder einer grösseren Präparation bleiben unberührt. Diese beiden Kontrollen prüfen die vollständige Spaltenrechnung an Beispielen, während die Ungleichungen für alle angegebenen Eingaben gelten.

Bei den Dauerästen folgen die Reaktionen in der Reihenfolge fester Rand, gegebenenfalls gemeinsame innere Uhr und dann pro Zeitschritt alle Arme. Die Stützstellenprüfung identifiziert die beiden Polynome vom Grad höchstens zwei in jeder Variablen. Die fünf endlichen Gabelkontrollen bis Zeit 17 ergänzen die Induktion. Der Einarmfall dient als Referenz.
