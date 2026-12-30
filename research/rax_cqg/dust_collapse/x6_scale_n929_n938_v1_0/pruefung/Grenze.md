# N929 · Grenze des unmittelbaren Haltens

[Plan](Pruefplan.md) · [Prüfquelle](grenze.py) · [Äussere Grenzen](grenze.json) · [Ausgangsversuch #696](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d7e09d44b35f721ba1a1eeaa179205afba84990f/research/rax_cqg/dust_collapse/x6_scale_n919_n928_v1_0/pruefung/Wiederholung.md)

## Ein zulässiger Zustand reicht für den Ausschluss

Im freien Fall der Matrix 003120210 wählen wir die Kantenpositionen 3, 4 und 5 ab null. Die Endpunkte in getrennten Zeilen- und Spaltenindizes sind (1,0), (1,1), (1,1). Dies ist das Tripel mit Index 64 in lexikographischer Reihenfolge, Profil C1 mit einer gemeinsamen Ecke. Die positive Rampe an A hat V = 0,0199. Die beiden B-Körper starten bei (+ε,−ε) mit Geschwindigkeiten (+η,−η), wobei ε = 10⁻⁶ und η = 10⁻⁵. Beide direkten Kontakte haben γ = 0,002. Jeweils gleiche Folger- und Fehlerdaten für die beiden Ein- bzw. Ausschaltungen sind bei unabhängigen Toleranzen zulässig. Alle anderen Abweichungen dürfen null sein.

Vor dem ersten Kontakt gilt u₂ = 2η. Die Pulse sind auf dieser Bahn synchron. Während des Kontakts ergibt die Differenz der beiden Schlupfgleichungen mit Zeit t seit Pulsbeginn

    u₂(t) = 2η + (u₁ − 2η)(1 − exp(−2γt/m))/2.

Hier ist u₁ der Eintrittswert an A mit u₁ ≥ 0,0198. Somit bleibt u₂ auch nach der Ablösung bis T mindestens 2η. Die neuen N931-Folger berühren den Rotor vor T auf keiner Bahn, wie unten gezeigt. Bis T gilt daher derselbe Zeuge wie in N926. Die spätere Dämpfung aus jenem Versuch wird für diesen Beweis nicht benötigt.

Aus T ≥ 0,0098000194 folgt q₂(T) ≥ 2ε + 2ηT ≥ 2,196000388·10⁻⁶. Bei q₂′ = u₂ und durchgehend u₂ ≥ 0,0093 ist q₂(T+d) ≥ q₂(T)+0,0093 d. Bis zur Grenze 3,40925·10⁻⁶ verbleibt höchstens

    d ≤ (3,40925 − 2,196000388)·10⁻⁶ / 0,0093 ≤ 0,000130456947526882.

Nach 0,000132 würde die Überschreitung mindestens 1,4350388·10⁻⁸ betragen. Dieser Zustand widerlegt eine Garantie für **alle** Eingaben bei ununterbrochener Einhaltung beider Grenzen in denselben Koordinaten. Es handelt sich um eine obere Schranke auf dieser Bahn, keine scharfe gemeinsame Lebensdauer. Die Speicherung einer Geschwindigkeit bei erlaubter innerer Drift und die spätere Übergabe an einen anderen Körper bleiben möglich.

## N932 · Belastete Schnittstelle der beiden Vorstufenrechnungen

Der [Integralweg](messung.py) überdeckt über 160 Schritte mit Bernstein-Koeffizienten beliebige Zusatzmomente zwischen −2·10⁻⁵ und null bzw. −10⁻⁵ und null. Der [Taylorweg](vorstufe.py) prüft 16 Schritte mit einer glatten Hilfsbahn und einer durch die Intervall-Jacobimatrix kontrollierten Störung beider Vorzeichen bis zum selben Betrag. Beide enthalten die bewegte Vergleichsmitte, die getrennten Vergleichsarme und für jeden der sechs Messkörper pro Schritt bis zu 24·10⁻⁹ zusätzlichen Impuls auch für Teilzeiten. Das Modell der Kontakte bleibt unverändert. Die [Spaltenprüfung](spalten.py) und der [Graphdurchlauf](graph.py) bleiben auf denselben 220 Orten mit Schutz 118/36/2. Die neuen Folger wirken auf den Rotor, kein neuer Anschluss ändert die Spalten. Die alten Lastspitzen einschliesslich Kontaktzuschlag bleiben unter 22349. Innere Gewichte, Ordnung, Speicher und Sicherheitsgrenzen folgen aus denselben belasteten Hüllen.

Unter den Momentgrenzen folgt 9,94 < θ′ < 10,001. Sei |ψ″| ≤ ε für jeden Folger, v = η+Hε und p = ε+Hv. Dann gelten |ψ′| ≤ v und |ψ| ≤ p. Mit r = 0,05, κ = 10⁻⁴ ist die Gegenlast bei Marke M höchstens F(M) = κ(2ε+10,001H−M+rp). Die tatsächliche Beschleunigung ist höchstens rF(0,075) < ε. Vier frühe, fünf mittlere und zwei späte Folger am ersten Rotor ergeben höchstens

    4F(0,075)+5F(0,0978)+2F(0,099340) ≤ 1,124527·10⁻⁵.

Der zweite Rotor trägt höchstens 2F(0,075) ≤ 5,002412·10⁻⁶. Alle Gegenmomente sind nichtpositiv. Die strikten Verbesserungen schliessen einen ersten Austritt aus, auch nach T. Die Energie der beiden neuen Folger samt Federn bleibt zusammen unter 1,454·10⁻¹⁰. Bis zur oberen Schranke T₁ = 0,0098606841 ist der geometrische Abstand zur frühesten neuen Berührung mindestens 0,099340−2ε−rp−10,001T₁ > 0,00072124 rad. Der alte Beweis bis T gilt also zusätzlich durch Entkopplung.

[Abgleich](abgleich.py) und grenze.py verbinden 4620 Tripelpositionen, 296 zulässige Tripel und alle 45 W/Y/L-Intervalle der beiden Wege. Für jede Nullhülle mit Betrag N und jede gerichtete aktive Untergrenze S wird der Schwellenabstand nochmals direkt mit den [rationalen Normquadraten](norm.json) geprüft. Es gelten (N+ε)² < (199ε)² g² sowie S > ε und (S−ε)² > (201ε)² g². Die Ordnung von +100 gegenüber +50 gilt vor der Umformung. Die [Kontaktlösung](kontakt.py) und der [Dissipationsvergleich](vergleich.py) überdecken die 4440 Fälle bis B mit derselben gemeinsamen N923-Box. Dies schliesst Unterbruch, Vertauschung, die freien Fälle sowie 0, −50, +50 und +100 ein. Bei identischer Z-Vorgeschichte und identischen nachgelagerten Start- und Schaltparametern sind die nachgelagerten Gleichungen gleich. Ohne weitere Einspeisung ergeben sich dieselben Antworten. Die physische Impulsanzeige bleibt offen.

## N930 · Freier Lauf vor der nächsten Last

Nach den beiden Messpulsen an Y hat die A-Mitte einen Geschwindigkeitsbetrag höchstens 4. Die inneren Gegenkräfte lassen die Mitte unverändert und |u₁| bleibt bis zur Übergabe an B höchstens 0,025. Der viskose Kontakt bewegt jeden B-Körper monoton vom freien Startwert zum Mittelwert seines Anschlusses, auch bei Versatz. Bis zur nächsten Last sind deshalb Einzeltempo und Betrag der Mittengeschwindigkeit von B höchstens (4+0,025/2+η)/2 = 2,006255. Der Einzelort bleibt im Betrag unter 0,020064. Vor T berücksichtigt die Lagegrenze für B auch das frühere Einrücken und spätere Ablösen. Zum freien Ausgangsabstand 2(ε+ηH) kommen höchstens zwei Einzelwege mit Tempo 2,006255 während längster Pulsdauer plus Paarversatz plus Nachlauf hinzu. Dies ergibt weniger als 9,431·10⁻⁶.

Für den lokalen Speicherabstand entfällt die gemeinsame Rotorstartphase. Bei d = ε+rp+ℓ und ℓ = 5·10⁻⁸ ergibt sich selbst relativ zur späteren 0,098012-Marke einschliesslich beider Nachläufe

    (0,099340−0,098012−2d)/10,001 − 2ℓ ≥ 0,000132465742425757.

Bis zum Einrücken bleiben die Geschwindigkeiten unverändert. Die Relativlage ist im Betrag höchstens 2,866113·10⁻⁶ + 0,010110001(H−0,0098000194) < 4,887918·10⁻⁶. Bei unterbrochener Weitergabe gilt diese Grenze bis H. Für angeschlossenes C muss die Bewegung ab Einrücken einschliesslich Rückwirkung separat eingeschlossen werden.
