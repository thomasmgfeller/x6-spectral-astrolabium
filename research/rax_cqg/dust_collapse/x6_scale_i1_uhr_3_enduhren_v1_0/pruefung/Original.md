# I1.19 · Informationsbedarf der ursprünglichen Paarregel

Die Referenz hat in N25 einen Endtyp mit direktem Elternteil 23 und in N26 den Typ mit Eltern 11, 13, 23 und 24. Zwei Kopien derselben Spalte mit gleichen Zeiten und je halbem Endgewicht ergeben dieselben Stammgleichungen. [original.py](original.py) kontrolliert über alle sechs Bereiche der Referenz mit den [ursprünglichen Kontraktionsboxen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/c8dcc67a088469c589d8a52f886a59b55f0779ad/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/Monotonie.md) die Enduhr unter 11. Bei mehreren identischen Spalten ist nur das gewichtete Mittel relevant. Hier dürfen beide Uhren gleich sein.

## Welche lokalen Angaben gibt es?

Die Vergangenheit von 3 ist genau {0,1,2}. Ihre Uhren und Gewichte stehen fest. Die Sollreaktionen j₀, j₁, j₂, die Schalterdaten und W enthalten bei festem D und s keine Information über den Parameter a. Die Quellen an 17, 20 und 22 liegen ausserhalb dieser Vergangenheit. Eine im Voraus übermittelte Präparation wird gesondert behandelt. Als einziges Wissen beim Empfänger gelten die ausdrücklich genannten Daten.

Für die sechs Lösungsfunktionen fₛ(D,a,W) = t₃ bei festem Modus benutzt der Prüfer die rationalen Ableitungsintervalle von [I1.18](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/c8dcc67a088469c589d8a52f886a59b55f0779ad/research/rax_cqg/dust_collapse/x6_scale_i1_wachstum_2_delta_v1_0/pruefung/eingaben.py). Auf dem ganzen Bereich gilt ∂fₛ/∂a > 0,0015. Bei gleichem D und W und a = ±1,5 · 10⁻⁹ liegen die beiden Zeiten deshalb um mehr als 4,5 · 10⁻¹² auseinander. Keine Funktion der lokalen Felder und Schalterdaten allein kann beide exakt treffen. Der ungünstigere Fehler übersteigt 2,25 · 10⁻¹². Für festes W und bekannten Modus genügt in L und B die zusätzliche Angabe a zur globalen Rekonstruktion. Der Schalter identifiziert D, und [I1.15](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/c8dcc67a088469c589d8a52f886a59b55f0779ad/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/Auswahl.md) liefert ein eindeutiges Verfahren auf den gewählten Ästen. Die weitere Angabe von W ist erforderlich, wenn sein Wert unabhängig variiert und nicht ablesbar ist.

## Modus U vor der freien Wahl bei 2

Hier liefert der Schalter bei gegebenem s feste Signale. W sei bekannt. Der Sender bei 0 kennt D und a und muss dieselbe Nachricht für beide möglichen s übermitteln. Für die Abbildung (D,a) ↦ (f₋,f₊) schreibe J mit Zeilen (pₛ,qₛ) für die Ableitungen nach D und a. Selbst bei unabhängiger Auswahl aller vier Einträge aus ihren Intervallen gilt

$$
-1{,}846\cdot10^{-11}<\det J<-1{,}767\cdot10^{-11}.
$$

Entlang der Strecke zwischen zwei Präparationen liegt auch jede gemittelte Ableitung im selben Intervall. Die gemittelte Matrix ist invertierbar. Nach dem Hauptsatz der Differentialrechnung unterscheiden sich deshalb die Uhrenpaare verschiedener Eingaben. Eine einzige stetige reelle Meldung nimmt auf dem Rand des Rechtecks an zwei gegenüberliegenden Stellen denselben Wert an. Denn die Differenz der Meldungen an einem Punkt und am Gegenpunkt wechselt bei einer halben Umrundung das Vorzeichen oder ist schon null. Beide Antworten können folglich nicht exakt rekonstruiert werden. Zwei übertragene reelle Zahlen genügen, indem man D und a selbst sendet. Die Aussage gilt für stetige Kodierung auf dem ganzen Rechteck und beide frei wählbaren Zweige. Es ist weder eine Zählung binärer Bits noch eine Untergrenze nach der Zweigwahl.

Seien R = 0,00125 und A = 1,5 · 10⁻⁹ die halben Seitenlängen. Der Abstand zweier gegenüberliegender Randpunkte in normierten Koordinaten ist zwei in der Maximumsnorm. Für den ungünstigsten Fehler E einer gemeinsamen Schätzung gilt

$$
 E\ge\frac{1}{\|(J\,\mathrm{diag}(R,A))^{-1}\|_\infty}
 =\frac{|\det J|}{\max\{(|q_-|+|q_+|)/R,(|p_-|+|p_+|)/A\}}.
$$

Hier ist J die gemittelte Matrix des betreffenden Paars. Die Inversenformel und die Intervallgrenzen ergeben für jede solche Meldung E > 4,49 · 10⁻¹⁴. Umgekehrt sendet man etwa r = D − 5363a. Bei gegebenem r wähle die Mitte des erlaubten a-Intervalls, setze D = r + 5363a und werte die ursprüngliche Modelllösung in der gewählten Stellung aus. Der Fehler ist höchstens A mal das Maximum von |qₛ + 5363 pₛ|, also kleiner als 4,71 · 10⁻¹⁴. Diese Hilfskonstruktion nutzt den globalen Löser. Sie ist keine kausale Ableitung seiner Gleichungen.

## Kontrollvergleich mit der Zusatzregel

In L bei D = 1941, a = 0 und W = 2049 liegen die ursprünglichen Z-Werte für N25 zwischen −2,817582835 und −2,817582834 und für N26 zwischen −2,898560608 und −2,898560607. Die neue Regel C ergibt −2,82 und −2,90. Die beiden Differenzen sind grösser als 10⁻⁴. Die Existenzkonstruktion mit drei Enden reproduziert dort also nicht den ursprünglichen Wert. [Prüfprotokoll](Lauf.txt).
