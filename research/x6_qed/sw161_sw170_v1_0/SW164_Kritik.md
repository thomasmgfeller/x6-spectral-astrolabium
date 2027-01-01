# SW164 · Kann eine vollständige Ladungsbilanz das Fehlpaar trennen?

[Vorabplan](Pruefplan.md) · [Eigenständiges Prüfprogramm](kritik164.py) · [Daten](kritik164.json) · [Frühere Kontrollserie](../sw151_sw160_v1_0/SW154.md)

Die Gegenprüfung räumt dem Aufbau A die vollständige Kenntnis des Nettostrombetrags im Zeitmesser und dem Aufbau C sogar eine lückenlos durchgesetzte Gesamtquote ein. Ein Schwellenwechsel muss weder die Zeitgrenze noch die Ladungsgrenze erreichen. Beide Aussagen lassen sich am selben Verlauf prüfen.

## 1. Vergleichspaar mit unverändertem Treiber

Verwende die intakte Variante 6901 mit START bei 5 ns, getrennt an Adresse 23 und 26. Nominale Anforderung ohne Drift bei 3750 bzw. 6750 ps ab ID-Beginn. Im optischen Aufbau B einschliesslich der gemeinsamen Verzögerung, ausgedrückt im kompensierten Bezug. Die erste reguläre D-Flanke liegt bei rund 5191 ps, die zweite bei 8188 ps. R = 25 Ω, C_D = 40/ln 2 fF, damit τ = 1/ln 2 ps. Die Grundlast neben J, Zelle, V, L, F beträgt C_D − 30,60 fF und liegt in [0,100] fF. W mit 0,20 fF und Zusatz 0,40 fF inklusive Kopplung 0,08 fF sind eingerechnet. Masse, Nachbarleitung und Hub U konstant.

Schreibe s in ps relativ zur ankommenden Anforderung, b = 0 bei 23 und b = 1 bei 26. Im Quotenintervall [−900,+100] bleibt der reguläre Treiber auf b. Vor dem betrachteten Intervall lag die letzte Flanke mindestens 500 ps zurück oder es herrschte Anfangsruhe. Der Rest y₀ = |v₀−b| des intakten Verlaufs ist somit kleiner als ε = 2⁻⁵⁰⁰. Er klingt monoton ab. Sowohl die Variation als auch der reguläre absolute Ladungsdurchsatz in Einheiten C_D U liegen dort unter ε.

Die folgende Glocke ist beliebig oft stetig differenzierbar. Alle ihre Ableitungen verschwinden am Rand, denn der exponentielle Faktor fällt schneller als jede Potenz von 1−r².

    r = s/d
    f(s) = exp(−a r²/(1−r²)) für |r| < 1, sonst 0

Zwei voneinander verschiedene Prüfprofile sind

* Standard, d = 1/32 ps, a = 1, v₁ = v₀ + (1−2b) · 0,51 f.
* Skaliert, d = 1/25 ps, a = ln(1,02) · ((32/25)²−1), v₁ = v₀ + 1,02 (1/2−v₀) f.

Beide Spannungen liegen im Logikhub. Bei null liegen sie strikt auf der Gegenseite der Schwelle. Beim skalierten Fall ist v₁−1/2 genau (v₀−1/2)(1−1,02 f). Die beiden Querungen liegen daher selbst mit Rest **exakt bei ±1/32 ps**. Der Gegenpegel hat dieselbe Dauer wie im kritischen SW155-Fall, aber weniger Höhe. Eine Verringerung jedes d um einen beliebigen positiven Faktor kleiner eins verkürzt den Verlauf unter Erhalt der strikten Bitänderung. Beide Verläufe treffen die gesunde Fortsetzung vor der nächsten Probe exakt.

## 2. Ladung aller Quellen und Senken

Setze g = |v₁−v₀| und σ = 1−2b. Die Portspannung bleibt auf b. Die zusätzliche lokale Quelle ist ein einziger bidirektionaler Fehlerstrom im bisherigen C-Zweig. Mit t in Sekunden und SI-Einheiten genügen

    i_Port = (b−v₁) U/R
    i_lokal = σ U (C_D dg/dt + g/R).

