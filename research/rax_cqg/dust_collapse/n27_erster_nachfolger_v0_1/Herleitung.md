# Dichte des ersten Nachfolgers und Uhrbilanzen am Schnitt

## Modell und Schnitt

Der N25-Ausgang besteht aus 23 alten Orten und den Orten a=23 und b=24. Getestet werden die vier schweren Ausgangsanbindungen aus PR #438 bei zusätzlichem innerem Uhrspielraum ±1/1024. Die acht alten Randuhren und Randgewichte bleiben innerhalb der archivierten Intervalle. Die elf positiven und vier leeren alten inneren Orte behalten ihren Sektor, die positiven Gewichte dürfen frei variieren. Die Gerätezusätze und die beiden gekoppelten Linkintervalle bleiben wie im Ausgangsarchiv. Alle hinzugefügten Orte haben eine frei variierte Uhr Y und liegen strikt nach b. Die N25-Ordnung bleibt als induzierte Ordnung erhalten. Es gibt keine neue Randquelle. Die N25-Vergangenheiten und damit alle eingehenden Koeffizienten an alten Orten bleiben erhalten.

Schreibe Jᵢⱼ=kᵢⱼ wⱼ(Yⱼ−Yᵢ) für einen Term des gerichteten Stroms. Die Uhrbilanz Gᵢ ist die Summe der ausgehenden abzüglich der eingehenden Terme. Nach Summation der freien Gᵢ über alle neuen Orte F heben sich interne Terme paarweise auf. Da alle neuen Orte nach b liegen und b in der Ausgangsordnung terminal ist, führt kein Term zurück zu N25. Daher gilt für jede endliche stationäre Fortsetzung

```
J_aus(b) = − Σ_{i∈N25 ohne b, j∈F} Jᵢⱼ .
```

Die Schichtkoeffizienten für 0, 1, 2, 3 und mehr als 3 Zwischenorte sind 1, −9, 16, −8 und 0. Die Schnittidentität allein lässt deshalb beide Vorzeichen zu. Aus der positiven Dichtezeile am Empfänger folgen im schweren Sektor K_b=6, s=Y_b=s₀±√(−D_b*/6) und aus G_b der notwendige Betrag 0,43981 ≤ |J_aus(b)|/w_b ≤ 1,87626 (nach aussen gerundet). Die Uhr von b wird beim Dichtetest für beide Wurzeln zugelassen. G_b wird dort nicht als terminale Uhrgleichung benutzt.

## Warum ein einziger minimaler Ort genügt

Jede nichtleere endliche neue Zukunft besitzt mindestens einen minimalen Ort c. Vor c liegen aus der neuen Zukunft keine weiteren Orte. Seine alte Vergangenheit besteht aus a, b und einem Ideal R der 23 alten Orte mit Q⊆R. Q ist die alte Vergangenheit von b. Für jeden der vier Ursprünge ergeben sowohl die vollständige Teilmengenprüfung oberhalb von Q als auch die rekursive Idealerzeugung genau zwölf R. In jeder späteren Erweiterung derselben induzierten Ordnung sind die offenen Intervalle bis c dieselben. Der Beweis gilt für einen positiven minimalen Ort auch dann, wenn spätere Gewichte null sind.

Für positives w_c muss D_c=19+Σ kᵢc(Y_c−Yᵢ)² verschwinden. Sei o die grösste untere Uhrgrenze seiner Vorgänger. Für kausale Uhren ist u=Y_c−o>0. Mit C=D_c(o), H=Σ kᵢc(o−Yᵢ) und K=Σ kᵢc folgt D_c(o+u)=C+2Hu+Ku². Auf jeder der beiden b-Wurzeln und bei allen vier Ursprüngen scheitern fünf Ideale an fehlenden reellen Wurzeln und sechs an der Uhrordnung. Es bleiben acht Prüfungen desselben kritischen Ideals, jeweils eine je Ursprung und b-Wurzel.

Für dieses Ideal sind die alten Vorgänger 0, 1, 2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 19, 20, 21, 22. Die untere Uhrgrenze liefert Ort 14. Vier Durchgänge mit den bereits erforderlichen Dichtegleichungen grenzen die alten Uhren und a,b ein. D₁₈ wird für diesen Beweisschritt ausgespart. Für eine Mittelpunktentwicklung f(m)+Σ ∂ᵢf(Box)(Yᵢ−mᵢ) werden die Steigungen über der ganzen Box eingeschlossen. Bei ∂ᵢf ungleich null auf der Box wird nach Yᵢ aufgelöst und mit dem alten Intervall geschnitten. Der Code rundet die neuen Grenzen nach aussen auf 10⁻¹⁴. Anschliessend wird C an der festen unteren Uhrgrenze summandenweise mit rationalen Quadratintervallen berechnet.

| Wurzel der Uhr b | Untere Schranke C | Untere Schranke H | K |
|---|---:|---:|---:|
| Negativ relativ zu s₀ | > 0,30983 | > 7,87249 | 15 |
| Positiv relativ zu s₀ | > 0,01514 | > 7,48647 | 15 |

Da alle drei Koeffizienten positiv sind, kann D_c für u≥0 nicht null sein. Die 96 Prüfungen sind damit vollständig. Für den vierten Ursprung liegt ausserdem die eigenständige alte Dichtezeile D₁₈ zwischen 8,5909 und 8,7311. Sie müsste wegen w₁₈>0 verschwinden und hängt von keiner rein zukünftigen Ergänzung ab.

## Leere Orte und N27

