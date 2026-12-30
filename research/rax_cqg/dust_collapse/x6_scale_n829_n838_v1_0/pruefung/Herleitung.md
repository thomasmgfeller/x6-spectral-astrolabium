# Zwei gekoppelte Folgeorte in einer Ordnung mit 209 Orten

30. Dezember 2026 · Variante II · Λ = 0 vorgegeben · P3 HOLD

## N829 · Grenze eines einzelnen Empfängers

Im [Vorgängerblock](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/0c13c10eab4a9b863689522af3cc6ce1678b412e/research/rax_cqg/dust_collapse/x6_scale_n819_n828_v1_0/pruefung/Herleitung.md) bezeichnet s die Zahl der geteilten Eltern zweier Kontakte. Die Zahlen i und j zählen zusätzliche q- und r-Anschlüsse an anderen Zweigen. Für positives Gewicht des freien Empfängers erzwingt die gemeinsame Lösung gleiche Kontaktverschiebungen h ≥ 0. Dies folgt aus der strikten Monotonie der beiden identischen kubischen Gleichungen bei festem Empfängerzustand. Der Zeitabstand g zum Empfänger ist positiv. Für die Gleichung des Empfängers gilt mit den drei Konstanten aus N820

    0 = b + (a−2)h + ag
    a = −34 + 26s + 15i + 8j
    b = (4−2s)u₁ + s u₂ + i u_q.

Bei a ≤ 0 und b < 0 oder bei a ≥ 2 und b > 0 ist das unmöglich. Die Funktion one_site in [messung.py](messung.py) prüft die 31 Profile mit nach aussen gerundeten Intervallen. Nur (s,i,j) = (0,2,0), (1,0,2), (1,0,3) überstehen den Vorzeichentest. Die Abbildung dieser drei Tripel auf (i,j) ist injektiv. Eine feste Anschlussliste bestimmt (i,j) und lässt damit höchstens ein s zu. Schon vor der Lastprüfung fehlt das erforderliche Paar. Das erste Tripel verletzt überdies die Lastgrenze. Die übrigen beiden betreffen dasselbe s. Die [Originalrechnung](Referenzen.md) wurde erneut ausgeführt.

Ein zweiter Ort ändert die Gleichung des ersten. Deshalb muss man die freien Reaktionen für beide Orte neu aufstellen.

## N830 · Zwei zulässige Schaltungen

Der [Plan](Pruefplan.md) beschränkt die Untersuchung auf zwei Eingänge ohne zusätzliche Stammleitungen. A vereinigt die Kontakte an U, B an V. In B werden beide Rollenzuweisungen geprüft. Die [Vollständigkeitsbegründung](Algebra.md) zählt direkte Eltern und vermeidet redundante Kanten.

## N831 · Variation mit Rückwirkung

Die [vollständige Rechnung](Algebra.md) gibt alle Schichten und die Reaktionen beider X, beider Empfänger und der früheren Orte an. An U folgt aus der Rückwirkung des späteren V zwingend ein positiver eingehender Term. An V muss der entsprechende Term verschwinden. Die beiden Vorzeichenbedingungen genügen hier zur Entscheidung. Sie benutzen keine Näherung für die neuen Uhrwerte.

## N832 · Umfang und Gegenprüfung

Die Hauptrechnung erzeugt alle 3×3-Matrizen durch zwei Zeilen und die erzwungene Restzeile. Bei neun Kontakten gibt es je Matrix 36 ungeordnete Paare. D zählt Paare in derselben Matrixzelle. Weil jede der sechs Zeilen- oder Spaltengruppen drei Paare enthält und ein Paar mit s = 2 doppelt eingeht, sind die Häufigkeiten 18+D, 18−2D und D. Die Tabelle zählt Eingaben mit Vielfachheit. Sie definiert kein Wahrscheinlichkeitsmass.

| s | A | B einschliesslich Tausch | Widerspruch A | Widerspruch B |
|---|---:|---:|---|---|
| 0 | 1 206 | 2 412 | U | U und V |
| 1 | 558 | 1 116 | U | U und V |
| 2 | 216 | 432 | V | U und V |

[messung.py](messung.py) hebt alle 72 Zweig- und Stammumbenennungen auf die 198 Stammorte, ihre Vorgängermengen, Uhren und Gewichte. Für die 55 Tabellen und die 81 geordneten Kombinationen von zwei Elternpaaren werden Transport und Vielfachheiten geprüft. Das Vertauschen gleicher Kopien permutiert nur die Vertreter innerhalb derselben Zelle. Mitgeführte Rollen und Anschlussmengen erhalten die aktiven Spalten. Unterschiedliche X bleiben auch innerhalb einer Zelle verschiedene Orte.

Je Profil vergleicht die Hauptrechnung Schichten, vier Gewichte und vier Reaktionen mit dem unveränderten Kern an ungleichen Testuhren T+1/50, T−1/100, T+1/10 und T+1/5. Diese Einsetzungen prüfen die Formeln und die Abschirmung der Schutzorte. Sie sind keine stationären Kandidaten. Die [zweite Rechnung](Kontrolle.md) baut unabhängig alle 5 940 Graphen auf, zählt ihre aktiven Schichten und erzeugt ganzzahlige Vorzeichenschranken. Sie bestätigt zusätzlich für B den Widerspruch an V. Die [fachliche Gegenprüfung](Fachpruefung.md) prüft die Zeitordnung ohne Vorzeichenannahme über Verschiebungen relativ zu T.

## N833 · STOP

[Gesonderter Beschluss](N833.md). Bereits die notwendigen Empfängergleichungen sind unvereinbar. Die Menge der Kandidaten für eine stationäre Lastprüfung ist leer.

## N834 · NOT_RUN

Keine lokale Rekonstruktion.

## N835 · NOT_RUN

Keine Robustheitsanalyse.

## N836 · NOT_RUN

Keine zeitliche Realisierung untersucht.

## N837 · NOT_RUN

Keine Energie- oder Arbeitsbilanz eines Messablaufs.

## N838 · Reichweite

Es gibt bei dieser Präparation und den beiden minimalen Schaltungen kein stationäres Paar (tV,wV). Der Widerspruch übersteht auch das Weglassen der Lastobergrenze. Der Nachweis sagt nichts über zusätzliche Eingänge oder andere Empfängerfamilien aus. Ein physischer Messvorgang, ein Staubfluss und der Modellschluss des CST-DUST-Vertrags bleiben offen. [Einzelstatus](Entscheidung.md)
