# Geltungsbereich und exakte Zertifikate

## Randbedingungen und Ordnung

Der Eingang sind die N23-Präparationen heavy und light, die im Paket hinterlegten Kragenintervalle von N22 sowie das gemeinsame Rechteck |λ−100|≤10⁻⁷, |η+89/8|≤10⁻⁷. Die Orte 0,1,2,3,7,8,9,10 tragen die archivierten Randuhren und Randgewichte. Alle übrigen alten Uhren reichen über ihr N23-Archivintervall hinaus um den angegebenen zusätzlichen Betrag in jede Richtung. Die elf alten positiven inneren Gewichte bleiben positiv, die Gewichte 15,17,20,22 bleiben null. Die beiden neuen Gewichte sind positiv. Kein Prüfer setzt die elf freien alten Gewichte auf die Werte des ursprünglichen Sattels.

P,Q sind die alten Vergangenheiten der neuen Orte a=23 und b=24, U ist die alte Zukunft von a. Für alle Kandidaten ist 21 mit a unvergleichbar und 21≺b, a≺b. Die durch a geänderten alten Intervalle sind genau die alten Paare P × U. Für sie wächst der Zwischenortzähler um eins, auch wenn sich sein Schichtkoeffizient dadurch nicht ändert. Die Schichtwerte für 0,1,2,3 und mehr als 3 Zwischenorte sind 1, −9, 16, −8 und 0. Alte Zusatzterme bleiben auf ihren ursprünglichen Relationen. Für jeden Koeffizienten der neuen Ordnung wird die direkte Zählung offener Intervalle mit einer Aktualisierung des archivierten Kerns verglichen. Durch den zweiten Weg werden auch ursprünglich verschwindende Koeffizienten berücksichtigt. An den unveränderten N23-Eingängen enthalten alle 15 freien Uhrzeilen und 11 positiven Dichtezeilen auf beiden Zweigen null.

## Von der Dichte zur Uhrschranke

Für einen positiv besetzten freien Ort j muss Dⱼ=19+Σᵢ kᵢⱼ(Yⱼ−Yᵢ)²=0 gelten. Für jede freie Uhr ist Gᵢ=Σⱼ kᵢⱼ wⱼ(Yⱼ−Yᵢ)−wᵢΣₕ kₕᵢ(Yᵢ−Yₕ)=0. Am terminalen b folgt aus positivem w_b die Uhr s₀=Σᵢ kᵢᵦYᵢ/K, sofern K=Σᵢ kᵢᵦ≠0. Die Gleichung D_a ist quadratisch oder linear in der neuen Uhr t. Die Rechnung schliesst alle kausal möglichen Wurzeln mit rationalen Intervallen ein. Für die sieben ursprünglichen Fälle verbleibt schon aus D_a und der notwendigen Ordnung jeweils eine Wurzelbox. Bei Gradverlust in der grossen Prüfung wird nötigenfalls auch die aus D_b und G_b folgende zweite Gleichung für t benutzt. Diese Elimination ist im früheren Paket hergeleitet. Wenn beide Gleichungen keine endliche Schranke liefern, ist eine alte Zukunft von a gegebenenfalls eine weitere obere Uhrgrenze. Leere Wurzelboxen begründen einen Ausschluss.

Setze D_b*=D_b(s₀). Um Intervallüberschätzung bei korrelierten Differenzen zu begrenzen, wird eine Linearkombination der Dichtezeilen am Mittelpunkt ausgewertet und mit dem Mittelwertsatz auf die ganze Uhrbox erweitert. Für stationäres s₀ ist ∂D_b*/∂Yᵢ=2 kᵢᵦ(Yᵢ−s₀). Der Kettenregelterm mit ∂s₀ fällt weg. Bei den gewöhnlichen Zeilen werden auch die Ableitungen nach der Empfängeruhr berücksichtigt. Jede Kopplung wird beim Mittelwertsatz festgehalten. Die Intervallschranken umfassen alle erlaubten Kopplungen.

