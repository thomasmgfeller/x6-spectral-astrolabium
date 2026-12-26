# N51 · Wie viele Uhren müssen offen bleiben?

## Der eine untersuchte Schritt

Wir übernehmen die gemeinsame Wurzel bei 0, die sechs Ketten mit Zeiten 17, 32, 48, 56 und neun Kinder bei 64 aus N46–N50. Arme.txt enthält die neun Vertreter in der dortigen Reihenfolge. Jedes Ziffernpaar bezeichnet die zwei Ketten unter einem Kind. Gleiche Paare bezeichnen verschiedene Kinder. Ein einziger neuer maximaler Ort z hat als unmittelbare Vorgänger eine nichtleere Auswahl der Kinder. Wir gestatten keine weiteren Seitenanschlüsse. Die Wahl des Anschlusses ist eine Testeingabe. Sie geht weder in die Definition des offenen Randes noch in seine Anfangswerte ein.

Wie N37 führen wir für offene Uhrargumente die Ableitung der bisher angesammelten Wirkung mit. Anstelle der Kettenregel mit vier aktiven Uhren verwenden wir für diesen Schritt eine vorab bestimmte Menge alter Orte. Die alten Uhren bleiben auf ihren Werten. Ihre Ableitungen dürfen sich ändern. Damit wird die frühere Forderung nach sofort verschwindenden Ableitungen an den neun Kindern ausdrücklich gelockert. Ein alter Ort, dessen Ableitung nicht mehr geändert wird, ist nur dann als freier Ort abgeschlossen, wenn diese bereits null ist. Fest präparierte Eingänge können bleibende Reaktionen haben.

## Zuwachs und Bilanz

Sei H = h² = 19/3528, u die Zeit in Einheiten h und pᵢ = (∂I/∂uᵢ)/H. Für einen neuen Ort bei y mit Gewicht w und Koeffizienten cᵢ aus der Anzahl der strikten Zwischenorte gilt die N50-Spalte

    F = 19 + H Σ cᵢ(y−uᵢ)²
    ΔI = g(1−Σ cᵢ) − wF/2 + 1024(w−1/8)².

Die quadratische Korrektur ist eine Zusatzannahme. Die geometrische Konstante hat beim gegebenen Anschluss keine Feldableitungen. Stationarität des Gewichts liefert w = 1/8 + F/4096. Alle alten Gewichtsableitungen bleiben gleich. Bei der Ableitung der stationären Spalte entfällt der Term über die Gewichtsänderung, da ∂ΔI/∂w = 0. Die geometrische Wahl wird dabei festgehalten. Mit q als Ausgangsgradient folgt

    qᵢ = pᵢ + w cᵢ(y−uᵢ)
    q_z = −w Σ cᵢ(y−uᵢ)
    Σ(qᵢ−pᵢ) + q_z = 0
    H [Σ uᵢ(qᵢ−pᵢ) + y q_z] = w(19−F) = w[19−4096(w−1/8)].

Jeder Summand und sein Gegenstück am neuen Ort tragen zur letzten Gleichung das negative gewichtete Abstandsquadrat bei. Dieser Momentensatz ist keine physikalische Energiebilanz. Die vorbereitete Wirkung der Wurzel und der 24 Kettenorte ist in beiden Seiten dieselbe, ihr Gradient kürzt sich heraus. Für die neun bisherigen Kinder allein liefert die Rechnung vor dem Anschluss je Arm den Zusatz 3·(493/4096)·(−376,512,−144,8), an der Wurzel und an den Kindern null. Das Programm prüft die Gleichungen für jede Kinderspalte und jeden neuen Anschluss. Es setzt keine Gegenlast an.

## Scharfer Träger eines vorab geöffneten Randes

Alle neun Kinder und je Arm die Uhren 32, 48, 56 bilden den offenen alten Rand. Trifft eine Auswahl einen Arm d Mal, so ist bei d = 0 kein Ort dieses Arms beteiligt. Bei d > 0 haben seine vier Orte in absteigender Zeitfolge d, d+1, d+2, d+3 Zwischenorte bis z. Ab vier Zwischenorten verschwindet cᵢ. Die Wurzel und die Uhr 17 jedes Arms erhalten somit nie einen Zuwachs. Jedes ausgewählte Kind hat cᵢ = 1.

Bei y > 64 und w > 0 ist der Zuwachs genau dort ungleich null, wo cᵢ ungleich null ist. Schon die Wahlen einzelner Kinder treffen zusammen alle 27 alten Orte, wenn auch die Endzeit offen sein darf. Das Programm prüft hierfür und für alle weiteren Auswahlen den Kontrollwert y = 65 mit stationärem Gewicht. Selbst bei Beschränkung auf die unten gefundenen freien Enden ergibt die Vereinigung je Klasse wieder genau diese 27 Orte. Das ist ein Minimum für eine feste Menge alter Ortskoordinaten, deren Reaktion aktualisiert werden darf. Es ist keine untere Schranke für die Zahl unabhängiger Speicherparameter. Falls y selbst offen bleibt, tritt seine Ableitung zusätzlich hinzu. Die Aussage gilt für eine Erweiterung und garantiert keinen dauerhaften Randabschluss.

## Wenn z beide eigenen Gleichungen erfüllen soll

Für w > 0 fordert q_z = 0 die Gleichung Ay = B mit A = Σ cᵢ und B = Σ cᵢuᵢ. Unter 4’599 Auswahlen tritt A = 0 nie auf. 1’060 Fälle haben y ≤ 64. Die verbleibenden 3’539 haben jeweils genau eine Lösung mit y > 64 und 0 < w < 1. Die Klassen tragen je einen Vertreter bei. Die Zahlen sind Anzahlen von Testfällen, keine Wahrscheinlichkeiten.

In den einfachen Klassen 8 und 9 sind jeweils 72 von 84 Dreierauswahlen zulässig. Unter den 126 Fünferauswahlen pro Klasse sind es 111 beim Prisma und 117 bei K₃,₃. Dieser nachträgliche Vergleich ergibt keine Prognose. Die alten Kinder erhalten bei jeder zulässigen Wahl an jedem ausgewählten Ort den strikt positiven Zuwachs w(y−64). Der offene Rand erfasst ihn vollständig. Er erzeugt noch keinen Ausgleich. Der N50-Ausschluss bei sofort freier alter Kinderschicht bleibt bestehen.
