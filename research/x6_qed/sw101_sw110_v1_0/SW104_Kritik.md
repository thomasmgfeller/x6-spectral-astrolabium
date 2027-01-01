# SW104 · Welche Störung sieht J trotz direktem Abgriff nicht?

[SW101](Pruefplan.md) · [Unabhängiges Programm](kritik104.py) · [Rechendaten](kritik104.json)

## Zwei verschiedene Eingänge mit denselben Beobachtungen

Die Rechnung verwendet einen einzigen zugelassenen Zweigfehler. Im C-Zweig wechselt der P-Ausgang kurz den Pegel und P verpasst gleichzeitig die Übernahme. Beides sind Wirkungen im selben Zweig. Q und J dürfen intakt bleiben. Eine Einschränkung auf einen elementaren Bauteilausfall wäre eine andere Aufgabe.

Zeiten in ps ab der ersten ID. Der START beginnt bei 5000 und endet bei 8000. Nominale C-Schwelle 250 mV, effektiver Lastrest null. Aus dem geladenen Anschluss mit U = 2 000 000 / 4023 mV, T = 1 100 000 / 4023 ps folgen die Querungen

- Anstieg bei 5000 + T ln(U / (U − 250)) ≈ 5191,102449.
- Abfall bei 8000 + T ln(U (1 − exp(−3000/T)) / 250) ≈ 8187,953298.

P und Q laufen nominell. Bei J gilt eine konstante Phase +16 mit lokalen Fehlern null, ohne Drift, mit gültigen Referenzmarken und ohne Versorgungsalarm. Die Erholung zwischen zwei Pegelproben beträgt jeweils 1000 ps. Nach 40 ps Bestätigung, deren Abzug und Rundung meldet J die Marken 5210 und 8200. Der kleinste Abstand zur Sollprobe beträgt 450 ps. Das 120-ps-Fenster bleibt frei. Die folgenden Varianten betreffen jeweils nur die erste ID.

| Variante | D abweichend im Intervall | P-Probe | D an P-Probe | P gespeichert | Q | J-Probe | J gespeichert |
|---|---|---|---|---|---|---|---|
| Tief auf Hoch, Adresse 26 | [6740, 6760) | 6750 | 0 | 1 | 1 | 6766 | 1 |
| Hoch auf Tief, Adresse 23 | [3740, 3760) | 3750 | 1 | 0 | 0 | 3766 | 0 |

Bei jeder Variante enthält das vorherige P-Register schon den intakten Wert. Das einmalige Halten verdeckt die Änderung an genau dieser Adresse. Die J-Pegelprobe liegt 6 ps nach dem Ende der Störung. Der Wechsel dauert nur 20 ps, sodass J keine zusätzliche Flanke bestätigt. Die regulären Übergänge liegen weit genug entfernt, um die Qualifikation nicht zu beeinflussen. Keine weitere Pegelprobe ist betroffen. Dasselbe gilt, wenn Q denselben kurzen Gegenpegel erhält und ebenfalls hält. Ein gemeinsamer Ausfall von C und J ist für diese Beispiele entbehrlich und läge ausserhalb des Vertrags.

Das Argument funktioniert auch mit entgegengesetztem Vorzeichen des J-Abtastversatzes bei gleichem Betrag. Für die symmetrische Störung genügt allgemein ein Abstand der J-Probe von der P-Probe über 10 ps bei ausreichend weit entfernten Nachbarproben. Alle Ungleichungen im Beispiel sind strikt. Der Nachweis hängt weder von einer Gleichzeitigkeit an der Schwelle noch von einer Entscheidung über eine Rundung auf der halben Stufe ab.

## Einbettung in eine vollständige Serie

Die Störung kann lokal in den ersten START einer vollständigen intakten Serie eingesetzt werden. Insbesondere eignet sich die SW69-Serie 6901 mit dem ebenfalls auf 5 ns gesetzten START der ID 25 824. Die öffentliche Originalfolge verwendet dort als Ausnahme 4,25 ns. Bei der abgeleiteten Kontrolle liegen die START-Anfänge 80 ns und benachbarte Datenanfänge je Leitung mindestens 50 ns auseinander. Damit verbleiben mindestens 47 ns Ruhe. Die veränderte Kontrolle ist gesondert vom öffentlichen Originallauf zu zählen.

