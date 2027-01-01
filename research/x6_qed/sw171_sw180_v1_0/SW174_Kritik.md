# SW174 · Drei Ausschläge können zwei Richtungswerte exakt ausgleichen

[Vorabplan](Pruefplan.md) · [Unabhängige Rechnung](kritik174.py) · [Rationale Ergebnisse](kritik174.json) · [Arbeitspunkt und Zeiten](../sw161_sw170_v1_0/SW164.md)

## Prüfung am Eingang des Auswerters

Ein Einwand gegen eine allgemeine Überlappung über Messunsicherheit ist die mögliche Korrelation der Fehler beider Messwerte. Für R lässt sich am nominalen Abgriff sogar **vor** Addition der Messfehler dieselbe Antwort erzielen. Der mittlere Ausschlag für sich allein setzt ein Veto. Die beiden zusätzlichen Ausschläge bleiben unter der logischen Schwelle und heben das Veto auf.

Wähle jeweils nur eine Stelle der vorgeschriebenen 5-ns-Vollserie. Bei START 23 ist der Sollpegel b = 0, bei 26 ist b = 1. Die intakte normierte Spannung v₀ im Umfeld der ankommenden Anforderung weicht bei ruhendem Treiber monoton um weniger als ε = 2⁻⁵⁰⁰ vom Plateau ab. Dies gilt mit der Last 40/ln(2) fF und 25 Ω aus SW164. Der Abgriff ist in der Last enthalten. Zeit s in ps relativ zur Probe. Definiere

    T(c,d) = max(0, 1−|s−c|/d)
    g = 0,53 T(0, 0,10) + 0,33125 [T(−0,37, 0,08) + T(0,37, 0,08)]
    Δv = (1−2b) g
    v₁ = v₀ + Δv.

Die Träger überlappen nicht. Die Spannung bleibt im Hub. Die Probe liegt um mindestens 0,03 jenseits der Schwelle, während nur der mittlere Ausschlag die logische Seite wechselt. v₁ und v₀ stimmen ab +0,45 ps exakt überein. Im Vergleichsmodell mit Δv = (1−2v₀)g liegen die beiden Querungen exakt bei ±0,10·(1−0,5/0,53) ps. Die Abweichung dieser Variante vom additiven Modell ist höchstens 1,06 ε. Pro Rohwert ergibt das bei Gesamtvariation 2 des Messkerns höchstens 2,12 ε Unterschied. Die Aussagen über die Codes gelten für beide Varianten.

## R mit Versatz und Gegentest

Bei c = ±a + δ ist der integrierte Beitrag jedes Dreieckskerns die Fläche der Spannung in der rechten Hälfte abzüglich der linken, geteilt durch a. Das folgt durch partielle Integration, da die Gewichte an den Enden verschwinden. Bei δ = 0 und a = 0,25 trägt der mittlere Ausschlag für sich an Adresse 23 die Werte (+0,106, −0,106) bei, an 26 das umgekehrte Paar. Selbst nach Abzug von 0,005 und ε ist der Betrag grösser als 0,10. Jede Seitenfläche beträgt genau 0,0265 ps. Sie liegt in der jeweils äusseren Hälfte und gleicht exakt die zugehörige halbe Mittelfläche aus. Das additive Modell liefert daher **keinerlei Änderung** des analogen Wertepaares.

Für alle erlaubten a und δ bleiben die beiden äusseren Träger in den äusseren Hälften, da 0,29 > 0,26 + 0,02 und 0,45 < 2·0,24 − 0,02. Nur die Teilung des mittleren Dreiecks verschiebt sich. Die Änderung gegenüber intakt ist in beiden Werten gleich

    (1−2b) · 0,53 δ (1−|δ|/0,20) / a.

Ihr Betrag ist höchstens 53/1200. Auch mit ±0,005 und dem intakten Rest bleibt jeder Code ruhig. Das gilt sogar bei korrelierten Fehlern innerhalb dieser Grenzen. Die direkte Integration von h dv zerlegt jede Rampe an den Knicken beider Funktionen und berechnet die Trapeze exakt rational. Pro Polarität ergeben 861 Lagen im Abstand 0,001 ps einen grössten Betrag von 159/4000. Der stetige Nachweis steht unabhängig vom Raster.

## Alte Beobachtungen und ein einziger Zweigfehler

