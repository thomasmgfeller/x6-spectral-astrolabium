# I1.27 · Zwei mögliche Empfänger und eine variable Ankunftszeit

## Entscheidung bei 2

Im offenen Modus L mit W=2049 und den festen Hilfsuhren aus I1.21 wird zuerst das Paar (x,v) aus I1.26 gelesen, dann lokal s=−1 oder +1 gewählt. Die Wahl ist ein freier Eingang. Aus den Daten allein folgt keine dynamische Auswahl des Zweigs. Die Eingabe vor der Wahl ist für beide Möglichkeiten identisch, doch A₃ liegt in N25 zwischen 0,2069 und 0,2227 und in N26 zwischen 0,1254 und 0,1414. Dies sind strenge Grenzen aus ref/ref/ref/ref/lokal20/Feste_Uhren.md. Jede gemeinsame Ausgabe für beide Zweige verfehlt mindestens einen um mehr als 0,03275. Ein Zweigbit reicht als zusätzliche Diskriminante. Es kann auch im Sollwert j₂ stecken, dessen zwei Wertebereiche disjunkt sind.

Der Empfänger braucht keine realisierte Zieluhr. Mit B=t₂=2+1/65536, S=2²¹ und dem von den alten Gleichungen zertifizierten A₃ gilt aus der Reaktionsgleichung bei 3

    Eingang = [16 t₃ − 9(t₃−1) + (t₃−B)]/8 = t₃+(9−B)/8
    t₃ = 19/6 + [A₃+1−19/6−(9−B)/8]/(S+1).

Das vorher feste Polynom H_s ersetzt A₃ für die Prognose. Das korrigierte 49-Bit-Wort plus s hält den Uhrenfehler unter 10⁻¹¹/(S+1) < 4,77·10⁻¹⁸. Auch die kleinere 44-Bit-Variante genügt allein für diese Zeitprognose. Die Näherung ist keine exakte stationäre Lösung. Für exaktes j₂ bleiben die idealisierten kontinuierlichen Eingaben erforderlich. Die Polynomkoeffizienten stammen aus beiden vollständigen Modellen. Ihre Herkunft ist kein lokales Wachstumsgesetz.

## Welches Ziel kann adressiert werden?

Der Gleichungsgenerator liefert in beiden Zweigen genau zwei Ziele mit der strikten Vergangenheit {0,1,2} und dem Eingangsvektor (16,−9,1), nämlich 3 und 15. Ein deterministisches Verfahren, das nur diese Vorgeschichte sieht und bei Umbenennungen die Ausgabe entsprechend vertauscht, kann keines der beiden exklusiv wählen. Auf diesem Präfix vertauscht ein Tausch die Kandidaten und lässt die Daten unverändert. Das ist keine Symmetrie der gesamten Ordnung. Wenn das Ziel bereits bei Anschluss sein Gewicht kennt, genügt hier das Prädikat „positives Gewicht“ (1/8 gegen 0). Das ist eine benannte Zusatzbedingung. Die lokale Bereitstellung dieses Unterscheidungsmerkmals und die Kosten eines Rundrufs sind offen. Der Zweig s allein löst dieses Adressproblem nicht.

## Wann kann ein weiterer Zeiger kopieren?

Für L=B−1, u=w₁, w=w₂ und b=w₃ (nominal je 1/8) kommt nach der offenen Strecke aus I1.26 die Energie wL an. T=t₃−t₂ ist die erst später realisierte Dauer. Ein autonomer Ersatz der Verbindung 23 mit freien kanonischen Endimpulsen bräuchte bT. Die Grenzen für Z=S(t₃−19/6) in N25 (−2,835 bis −2,818) und N26 (−2,917 bis −2,900) ergeben

    0,020829 < bT−wL < 0,020830.

Der Unterschied gilt in Modelleinheiten. Ohne Änderung weiterer Beiträge ist die passive Erfüllung der alten Reaktionen schon für jeden einzelnen Fall ausgeschlossen. Bei passiver Strecke 12 nach I1.25 käme sogar nur u an. Die beiden Lücken dürfen bei einer Gesamtbilanz nicht doppelt gezählt werden.