Die Summe erfüllt die Knotengleichung. Für Quelle und Senke dürfen alternativ getrennte, nie gleichzeitig leitende lokale Pfade das positive bzw. negative Teilstück übernehmen. Das ergibt denselben absoluten Durchsatz. Eine unterstellte separate Einspeisung von ausserhalb der Fehlerdomäne ist unnötig. Der defekte Zweig darf lokal Ladung aufnehmen und abgeben. Bei ausschliesslicher Leitungsführung durch einen unvermeidbaren externen Begrenzer müsste diese Voraussetzung erneut untersucht werden.

Sei H = ∫g ds in ps. Es gilt H ≤ 2d · 0,51. Die Gesamtvariation TV(g) ist im Standardfall 1,02, im skalierten Fall höchstens 1,02 + 1,02 ε nach Produktregel, Monotonie von y₀ und TV(f) = 2. Aus den beiden Stromgleichungen folgen, **getrennt vor der Addition der Beträge**, die Schranken

    Q_Port/(C_D U) ≤ ε + H/τ
    Q_lokal/(C_D U) ≤ TV(g) + H/τ
    Q_gesamt/(C_D U) ≤ 1,02 + 3 ε + 2 H/τ.

Der Kopplungsbeitrag durch dx/dt ist null. Die Ladung des Koppelglieds durch die Bewegung von D selbst steckt bereits in C_D. Selbst ihre nochmalige Zählung als zusätzlicher Betrag würde höchstens (0,08/C_D) · (1,02 + 3 ε) kosten, mit beiden Kapazitäten in fF. Für beide Profile bleibt die Summe unter 1,10.

| Profil | Stützdauer ps | H höchstens ps | Durchsatz garantiert kleiner als | Durchsatz im Raster, gerundet |
|---|---:|---:|---:|---:|
| Standard | 0,0625 | 0,031875 | 1,065 | 1,03345 |
| Skaliert | 0,08 | 0,0408 | 1,077 | 1,05748 |

Der Durchsatz ist monoton als Funktion der Integrationszeit. Die Gesamtquote wird auch zwischen Anfang und Ende nie erreicht. Das gilt selbst für eine ideale, unmittelbar wirksame Begrenzung des gesamten absoluten Durchsatzes. Zum Vergleich fordert das ursprüngliche SW155-Profil mit Spitze 0,75 allein für Hin- und Rückweg mindestens 1,50 bis auf winzige Reste. Für dieses erkennt C die Überschreitung. Ein Verschwinden der vorzeichenbehafteten Nettoladung ist für den neuen Gegenfall belanglos.

## 3. Beobachtungen und Fehlerdomänen

* **A**. Der Port bleibt selbst bei vollem Hub unter 41 mA/V. Der zusätzliche lokale Pfad liegt am Eingang hinter der Zuleitung. Auch ein vollständig erfasster Nettostrom kann die Zeitgrenze nicht erreichen. Grosse Werte treten zusammen höchstens 0,08 ps auf, die kleinste Ansprechdauer beträgt 0,20 ps.
* **B**. Die lokale Fehlwirkung liegt auf der Empfangsseite des optischen Übergangs. Der Träger ist vorhanden, die Bereitschaft intakt. Der leitende Übertritt von der Quelle ist null. Es bedarf keiner zweiten Störung am Lichtweg oder an der Versorgung.
* **C**. Die Quote wird im betroffenen Takt nicht erreicht. Davor und danach sind die Ströme wieder dieselben. Bei regulären 3-ns-Pulsen der Pflichtserie liegt in jedem 1000-ps-Takt höchstens eine reguläre Treiberflanke. Tritt sie auf, war der vorherige Treiberzustand am Taktanfang mindestens 900 ps stabil. Der Durchsatz im Takt beträgt höchstens 1 + 2⁻⁹⁰⁰. Ohne Treiberflanke ist er höchstens 1. Das schliesst verkürzte Anfangs- und Schlussstücke ein. Restquoten oder analoge Spitzen werden gemäss Plan nicht ausgegeben. Die Abrechnung bis +100 ps und der Transport von 64 ps enden vor der frühesten Ausgabe bei +190 ps.