Bei den vier schweren Fällen liefert dies
```
−0,58673 ≤ D_b* ≤ −0,03224.
```
Für die drei leichten Fälle gilt
```
0,03793 < D_b* − 4 D₁₉ − (9/5) D₂₁ < 0,17440.
```
Diese dezimalen Grenzen sind nach aussen gerundet. Im Archivsektor gelten D₁₉=D₂₁=0, weil beide alten inneren Gewichte positiv sind. Alle rationalen Endpunkte sind in Ergebnisse.json enthalten.

## Eine separate Uhrbilanz für jeden der sieben Fälle

Wähle Zahlen φᵢ auf den freien Uhren. Auf dem Kragen ist φ=0. Dann gilt die exakte Identität
```
Σᵢ φᵢ Gᵢ = Σ_{i≺j} (φᵢ−φⱼ) kᵢⱼ (Yⱼ−Yᵢ) wⱼ.
```
Die rechte Seite wird nach den Empfängergewichten gruppiert. Das Programm berechnet die Koeffizienten direkt über die Links bzw. Schichten der Transitivrelation und zusätzlich durch Summieren der expliziten Uhrzeilen. Die Schnittmenge der beiden Intervalle enthält den wahren Wert. In allen sieben Fällen haben die Koeffizienten der positiven freien Gewichte eine nichtnegative Untergrenze, und die Kragenbeiträge haben eine strikt positive Untergrenze. Damit kann die linke Seite im stationären System nicht null sein. Diese Gegenrechnung teilt die Eingaben und die notwendigen frühen Uhrboxen mit dem Dichtetest. Es handelt sich um eine andere Widerspruchsgleichung innerhalb derselben internen Prüfung.

## Belastungstest 1/128

Die ersten Ausschlüsse aller nicht mehr im Restregister auftauchenden Anbindungen kommen aus dem im Paket bytegleich enthaltenen PR #437. Dessen Test erlaubte sogar die zusätzliche Uhrenverschiebung am Kragen. Festhalten des ursprünglichen Randintervalls macht diesen früheren Ausschluss weiterhin gültig. Die verbleibenden (P,Q,k_ab)-Klassen werden über sämtliche verträglichen Filter U wieder zu einzelnen Anbindungen aufgelöst. Ihre Vielfachheiten stimmen mit dem Archiv überein.

| Erster im neuen Register belegter Ausschluss | Schwer | Leicht |
|---|---:|---:|
| Keine zulässige gemeinsame Uhrbox aus den ersten Bedingungen | 79 | 31 |
| Dichtekombination | 25 | 33 |
| Gewichtete Uhrbilanz | 21 | 19 |
| Gemeinsam eingegrenzte Kragenbilanz | 1 | 0 |
| Einengung der Gleichungen oder Uhrordnung | 1 | 1 |
| Vorzeichen der Uhrbilanz am Seitenort mit streng späterem Empfänger | 1 | 0 |
| Vollständige Zweiteilungen mit zertifizierten Teilboxen | 0 | 2 |
| **Gesamt** | **128** | **86** |

Die optionale Einengung schliesst jede alte und neue Dichtezeile sowie die terminale Uhrbilanz von b mit dem Mittelwertsatz ein. Für eine Zeile f und einen Mittelpunkt m gilt bei einer Nullstelle 0∈f(m)+Σ ∂ᵢf(Box)·(Yᵢ−mᵢ). Schliesst ein Ableitungsintervall null aus, kann nach Yᵢ aufgelöst und die zulässige Box verkleinert werden. Alle neu gerundeten Uhrgrenzen werden nach aussen auf 10⁻¹⁴ gerundet. Strikte Ordnung darf für eine Einengung zunächst als nichtstrikte Schranke benutzt werden. Wenn die kleinstmögliche Vorgängeruhr mindestens die grösstmögliche Nachfolgeruhr ist, ist die strikte Ordnung ausgeschlossen. Bei einer Zweiteilung werden beide geschlossenen Teilboxen einschliesslich ihres gemeinsamen Randes geprüft.