* W sieht bei Apertur bis 0,58 ps höchstens eine Seitenfläche und die Mitte. Die beiden äusseren Träger haben 0,58 ps Abstand. Der Abstand zum Plateau ist damit höchstens 0,0795/0,4 + ε = 0,19875 + ε. Längere Aperturen ergeben höchstens 0,106/0,58 + ε. Beide Schranken liegen unter 0,20. Das Gegenflag ist wie zuvor gesetzt.
* V sowie L und M behalten die Endcodes. Zur jeweiligen Unsicherheit von 0,02 und 0,01 kommen höchstens 0,106/8 und 0,106/32 sowie ε hinzu. Der logische Gegenpegel dauert weniger als 0,20 ps. Bei J mit +16 ps und F mit Mindestalter 2 ps entsteht keine zusätzliche Meldung. Die nächste reguläre Flanke ist unverändert.
* Bei konstantem Massebezug, unbewegter Nachbarleitung und unverändertem optischem Träger folgt in SI-Einheiten aus dem Knotengesetz ein lokaler Strom U(C_D dΔv/dt + Δv/R). Die stückweise lineare Änderung ist stetig. Die Stromwerte an den endlich vielen Knicken sind für die Integralgleichung unerheblich. Der grösste Betrag der zusätzlichen kapazitiven Stromkomponente je Volt beträgt nominell 5,3·(40/ln 2) mA/V, etwa 306 mA/V. Der Widerstandsterm erreicht höchstens 21,2 mA/V. Das sind Modellwerte ohne Beleg für eine reale Quelle oder deren zeitliche Auflösung.
* Lokale Einspeisung und Schienenwahl für b nach echtem Reset gehören zum selben zugelassenen C-Zweig. Q bleibt wie im Kontrolllauf. Versorgung, Uhr, Überwacher und Verwahrung müssen nicht ausfallen. Beim Nennzeitpunkt endet R nach 0,50 ps, spätestens über alle Toleranzen nach 0,54 ps. Selbst 64 ps Transport enden vor der frühesten Ausgabe bei +190 ps. Gleiche Meldezeiten, Alarmzustände, Rücklesungen und Quittungen sind möglich. Damit überträgt sich die Übereinstimmung der übrigen 36 000 Ergebnisse aus dem intakten Lauf. Das lokale Programm zählt keinen eigenen Vollserienlauf.

## Wo der Schluss endet

1. Zwei ideal rechteckige Integrale des Nettostroms über [−1,0] und [0,1] ps ändern sich beim additiven Profil in Einheiten C_D U um (+0,53, −0,53) oder umgekehrt. Der Sprung des Gewichts an der Probe verletzt die Randbedingung von T. Schon eine Teilung bei +0,10 ps liefert hier wieder zwei unveränderte Integrale. Bei beliebig verengtem Profil genügt ein entsprechend kleiner Versatz. Das ist keine allgemeine Garantie für ein neues Gerät.
2. Ein Betrag vor der Integration misst hier eine andere Grösse. Die Gesamtvariation der Änderung ist 2·0,53 + 4·0,33125 = 2,385. Für die wirkliche Bahn bleiben mindestens 2,385 − ε. Der unabhängige Aufbau C aus SW161 würde deshalb bei lückenloser Zählung im ganzen Takt seine Quote erreichen. R ist auf B aufgebaut. Diese Gegenkontrolle begrenzt die Reichweite des Beispiels. Dasselbe gilt für getrennte positive und negative Stromzähler vor der Gewichtung.
3. Beim allgemeinen Satz ist die positive Unsicherheit mit gemeinsam zulässigem Quader eine hinreichende Grundlage für den Vergleich kleiner Abweichungen. Sie folgt weder aus eigener Versorgung noch aus einer einzelnen Auflösungsangabe. Adaptive Fenster sind über identische Präfixe zu behandeln. Exakte zusätzliche Flankenzeiten, aktive Rückwirkung oder ein unabhängiges lokales Ereignis ausserhalb der Kernmessung benötigen einen eigenen Beweis. Die hier geprüften Profile erfordern weder eine zufällige Fehlermaskierung noch ein Modell der Fehlerhäufigkeit.

Wiederholung mit Python 3.12 ohne externe Pakete und ohne Zufall.

```sh
python3 -IBS kritik174.py | cmp - kritik174.json
```
