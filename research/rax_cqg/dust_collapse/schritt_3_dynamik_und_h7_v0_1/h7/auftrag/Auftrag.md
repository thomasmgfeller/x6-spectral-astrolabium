# Replikationsauftrag H7 · Zwei endliche Ordnungen

**Prüffrage.** Ergibt die vollständige H7-Signatur für die beiden Ordnungen P und Q denselben Wert? Gibt es eine richtungserhaltende Bijektion zwischen ihnen? Geprüft wird die Implikation „gleiche H7-Signatur ⇒ isomorphe Ordnung“ für diese zwei Eingaben.

Für eine ergebnisblinde Bearbeitung genügen diese Datei und Matrizen.json. Verwenden Sie für die erste Auswertung Ihren eigenen Rechenweg. Speichern Sie Rechnung und Ergebnis vor dem Öffnen des Begleitmaterials. Ein eigenständiger Bericht soll auch dann erhalten bleiben, wenn er von der Vergleichsrechnung abweicht.

## Eingabe und Konventionen

Jede der sieben Zeilen ist eine Bitfolge. Das linke Bit bezeichnet Spalte 0. Der Eintrag Cᵢⱼ=1 bedeutet, dass i strikter Vorgänger von j ist. C enthält die vollständige transitive Relation einschliesslich nicht unmittelbarer Vorgänger. Prüfen Sie Irreflexivität und Transitivität direkt für beide Matrizen.

Definieren Sie S=C+Cᵀ, A=C−Cᵀ und K=SA−AS. Für jedes M ist χ_M(t)=det(tI−M). Geben Sie das monische ganzzahlige Polynom als Liste der acht Koeffizienten in absteigender Potenz von t aus. Zwischenwerte sollen sich ohne Gleitkommatoleranz kontrollieren lassen.

Es seien d⁺(v)=Σⱼ Cᵥⱼ und d⁻(v)=Σᵢ Cᵢᵥ. Zählen Sie die minimalen Elemente mit d⁻=0 und die maximalen mit d⁺=0. Ein isoliertes Element gehört zu beiden Zählungen. Setzen Sie W_future=Σᵥ d⁺(v)(d⁺(v)−1)/2 und W_past=Σᵥ d⁻(v)(d⁻(v)−1)/2. Bei diesen Gabeln dürfen die beiden verschiedenen Endpunkte miteinander vergleichbar sein.

Die vollständige Signatur in festgelegter Reihenfolge lautet

    (n, χ_S, χ_A, χ_K, n_min, n_max, W_future, W_past).

## Abzugebende Ergebnisse

1. Die beiden vollständigen Signaturen und das Ergebnis des feldweisen Vergleichs.
2. Die Zahl der Permutationen π mit Cᴾᵢⱼ=Cᑫ_{π(i),π(j)} für alle i,j. Prüfen Sie zusätzlich mit transponierter Zielmatrix Qᵀ. Berichten Sie beide Zahlen separat. Die H7-Hypothese verwendet ausschliesslich die erste Äquivalenz. Ein kurzer struktureller Beweis kann die Permutationsprüfung ergänzen.
3. Eine Positivkontrolle mit einer Umbenennung derselben Ordnung und eine Negativkontrolle mit einer ausdrücklich benannten Änderung. Dokumentieren Sie die Matrizen oder die angewandte Abbildung.
4. Eingabe-Hash, verwendete Sprache und Version, Programm oder vollständiger Handrechenweg und Resultat. Vermerken Sie, ob vor dem Fixieren des Resultats bereits Vergleichswerte bekannt waren. Für die Einordnung genügen „für dieses Paar bestätigt“, „durch dieses Paar widerlegt“ oder „Prüfung unvollständig“, jeweils mit Begründung.

Der Umfang ist auf ein Matrizenpaar begrenzt. Die Größe des gesamten Atlas, eine Minimalitätsaussage und physikalische Folgerungen erfordern separate Evidenz.
