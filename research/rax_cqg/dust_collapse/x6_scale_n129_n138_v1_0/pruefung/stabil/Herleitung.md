# N132–133 · Wann kommt die Korrektur zu spät?

**Ergebnis von Versuch B.** Bei gleichsinniger Anregung mit 1/4096 und idealem Vorrat reicht mit exakten Messungen eine normierte Kraft von 0,335 pro Arm. Bei Messraster 2⁻²⁰ und Kraftgrenze 1 ist schon nach dem Befehl 9 jede beschränkte Fortsetzung unmöglich. Der erste tatsächlich gekappte Befehl folgt erst bei 11. Der Beweis benutzt die verbleibenden Stellmöglichkeiten und gilt für die hier vorgegebene lineare Strecke. Zur Energiedeckung siehe den [separaten Versuch A](../energie/Herleitung.md).

## Versuch und Notation

Wir verwenden die [Vorserie N122–124](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/c562fb9a81a1c1a1270d6000584d4e75caf6feef/research/rax_cqg/dust_collapse/x6_scale_n119_n128_v1_0/pruefung/stabil/Herleitung.md) und den [Prüfplan](../Plan.md). Jeweils nur ein Sektor ist angeregt. Seine Stellamplitude entspricht deshalb im Betrag derjenigen jedes Arms. Keine Mischung der Sektoren im Versuch. D ist das symmetrische Polynom vom Grad acht mit den ersten fünf Koeffizienten in aufsteigender Ordnung

    +   −73240, −154481, 80682, −8261, 310600
    −   219720, −136431, 82980, −14105, 318216.

Mit dem Verzögerungsoperator s, w[j]=x[j+4], Fremdlast p und tatsächlich ausgeführter Stelllast u gilt D(s)w=128(p+u). Alles startet aus Ruhe. Für jeden Schritt j liest der Regler w[j−14] bis w[j−7] mit ihren Messfehlern. Er ergänzt sechs Schritte mit den tatsächlich angewandten Befehlen und geschätzter Fremdlast null. Seine Forderung setzt den nächsten Vorhersagewert auf null. Bei Kraftbegrenzung wird die Forderung auf [−1,1] projiziert. Der Rest q ist der ausgeführte minus der geforderte Wert. Alle Befehle und Rechnungen sind exakt und beide Kopien stimmen überein. Nur die Messung wird gegebenenfalls gerundet. Das symmetrische Raster hat beliebig viele Stufen in beide Richtungen, bei Gleichstand gewinnt der gerade Rasterindex. Ein endliches Nachrichtenformat braucht zusätzlich eine Begrenzung des Wertebereichs.

## N132 · Notwendige Kraft und Last

Für einen Puls p[0]=a≠0, p[j]=0 für j>0 und u[j]=0 vor 7 muss bei jeder beschränkten Antwort für jede innere Nullstelle z von D gelten

    a + Σ_{j≥7} u[j] zʲ = 0.

Das folgt durch Auswerten der erzeugenden Reihen im offenen Einheitskreis. Für |z|<t<1 liefern die geometrische Reihe und Cauchy-Schwarz die beiden Bedingungen

    U = sup |u[j]| > |a| (1−t)/t⁷,
    L = Σ u[j]² ≥ a² / Σ_{j≥7} Re(zʲ)².

Der [Prüfer](test.py) bestätigt die Nullstellenkreise der Vorserie mit Radius 10⁻⁶ um −0,364422 bzw. 0,652105 + 0,590880 i. Im um die Kreismitte entwickelten Polynom überwiegt auf dem Rand der lineare Term die Summe aller übrigen Beträge. Der Satz von Rouché gibt je eine Nullstelle. Für + ist diese reell. Wir verwenden t=0,364424 bzw. 0,88. Für − ist der Nenner der zweiten Schranke die halbe Summe aus |z|¹⁴/(1−|z|²) und Re(z¹⁴/(1−z²)). Die Ableitung des komplexen Bruchs ist im Kreis durch 14/(1−t²)+2/(1−t²)² beschränkt. Auswertung an der Mitte plus Radius mal Ableitungsschranke begrenzt den zweiten Term nach oben. Für + genügt die reelle geometrische Reihe.

| Sektor | Notwendig U/abs(a) | Notwendig L/a² | Spitzenkraft N124 je Einheit ohne Kappung |
|---|---:|---:|---:|
| + | >744,592563 | >1 190 198,09 | 1371,130241 gerundet |
| − | >0,293631 | >2,69 | 1,776363 aufgerundet |

Die notwendigen Schranken betreffen jeden Regler unter den genannten Anfangs- und Verzugsbedingungen. L ist zunächst nur eine Lastquadratsumme. Für die konkrete N124-Regel bleibt die exakte Antwort ohne Messfehler genau bis |a|=1/max|Cᵢ| frei von Kappung bei U≤1. Das ergibt rund 0,000729325 bzw. 0,562948103. Eine Kappung allein beweist keinen Verlust der Stabilität. Bei + und 1/1024 genügen mit exakten Messungen zwei Kappungen und anschliessend kehrt der Zustand zur Ruhe zurück. Bei − und 1 tritt dasselbe nach insgesamt vier Kappungen ein.