Ein leerer frei variierter Ort e mit w_e=0 hat weiterhin eine Uhrbilanz. Sein eingehender Term ist null. Ein strikt positiver ausgehender Deckungsterm kann nur durch einen negativen ausgehenden Term aufgehoben werden. Für N27 sind alle Vergangenheiten der beiden neuen Orte c,d aufgezählt. Sind sie unvergleichbar, gibt es je Ursprung 78 ungeordnete Paare alter Ideale mit Wiederholung. In einer Kette müssen die alten Ideale geschachtelt sein. Das ergibt 72 geordnete Paare. Unterscheidet man beide neuen Namen, sind es je Ursprung 144 unvergleichbare und 144 vergleichbare Anbindungen. Mit vier Positiv-/Nullbelegungen ergeben sich über die vier Ursprünge 4 608 bezeichnete Prüfungen. Die alten Namen bleiben fest.

In einer nichtleeren Besetzung mit positivem minimalem Ort gilt der Dichteausschluss. Bei zwei leeren Orten verschwindet J_aus(b). In der Kette mit leerem ersten und positivem zweiten Ort hat G_e genau einen positiven Beitrag. Damit sind auch die gemischten N27-Fälle vollständig ausgeschlossen.

## Welche gemischte Form bei N28 übrig bleibt

Ein positives minimales Ereignis ist ausgeschlossen. Liegen alle Gewichte bei null, verschwindet der benötigte b-Strom. Hat ein leerer Ort einen positiven Deckungsnachfolger, muss ein weiterer positiver Ort einen negativen Schichtterm liefern. Bei genau drei neuen Orten kann nur die Kette b≺e≺c≺d mit w_e=0 und w_c,w_d>0 beides leisten. Der Code kontrolliert alle sieben transitiven Ordnungen bei festem natürlichem Etikettierungsablauf und alle acht Belegungen. Jede endliche Dreierordnung besitzt eine solche Beschriftung.

Setze a₀=Y_e−s>0, x=Y_c−Y_e>0 und v=Y_d−Y_c>0. Die leere Uhr liefert w_c x=9w_d(x+v). Die Gewichte bei c und d tragen durch die Schichten −9 und 16 zum Strom an b bei. Daher gilt exakt

```
J_aus(b)/w_d = a₀[16−81(x+v)/x] −65(x+v) < 0.
```

Somit bleibt nur die negative b-Wurzel. Die Uhr an c verlangt für das volle erste Moment M_c=Σ kᵢc(Y_c−Yᵢ) die Gleichung 9(x+v)M_c=xv und damit 0<M_c<x/9. Der terminale positive Ort d verlangt M_d=0.

## Prüfung der 1 200 geschachtelten alten Vergangenheiten

Für jeden schweren Ursprung gibt es 300 dreifach geschachtelte Ideale R_e⊆R_c⊆R_d. Ihr vollständiges Register steht in Ergebnisse.json. Je Ort j=c,d fasst Hⱼ=Σ_{i∈N25} kᵢⱼ(s−Yᵢ) die alten Zeitdifferenzen zusammen, Kⱼ=Σ_{i∈N25} kᵢⱼ die alten Koeffizienten. Damit gelten

```
M_c = H_c + K_c(a₀+x) + x,
M_d = H_d + K_d a₀ + (K_d−9)x + (K_d−8)v.
```

Die erste äussere Prüfung benutzt die notwendigen schwachen Ungleichungen für 0≤M_c≤x/9, M_d=0 und die alte Uhrordnung. Je Ausschluss erzeugt die rationale Fourier-Motzkin-Elimination nichtnegative Multiplikatoren, deren Kombination 0≥r mit r>0 ergibt. Die Multiplikatoren werden gegen die ursprünglichen Ungleichungen nachgerechnet. Beim vierten Ursprung hat der frühere D₁₈-Ausschluss Vorrang. Bei den drei anderen stammen so 832 der Ausschlüsse aus der linearen Prüfung.

Bei den verbleibenden 68 Anbindungen der ersten drei Ursprünge berechnet der Prüfer die exakten Projektionen des linearen Bereichs auf jede der drei Zeitdifferenzen. Er schliesst D_c, D_d und die ungekürzte Uhrgleichung 9(x+v)M_c−xv sowie die linearen Ungleichungen über der gesamten Projektionsbox ein. Jede unbeschränkte Achse [l,∞) wird mit z=l+t/(1−t) auf 0≤t<1 abgebildet. Multiplikation mit der passenden nichtnegativen Nennerpotenz bewahrt das Vorzeichen für t<1. Bernstein-Koeffizienten mit nach aussen gerundeten Grenzen (10⁻¹⁰) schliessen die Polynomwerte ein. Bei Bedarf halbiert de Casteljau zyklisch die drei Achsen mit höchstens zwölf Halbierungen pro Pfad. Ein Ausschluss erfordert eine Vorzeichenverletzung über der gesamten Box oder passende Nachweise für beide Kinder. Für eine offene Unendlichkeitsfläche darf die positive Koeffizientenschicht bei Index null das strikte Vorzeichen im endlichen Bereich sichern, wenn alle übrigen Koeffizienten dasselbe schwache Vorzeichen haben. Zwei rationale Punkte je Fall vergleichen die Darstellung mit den direkt aus der Relation ausgerechneten Feldzeilen. Die zehn zusätzlichen Ausschlüsse beruhen auf den Boxnachweisen.

Die verbleibenden 58 Fälle bezeichnen das Ergebnis dieser notwendigen Tests. Beschränkte Suchtiefe, weiter eingeschlossene Uhren und noch nicht gemeinsam gelöste Feldzeilen lassen weitere Ausschlüsse zu. Die Testfolge ist explorativ, die fertigen Ungleichungen und Prüfbäume sind deterministisch reproduzierbar. Es gibt keine Messung einer physischen Schale.