Wir testen deshalb eine bedingte Kopie mit unveränderlichem Profilparameter P=19/6−B−2,87/S. B in P steht für die feste Zahl, nicht für eine mitvariierte Uhr. P liegt zwischen den beiden Bändern und kennt weder s noch die tatsächliche Dauer. Nutze die zwei gleich gewichteten Achsenpaare aus I1.26 mit je halber Wirkung. Für jedes Paar schreibe y für den ankommenden Einheitszeiger, σ für eine bei 2 vorbereitete ruhende Achse mit Wert s und neuer positiver Masse. Der Ablesevektor sei

    G(y,σ) = ((3/5) · 2y/(1+|y|²), (4/5) · 2σ/(1+σ²)).

Es gilt |G|≤1, auf der Präparation |G|=1 sowie DGᵀG=0. Die ersten zwei Komponenten liefern nach Multiplikation mit 5/3 den alten Zeiger, die dritte das Vorzeichen. Beide Kopien dürfen dieselbe σ-Achse nutzen, weil die Kräfte darauf auf der Sollbahn einzeln verschwinden. Die Energie der Vorbereitung dieser Wahl ist nicht als aus X6 erzeugt anzusehen.

Übernimm §2–3 von ref/Uebergabe.md mit dreidimensionalem leeren Ziel, G statt g und Phasenargument (z−(1+L))/P. Die folgende Rechnung gibt Summen vor Halbierung an. Der laufende Takt behält u/2 und mechanischen Impuls u. Die alte Ringhöhe ist wL−u/2. Für neue Gesamtenergie E ist die neue Höhe C=E−u/2. Eine Eingangsreserve E−wL wird mit dem Ring zusammen umgeschaltet. Die Masse sei m=μ(2E−bP)P², μ=969969/2786752. Im offenen Fall E=bP, im passiven Fall E=wL. In beiden Fällen gelten 2E−bP>0 und C>0,4275(2E−bP) am Nennpunkt und in seiner Umgebung. Damit greifen die Positivitäts- und Kraftgrenzen aus I1.23 auch hier. Die glatten Abschneider wirken auf Normquadrate und G samt Ableitungen ist beschränkt.

Für q=fG sind die Rückkräfte auf y und σ wegen DGᵀG=0 null. Wie in I1.25 gleichen sich die beiden Taktkräfte aus. Die Potenziale sind bei der Umschaltung gleich hoch, es gibt keine äussere Schaltarbeit auf dieser Bahn. Der Detailwert auf dem Hub ist C−m(f′/P)²/2. Die alte Anzeige bleibt erhalten. Die offenen kanonischen Impulse verschwinden, der Takt läuft weiter. Bereits bei 31P/32 ist das Ziel abgelöst, also vor beiden Ankunftsbändern. Das zeigt eine bedingte Auslesbarkeit auf einer eingerichteten Verbindung. Es baut weder das Ziel noch den Wahlschalter selbst. Die Rechnungen testen das Profil algebraisch, keine unabhängige Integration der erweiterten Bewegung.

## Vergleich mit der vollen Wirkung

Für die vollständig durchlaufene Bahn gilt mit d=T−P und r=bP−E

    I_neu = −ET + (2E−bP)P/2
    ΔI = b d²/2 + r d
    (ΔJ₂,ΔJ₃) = (−bd−r, bd+r).

Alle anderen partiellen Uhrantworten dieses Unterschieds verschwinden. Im offenen Fall gilt (∂w,∂b)ΔI=(0,d²/2), im passiven (−Ld,d²/2+Pd). Die u-Ableitung verschwindet, ebenso die übrigen Gewichts-, Quell- und W-Ableitungen. Das Gesetz der Reserve wird mitvariiert. Die Differenzen addieren sich zu denen von 01 und 12. Für d=0 stimmen alle ersten Ableitungen bei offener Versorgung. Doch d ist in beiden Bändern ungleich null. Der Betrag des offenen Uhrfehlers liegt unter 3,1·10⁻⁹. Passiv bleibt exakt der oben angegebene Fehlbetrag. Die zweite Ableitung der Differenz nach t₃ ist b. Die Auswertung verwendet die ursprünglichen Lösungen als Prüfstellen und belegt keine neue stationäre Lösung. Auch ein aus Daten gesteuerter Profilparameter bräuchte eine eigene Rechnung für seine Verstellung und deren Rückwirkung.

Damit können die Prognose und der bedingte Transport getrennt beurteilt werden. Weder eine kostenfreie Adresswahl noch die passive Beibehaltung aller Reaktionen noch ein selbst erzeugter Zweig ist nachgewiesen. P3 HOLD.