W bleibt bei jeder Fensterlage unter ε + 0,0408/0,4 < 0,103 Abstand zum Plateau. Der andere Zeitmesser ist immer aktiv. Die Abstände bei V und L bzw. M sind höchstens ε + 0,02 + 0,0408/8 und ε + 0,01 + 0,0408/32. Damit bleiben die alten Codes unverändert. F und J sehen keinen hinreichend alten Übergang. Für J wähle +16 ps. Alle späteren Flankenzeiten stimmen exakt.

Der eine C-Zweigfehler umfasst den lokalen Strom und das Setzen der bisherigen Schiene nach echtem 00, mit unveränderter Q-Folge. Kein Beobachter wird verändert. Schienenwechsel wie im intakten Fall bei +105 und +565 ps, E bei −170, +125, +275, +425, +585 ps, Zusatzrahmen bei −100, +200, +350 und +600 ps. Auch bei B sind die absoluten Zeiten innerhalb seines Paars gleich. Alle anderen Leitungen und Proben bleiben gleich. Das ergibt denselben vollständigen gebundenen Beleg mit zwei Abzügen, Alarmen, Quittungen und Rücklesung. Die zwingend auswertbare Vollserie hat somit in beiden Fällen dieselben 36 000 Ergebnisse und denselben strikten SW16-Entscheid. Die Gleichheit folgt durch Einsetzen in die unveränderte Lesekette. Das lokale Prüfprogramm berechnet die neuen kontinuierlichen Gegenbeispiele, der separate Serienlauf prüft die Lesekette.

Ein gleichzeitiger unabhängiger Ausfall eines Stromzählers neben dem C-Fehler wäre unzulässig. Ebenso wird weder eine beliebig veränderliche Vergleichsmasse noch ein gemeinsamer Ausfall aller Versorgungen benötigt. Das Gegenpaar verwendet ausschliesslich die gemeinsame Beobachtung desselben belasteten Knotens bei intakten Referenzen. Es sagt nichts über die Frequenz solcher Fehler in realer Hardware. Die im Raster ermittelten Nettostromspitzen liegen bei rund 2,04 bzw. 63,6 **A je Volt** und wachsen mit abnehmender Dauer. Eine reale Quelle mit dieser Eigenschaft ist nicht nachgewiesen.

## 4. Gegenprobe zur stärkeren Annahme eines idealen Nettolimits

Lokaler Sonderfall für A, ohne Anspruch einer weiteren Vollseriensimulation. Wähle C_D = 24 fF, etwa mit J = 10, Zelle = 5, V/L/F je 2, W = 0,20, Zusatz = 0,40 und freier Last = 2,40 fF. Betrachte auf einem stabilen Plateau das Dreieck der Höhe 0,51 mit Halbbreite 0,25 ps, gemittelt durch Faltung mit einer nichtnegativen glatten Dichte der Masse eins auf [−0,002,+0,002] ps. Die Glättung vergrössert die Steigungsschranke 2,04 pro ps nicht. Die Höhe bei null bleibt mindestens 0,50592. Der Betrag des Nettostroms bleibt bis auf den vernachlässigbaren Rest unter oder bei 48,96 mA/V, also unter dem kleinsten vorgesehenen Limit 50 mA/V. Die Fläche bleibt 0,1275 ps. Bei W mit Apertur 0,6 ps und Schwelle 0,225 liegt das Mittel mit 0,2125 plus Rest zu niedrig. Dieser Gegenfall betrifft das **Netto**limit. Eine Begrenzung der Summe aller Strombeträge ist eine andere Bedingung.

## 5. Reproduktion

Python 3.12, keine Zufallsauswahl, keine Importe anderer Studien. Die rationalen Prüfungen schliessen den Rest ein. Die Zahlen im Raster verwenden das Grenzplateau und je 16 384 Teilintervalle für beide Polaritäten und drei Breiten. Der Strom folgt aus der Ladungsänderung pro Teilintervall mit Mittelpunktwert für den Widerstand. Die gerundeten Anzeigen sind keine nach aussen gerundeten Beweisschranken.

```sh
python3 -IBS kritik164.py | cmp - kritik164.json
```