Ein gesonderter Uhrzeuge fasst die Abhängigkeit von derselben alten Uhr in mehreren Kragenbeiträgen vor der Intervallschätzung zusammen. Je Gruppe (ein freies positives Gewicht oder alle Kragenterme zusammen) werden die Mittelpunktskoeffizienten aller Zeitdifferenzen nach Uhrkoordinaten gesammelt. Die Fehlerschranke addiert die Beträge der gruppierten Steigungen mal Uhrenradien sowie die Radien der Kopplungs- bzw. Kragengewichtsfaktoren mal den maximalen Betrag der jeweiligen Uhrdifferenz. Die positiven Gewichte dürfen auch hier frei variieren. Bei einem anderen schweren Fall liefert der erste Moment von a ein negatives Intervall, a hat keinen alten Nachfolger, k_ab>0 und s>t. Deshalb sind beide Beiträge zu G_a strikt positiv.

Die Wahl der numerischen Multiplikatoren und der Teilungen erfolgte explorativ. Das Zertifikatsregister gibt alle verwendeten rationalen Zahlen, Koordinaten und Verzweigungen an. Die Nullstellensuche und lineare Optimierung zur Kandidatenauswahl sind für den Nachweis entbehrlich. Der Prüfer wertet jeden Eintrag neu mit Brüchen bzw. nach aussen eingeschlossener Quadratwurzel aus. Aus numerisch gefundenen Nullstellen ausserhalb der geprüften Bedingungen wird keine Existenz- oder Nichtexistenzaussage abgeleitet.

## Wird die Uhr von b durch spätere Materie frei?

Für die sieben ursprünglichen Fälle bei 1/1024 ist die obige Box für t unabhängig von einer terminalen Uhrbedingung an b. Das wird im Zusatztest separat nachgerechnet. Für jede reelle Uhr s von b gilt durch quadratische Ergänzung exakt
```
D_b(s) = D_b* + K(s−s₀)².
```
Alle zusätzlichen Orte liegen hier nach b. Die benötigten alten und neuen Vorgängerzeilen bleiben erhalten. Für die drei leichten Fälle ist K=10. Der positive untere Wert von D_b*−4D₁₉−(9/5)D₂₁ wächst durch den nichtnegativen Zusatzterm oder bleibt gleich. Damit widerspricht D_b(s)=0 für jede Uhr s den erforderlichen alten Dichtezeilen. Der Ausschluss hängt in diesen drei Fällen weder vom Wert noch vom Vorzeichen eines späteren Ausgangsstroms ab.

Für die schweren Fälle gilt K=6. Schreibe J_aus=Σ_{j≻b}k_bj wⱼ(Yⱼ−s). Dann folgt aus G_b=0 und D_b=0
```
J_aus / w_b = K(s−s₀),      |J_aus| / w_b = √(−K D_b*).
```
Die Einschliessung lautet nach aussen gerundet [0,43981; 1,87626]. Bei einem einzigen positiven, terminalen Nachfolger c ist k_bc=1 und J_aus>0. Daher muss s=s₀+√(−D_b*/K) gewählt werden. Die alte Vergangenheit R von c ist ein Ideal mit Q⊆R. Umgekehrt bestimmt jedes solche Ideal zusammen mit a,b≺c eine transitive N26-Erweiterung. Für die vier schweren Fälle gibt es je zwölf solcher Ideale. Das Programm bildet jedes Mal die gesamte Relation neu, bestimmt die Schichten bis c und prüft, dass die bisherigen Koeffizienten erhalten bleiben. Für 46 der 48 Fälle ergibt G_c eine Uhr, die der strikten Ordnung widerspricht. In den beiden anderen Fällen gilt Σᵢkᵢc=0, aber ΣᵢkᵢcYᵢ verfehlt null. Diese beiden Aussagen benötigen keine Lösung weiterer unbekannter Gewichte. Der leichte Befund betrifft beliebig viele rein spätere Orte, der schwere N26-Ausschluss nur den beschriebenen einzelnen Nachfolger. Andere N25-Anbindungen können bei einem zukünftigen Zusatz neue Gleichungen erhalten und bedürfen einer eigenen Prüfung.

[Archivgrundlage und vollständiges Vorgängerregister](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/437)

[Archivierte Feldgleichungen und Sektor](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/f91243e22080ecaec9b1da12ace482c039954d6f/research/rax_cqg/dust_collapse/n23_stationaere_sonde_mit_zwei_links_v0_1)
