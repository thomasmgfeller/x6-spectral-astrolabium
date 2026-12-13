# Der Fall λ = 0 ist im untersuchten stationären Modell ausgeschlossen

**Satz.** Für beide Ordnungen, beide Präparationen und alle acht Randgewichte gibt es bei λ = 0 keine streng zeitgeordnete stationäre Lösung mit den festgelegten positiven und verschwindenden Gewichten. Es genügen die drei Dichtegleichungen bei 16, 19 und 21 sowie die Uhrbilanzen bei 21 und 22. Die Aussage umfasst auch Zweige fern der Archivlösung und benötigt kein Beobachtungsfenster.

Es gelten die 18 Randmitten des Versuchsplans. Nur der Koeffizient von 22 nach 21 wird von 101 auf 1 geändert. Insbesondere bleibt der Koeffizient von 22 nach 7 bei −81/8. Die Obergrenze 1 für die freien Gewichte wird im Beweis nicht benötigt.

## Notation

Bezeichne mit T das Seitenende und mit W dessen Gewicht. Die Zwischenereignisse sind 23 auf N25 und 23, 24 auf N26. Von den Rohuhren bei 15, 16, 19, 21, 22 ziehen wir jeweils die Rohuhr bei 2 ab und erhalten in dieser Reihenfolge u, v, z, x, m. Schreibe L = 2 − y₂, p = y₂₁ − y₁₇, q = y₂₁ − y₂₀ und t = x − m. Die Ordnung verlangt

    0 < u < v < z < x < L < 5,01
    p > t > 0,   q > t > 0.

Für b₀ = y₂ − y₀ und b₁ = y₂ − y₁ liefern die rationalen Randmitten

    b₁ > 0,999
    2,999 < E = 19 − 8 b₀² + 16 b₁² < 3,001
    −1/128 ≤ F = −8 b₀ + 16 b₁ < 0,0001.

## 1. Die frühere Uhr u ist grösser als 0,9

Aus den Dichtegleichungen bei 16 und 19 folgt durch Ausmultiplizieren

    2(u − F)v = E + u² − 10⁻¹¹(v − u)²
    0 = 19 − 8 b₁² − 9u² + v² + 2(9u − 8 b₁ − v)z.

Falls u ≤ 0,9, ergibt die erste Zeile v > 2,09. Denn 2,998 + u² − 4,18(u + 1/128) fällt bis 0,9 und bleibt dort positiv. Der Koeffizient von z in der zweiten Zeile ist nun negativ. Wegen z > v ist deren rechte Seite kleiner als

    19 − 8 b₁² − 9u² + 2(9u − 8 b₁)v − v².

Dieser Ausdruck steigt mit u und fällt mit b₁ und v in dem betrachteten Bereich. Schon bei u = 0,9, b₁ = 0,999, v = 2,09 ergibt er −0,190668. Dieser Widerspruch beweist u > 0,9.

## 2. Die beiden Bilanzen erzwingen kleine Zeitabstände

Setze d = 9v − 16u − z. Die eingehende Uhrkombination bei 21 ist A = d − 9(p+q) + t. Die Bilanz bei 21 verlangt

    w₂₁ A ≥ −9 W(L − x).

Die übrigen ausgehenden Beiträge zu den Zwischenereignissen sind positiv. Der Endkoeffizient beträgt −9 auf N25 und 16 auf N26. Bei 22 verschwindet jeder eingehende Beitrag wegen w₂₂ = 0. Definiere die affine Funktion

    B(r) = − Σⱼ K₂₂,ⱼ wⱼ (yⱼ − r),    j ∈ {7,8,9,10}.

Ihre Werte bei y₁ und bei 2 übersteigen in jeder Randbelegung 570 W. Daher gilt diese Schranke im ganzen Intervall, insbesondere bei y₂₂. Die übrigen Ausgänge von 22 haben Koeffizient −9 zu jedem Zwischenereignis und 16 bzw. −8 zum Seitenende. Folglich

    w₂₁ t ≥ B(y₂₂) − 16 W(2 − y₂₂) > 450 W,

denn y₂₂ > y₁ > −5. Zusammen mit L < 5,01 ergibt das A > −t/5. Aus 2t < p+q folgt

    d > 9(p+q) − 1,2 t > 8(p+q) > 0.

## 3. Die Dichtegleichung bei 21 wird verletzt

Aus d > 0 und z > v folgt v > 2u. Einsetzen in die Gleichung bei 16 ergibt 3u² − 0,0004u < 3,001. Somit u < 1,01. Erneut aus derselben Gleichung folgt

    v < (3,001 + u²) / (2(u − 0,0001)) < 2,12,

da der Bruch auf [0,9, 1,01] fällt. Es folgt d < 8v − 16u < 3 und damit p+q < 3/8.

Die Dichtegleichung bei 21 verlangt nun

    0 = 19 + 16u² − 9v² + z² + 2dx − 9(p²+q²) + t².

Wegen x > z und d > 0 übersteigt z² + 2dx den Ausdruck 2(9v − 16u)z − z². Diese Parabel wächst zwischen v und z, denn z < 9v − 16u. Setzt man v als untere Grenze ein, wird die rechte Seite der Dichtegleichung strikt grösser als

    19 − 16u² + 8(v − 2u)² − 9(p+q)²
    > 19 − 16·1,01² − 9·(3/8)² = 1,412775.

Sie kann daher nicht verschwinden. Damit ist der Satz bewiesen.

## Nachrechnung und Geltungsbereich

Mit Python ab 3.10 im Paketordner `python3 -B ausschluss.py` ausführen. Das Skript prüft die verwendeten Zeilen und Relationen, die rationalen Randmitten und alle numerischen Hilfsungleichungen. Die algebraischen Schlüsse stehen im Beweis. Die Rechnung benutzt weder Newton-Startwerte noch Ergebnisse einer numerischen Fortsetzung. Das Resultat betrifft ausschliesslich die genannten stationären Gleichungen und Randdaten.
