# N161 und N164 · Was kostet eine Rückstellung?

[Programm](test.py) · [Ausgabe](Lauf.txt)

## N161 · Die Wirkung als vorgegebenes Potential eines Prüfgeräts

Unabhängige Alternative zur Verlängerung in N160. Eine einzelne Spitze e bei 13 mit Elternrängen i,j bleibt maximal. Die alten Uhren sind fest. In der Belegung von N154 ist g=4(i+j)−11 einer der Werte 37,41,45,49,53. Für t_e=13+x ist die Summe der Koeffizienten null und die gewichtete Abstandssumme −2. Daher gilt D(x)=D(0)−4x und

    w(x) = z(g−8x)/8192,    z=1062/137,
    L*(x) = 16−1024 w(x)²,    dL*/dx = b(g)−z² x/512,    b(g)=z²g/4096.

Ein Minimum gibt es dabei im Inneren mit w>0 nicht. Zur Unterscheidung zwischen statischem Ausgleich und zeitlicher Stabilität führen wir eine separate Laufzeit, eine Masse eins, instantane stationäre Gewichtsführung und das reduzierte L* als normiertes Potential ein. Alle vier sind Zusatzannahmen. Keine SI-Eichung. Eine vorgespannte Feder wirkt mit Gegenkraft −Kx+b(h). Der Halter trägt die entgegengesetzte Kraft und verrichtet bei festem Fusspunkt keine Arbeit. Auch die alten Randreaktionen ändern sich bei x, ihre Uhren bewegen sich nicht. Mit K=1+z²/512 ergibt sich

    V(x) = L*(x) + K(x−b(h)/K)²/2 = V(−B) + (x+B)²/2,    B=b(g)−b(h).

Allgemein muss die Steifigkeit grösser als z²/512 sein, damit die quadratische Krümmung positiv ist. Bei Gleichheit gibt es keine Rückstellsteifigkeit. h=g verwendet nur Elternränge und kompensiert die Last genau. Ein einziges fixes h=45 minimiert die grösste Verschiebung im betrachteten Bereich, weil 45 die Mitte zwischen 37 und 53 ist. Selbst nach vollständiger Dämpfung bleibt dann im schlechtesten Fall |x|=8z²/4096. Die Feder ist also wesentliche Zusatzstruktur.

## N164 · Zwei verlustfreie Tauschaktionen mit bezahltem Auslauf

Seien u=x+B und p der Impuls. Bis zum nächsten Kontakt gilt exakt (u,p) → (cu+sp,−su+cp), mit c und s als Kosinus und Sinus der Laufzeit. Bei zugelassener Marke tauschen wir den Impuls mit einem frischen, gleich schweren, ruhenden Träger. Er fliegt mit dem übernommenen Impuls v aus, danach gilt p=0. Die ganze Abbildung einschliesslich Auslauf ist umkehrbar, sofern die Tauschfolge feststeht. Die lokale Ruhe löscht die Störinformation nicht. Das ist ein idealisierter Stoss mit endlichem Impuls, keine Realisierung mit nachgewiesener endlicher Kontaktkraft.

Der Anfangsbestand ist V(x₀)+p₀²/2 plus Tank 2q mit q=1/256 in eigenen Geräteeinheiten. Enthalten sind der Koordinatenzustand, die Federvorspannung und die Störung. Jede benutzte Marke verschiebt q aus dem Tank in einen gesperrten Speicher. Das ist ein gesetzter Schaltpreis. Nach m Kontakten gilt in jedem Takt

    V(x) + p²/2 + Σ v²/2 + (2−m)q + mq = Anfangsbestand.

N143 liefert hier keine Zufuhr. Seine Paararbeit ist bereits ausgebucht. Die Quelle des präparierten Zustands, physische Herstellung der Träger, Ansteuerung, Wahl von h, Takt und Nachführung der Gewichte sind nicht hergeleitet. Für endliches Startguthaben und positive Nettokosten gibt es nur endlich viele Korrekturen ohne neue Zufuhr.

Bei u²+p² ≤ 1/64 bleibt |x| ≤ 1/8+8z²/4096 < 1/4 auch zwischen den Kontakten. Die Ordnung bleibt strikt, da alle Elternzeiten höchstens 12 betragen. Es gelten 0<w<1, |dL*/dx|<1, |Kx−b(h)|<6/5. Getestet werden alle nichttrivialen Rasterpunkte der Scheibe mit Schritt 1/64, fünf g, beide Einstellungen von h (bei 45 identisch), zwei Takteinstellungen und 0, 1 oder 2 Tauschaktionen zu Beginn. Vergleich jeweils bei identischem Start inklusive Tank. In den restlichen Takten bleibt die Feder aktiv.

Bei Viertelperioden (c=0,s=1) geben zwei Kontakte die Impulse −u₀,−p₀ aus. Einer allein lässt im schlechtesten Fall die volle Störenergie übrig. Nach zwei Kontakten beträgt der Restanteil für beliebigen festen Takt höchstens c², denn nur c(cu₀+sp₀) bleibt als Auslenkung. Gleichheit bei Start parallel (c,s). Für (3/5,4/5) sind das 9/25, ohne Kontakt immer eins. Nach Verbrauch beider Marken bleibt zwischen weiteren Eingriffen die dann vorhandene Oszillatorenergie erhalten. Der Versuch belegt endliche Stabilisierung im Zusatzgerät. Er erzeugt keine selbsttätige Geburt, keine dauerhafte Regeneration und keinen lokalen Quantendecoder.