Die Störung lässt Anschluss, R, alle übrigen Zweige, Referenzaufzeichnungen, Betriebsmeldungen, Zähler, Schreiben und Speicherabzüge unverändert. Die unbestätigte Gegenphase besitzt nach SW101 keinen eigenen Meldeweg. Bei identischer Speicherung sind auch vollständige Bindung und Rücklesung identisch. Die ganze sichtbare Eingabe eines deterministischen Lesers ist somit dieselbe. Einerseits muss die intakte Kontrolle nutzbar bleiben, andererseits verletzt dieselbe Freigabe im gestörten Fall die Pflicht zur Übernahme des tatsächlichen D-Bits. Eine falsche elektrische Zuordnung oder SW16-Entscheidung folgt daraus nicht. Diese lokale Rechnung ist unabhängig von der getrennten Integration der Vollserie.

## Prüfung des belasteten Ausgangs

Der SW101-Vertrag erlaubt die direkte Angabe der D-Intervalle. Zur gesonderten Plausibilitätsprüfung wähle 25 Ω, 15 fF Zusatzlast und (40 / ln 2 − 15) fF ursprüngliche Last. Damit ist τ = 1 / ln 2 ps. Die Verzögerung eines isolierten Sprungs bis zur halben Höhe ist genau 1 ps und gleicht die feste Kompensation aus. Der Zusatz am isolierten Sprung ist 25 · 15 · 0,001 · ln 2 ≈ 0,260 ps. Die Zeitverschiebung wird nur einmal angesetzt.

Betrachte eine anfänglich hohe normierte Spannung 1. Beim Treibertief der Länge L > 1 fällt sie auf exp(−L/τ). Der halbe Pegel wird beim Wiederanstieg nach weiteren τ ln(2 (1 − exp(−L/τ))) erreicht. Die Breite am D-Knoten ist also

    w = τ ln(exp(L/τ) − 1),    L = τ ln(1 + exp(w/τ)).

L = 20 ergibt w ≈ 19,999998624 ps. Für w = 20 genügen rund 20,000001376 ps. Die Breite w = 40 erfordert hier sogar etwas mehr als L = 40. Für die Gegenrichtung gilt die gleiche Rechnung mit invertierter Spannung. Bei der ersten Hochphase vor dem Einbruch liegen über 1500 ps Einschwingzeit vor. Vor dem regulären Abfall folgen nach dem Einbruch nochmals über 1400 ps. Nach 1400 ps beträgt die Restabweichung von der jeweiligen Schiene höchstens 2⁻¹⁴⁰⁰. Für eine Restabweichung ε unter 1/2 ist die Verschiebung einer anschliessenden Halbwertquerung durch 2τε begrenzt, da −ln(1−ε) ≤ 2ε. Die endliche Vorgeschichte ändert weder die Pegelproben noch die gerundeten J-Marken. Schon ein Treiberpuls von 20 ps mit dem angegebenen Beginn erfüllt alle strikten Abstände. Die Rechnung bestätigt die Möglichkeit im idealisierten Einpol. Über die Entstehung eines solchen Defekts in einem realen Bauteil oder seine Wahrscheinlichkeit macht sie keine Aussage.

## Gegenkontrollen und Raster

Ohne Halten ändert sich das gespeicherte P-Bit. Bei synchronem J sehen die J-Pegelproben den 20-ps-Wechsel. Bei Beginn 30 ps vor P und J-Versatz +16 ps bleibt ein Gegenpegel von 39 ps verborgen. Ab 40 ps wird er bestätigt und die Marke sperrt. Ein 200-ps-Gegenpegel um P fällt sowohl bei den Pegelproben als auch an den Flanken auf.

Das unabhängige Raster prüft für jede Polarität D-Breiten w von 2 bis 80 ps, alle ganzzahligen Anfänge a strikt zwischen −w und 0 relativ zur P-Probe und J-Versätze j von −16 bis +16 ps. 2288 Abtastungen auf den Grenzen werden je Polarität separat ausgewiesen und aus der strikten Rechnung genommen. Unter den übrigen 101 992 Paarungen je Polarität bleiben 8000 lokal unsichtbar. Zum Abgleich gibt es für jede Breite w < 40 und jeden Versatz j genau max(0, min(w−1, |j|−1)) solche Lagen. Die Werte beschreiben die gewählte Suchmenge. Sie sind keine Ausfallraten.

Diese Ununterscheidbarkeit betrifft die Kombination aus einer versetzten Pegelprobe, einem Wächter mit endlicher Qualifikationsdauer und dem erlaubten C-Zweigfehler in SW101. Ein Schluss über alle physikalischen Beobachter wäre nicht gedeckt.

Reproduktion im Studienordner mit Python 3.12 über `python3 -IBS kritik104.py | cmp - kritik104.json`. Keine Zufallszahlen und keine Importe aus den Lesern oder Signalgeneratoren.