## N133 · Fehlergrenzen für alle Laufzeiten

Schreibe B für die ersten sieben Koeffizienten der Potenzreihe 128/D und C=DB/128−1. Dann enthält C nur Verzögerungen 7 bis 14. Sei e[j] der Fehler der später übertragenen Messung von w[j]. Exakt gilt

    w = B p + C e + 128 q / D₀,
    u = C p + H e + D q / D₀,     H = D C / 128.

Zum Beweis betrachte y=w+e. Seine zusätzliche Fremdlast ist D e/128. Da die sechs gespeicherten Befehle angewandt wurden, fällt ihr Beitrag in der Differenz zwischen y und der Vorhersage weg. Die sieben letzten Lastwerte wirken über B, und nur die aktuelle Kappung trägt direkt mit 128 q[j]/D₀ bei. Subtraktion von e gibt die erste Zeile. Einsetzen in die Strecke ergibt die zweite. Insbesondere gilt die Identität auch bei zustandsabhängiger Rundung.

Seien P und E obere Grenzen für die Beträge von Fremdlast und Messfehler. Mit den Summen der Koeffizientenbeträge M=‖B‖₁, N=‖C‖₁ und R=‖H‖₁ gilt ohne Kappung für jeden Horizont

    sup |w| ≤ M P + N E,     sup |u| ≤ N P + R E.

Falls N P + R E ≤ 1, bleibt die Kappung durch Induktion aus. Für einen einzelnen Puls lässt sich N P in dieser Bedingung durch max|Cᵢ|·|a| ersetzen. Die Schranken sind für frei wählbare, unabhängige Fehler und Eingaben einzeln scharf, da man die Vorzeichen zum gewünschten Zeitpunkt mit den Koeffizienten ausrichten kann. Für tatsächliche Rundungen können nicht alle Fehlerfolgen auftreten.

| Sektor | M | N | R | N·2⁻²¹ | R·2⁻²¹ |
|---|---:|---:|---:|---:|---:|
| + | 0,835234 | 4857,035 | 25 665 574 | 0,002317 | 12,238300 |
| − | 0,003421 | 8,773 | 42 787 | 0,000005 | 0,020402 |

Die fünf Zahlen je Sektor sind jeweils einzeln nach oben gerundet. Für den Fehleranteil allein mit E=2⁻⁽ᵇ⁺¹⁾ beträgt die kleinste garantierende Anzahl b an Nachkommabits 24 bzw. 15. Das ist eine Worst-Case-Aussage für unabhängige additive Fehler. Ohne Eingang und aus Ruhe bleibt die tatsächliche Rundung exakt null. Auch eine beschränkte Dauerantwort garantiert keinen endlichen Gesamtverbrauch.

## Beweis für unbeschränkte Fortsetzung bei einzelnen Versuchen

Nach Befehl k berechnen wir für einen Nullstellenkreis mit Mitte c und Radius ε

    Sₖ = a + Σ_{j=0}^k u[j] cʲ,
    Tₖ = t^(k+1)/(1−t) + ε/(1−t)².

Bei |u|≤1 begrenzt der erste Term jeden künftigen Beitrag an z. Der zweite begrenzt die Auswertungsabweichung des bisherigen Polynoms, denn Σ j t^(j−1)=1/(1−t)². Bei |Sₖ|>Tₖ kann **keine** Fortsetzung mit dieser Kraftgrenze die notwendige Nullstellenbedingung erfüllen, auch bei später perfekter Messung. Für + verengt der Prüfer das Intervall durch 110 rationale Halbierungen mit Vorzeichenkontrolle. Er vergleicht Quadrate ohne Gleitkomma.

| Puls + mit Raster und Kappung | Erster Ausschluss nach Befehl j | Erste Kappung j | Erstes abs(x[t]) > 1/16 bei t |
|---|---:|---:|---:|
| 1 | 0 | 7 | 8 |
| 1/1024 | 16 | 17 | 26 |
| 1/4096 | 9 | 11 | 19 |
| 1/16384 | 12 | 14 | 23 |

Die Indizes von x und der Stelllast sind verschieden. Befehl j wirkt in der Fortschreibung auf x[j+4]. Die Warnung markiert die Grössenordnung des Hintergrundschritts. Aussagen über das Verhalten einer nichtlinearen physikalischen Strecke jenseits dieser Grösse sind offen. Bei − tritt innerhalb der 64 Schritte keine Warnung auf. Der Test liefert dort bei Raster und Kappung für a=1 keinen Langzeitentscheid.

[Protokoll](Lauf.txt) der 40 Fälle mit je 64 Schritten. Raster und Kappe sind Schalter (1 aktiv). Flucht bezeichnet den ersten erfolgreichen Ausschlusstest, None einen fehlenden Treffer oder bei freiem Antrieb einen nicht angewandten Test. Ruhe verlangt nach dem letzten Schritt 14 verschwindende Zeitwerte und sechs verschwindende Befehle, damit bleibt das System ohne weitere Eingabe in Ruhe. Dezimalausgaben im Protokoll sind abgerundet.
