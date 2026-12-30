# N922 · Unabhängiger Vergleich über Weg und Dissipation

[Prüfplan](Pruefplan.md) · [Quelle](vergleich.py) · [Grenzen und Einzelfälle](vergleich.json)

Die Rechnung übernimmt als Schnittstelle die separat geprüften Hüllen bis zum Y-Pulsende aus N915 samt möglichem Zusatzmoment. Sie berechnet ab dieser **gesamten Box** die Ausgabe von A, die Schaltfenster und die Übergabe an B. Alle Vergleiche verwenden rationale Zahlen. Erst die Ausgabe rundet nach aussen. Reproduktion mit `python3 -IBS vergleich.py | cmp - vergleich.json`.

Für eine nichtnegative fallende Grösse y mit −y′ ≥ c y gilt auf jedem Teilstück der Länge h durch Integration y(links) ≥ (1+ch)y(rechts). Auf einer Strecke S ergibt das mit n gleich langen Teilen den oberen Faktor (1+cS/n)⁻ⁿ. Dieser Vergleich funktioniert über Weg oder Zeit und braucht keine geschlossene Lösung der Kontaktgleichung.

## Ausgang von A

Der Eingang bei Freigabe enthält beide freien Vorläufe, zwei Pulse mit Einzelgeschwindigkeit bis 4, den Versatz und die maximale UND-Verzögerung. Es gilt |q| ≤ 3,40925·10⁻⁶. In der Mitte fällt die Betragsgeschwindigkeit w pro zurückgelegtem Weg s mit Steigung −λ. Neutral reicht selbst der Weg 0,00096/398 nicht zur nächsten Rampe. Der Vergleich mit c=398 und n=4096 begrenzt w nach 0,0022 auf 0,000399985.

Aktiv bleibt 0,0093−402s selbst bis zum weitesten Eintritt positiv. Die rechte Obersumme mit 512 Stücken für den Kehrwert begrenzt die Zeit bis dahin auf 0,001692. Auf der richtigen Rampe bleibt w zwischen Eintrittswert und V. Bis w=0,017 oder zum früheren Austritt gilt w′ ≥ 2·995·(1−(0,017/0,0199)²). Oberhalb davon rechnen wir konservativ nochmals die ganze Breite von höchstens 7·10⁻⁶ mit 0,017. Die Rampenzeit bleibt unter 0,000444. Der Fehler |w−V| nimmt pro Weg mit dem Faktor 2F(w+V)/(wV²) ≥ 2·995/0,0201² ab. Schon für 3·10⁻⁶ und n=128 beträgt er höchstens 2,112·10⁻⁸. Somit liegt w bei der Trennung sicher zwischen 0,0198 und 0,0202. Die Einzelkräfte bleiben unter 3·10⁻⁷. Die umgesetzte Wärme ist höchstens die ursprüngliche Relativenergie plus die maximale Rampenarbeit.

Der Paarmittelwert bleibt wegen der Gegenkräfte im Bereich ±4. Jedes Mitglied hat bis zur Trennung Betrag höchstens 4+0,025/2 < 4,02. Beim Trennen ist die Potentialsteigung null. Der neutrale Zweig verliert seine zentrale Reibung. Beide Mitglieder laufen dann frei bis zu ihrem eigenen Kontakt. So darf man die Geschwindigkeiten **vor ihren jeweiligen Kontakten** als Werte bei der gemeinsamen Trennung behandeln, auch wenn der erste Anschluss bereits bremst, während der zweite noch frei ist.

## Gemeinsamer Rotor

Mit ε=10⁻⁶, η=10⁻⁵, r=0,05 und H=0,010 setzen wir für jeden Federfolger v=η+H·10⁻⁶ und p=ε+Hv als Betragsgrenzen. Beim Winkeltempo zwischen 9,94 und 10,001 bleibt jedes Gegenmoment für Marke M unter oder gleich 10⁻⁴(2ε+10,001H−M+rp). Nach Multiplikation mit r ist dies strikt weniger als die angesetzten 10⁻⁶ Beschleunigung. Vier alte und fünf neue Federn am ersten Rotor bleiben zusammen unter 1,112·10⁻⁵, zwei alte am zweiten unter 5,003·10⁻⁶. Damit sind beide angesetzten Lastbudgets 2·10⁻⁵ und 10⁻⁵ selbstkonsistent. Die Kompression steigt nach Kontaktbeginn streng. Die Energie pro neuer Feder mit Folger bleibt unter v²/2 plus dem Quadrat der Momentgrenze geteilt durch 2·10⁻⁴.

Der Schaltwinkel liegt bei M+10⁻⁷ mit Abweichung e=ε+rp+5·10⁻⁸. Für absolute Zeiten kommen der Rotorstartfehler ε und der Nachlauf ℓ bis 5·10⁻⁸ hinzu. Für zwei Marken desselben Rotors hebt sich der gemeinsame Startwinkel auf. Ihr Winkelabstand weicht um höchstens 2e vom Nennabstand ab. Für positive Mindestabstände teilen wir unten durch 10,001 und oben durch 9,94 und erweitern beidseitig um 5·10⁻⁸. Für gleich bezeichnete Marken gilt betragsmässig höchstens σ=2e/9,94+5·10⁻⁸.

* Früheste Trennung nach 0,0097788, späteste sichere A-Ausgabe bei 0,00755+5·10⁻⁸+0,0022=0,00975005.
* Von Trennung bis Einschalten mehr als 0,00001972. Von jedem Einschalten bis zu jedem Ausschalten zwischen 0,92890 und 1,47958 Millionsteln. Die exakten Grenzen heissen unten S und L.
* Versatz σ unter 0,27234 Millionsteln. Das spätere Ausschalten samt beliebiger anschliessender Wartezeit bis ℓₘₐₓ=5·10⁻⁸ definiert T in [0,0098000194 bis 0,0098606841]. Die Zeitangaben dienen ausschliesslich dem Nachweis.

## Lage und Geschwindigkeit zur selben Zeit T

Je Anschluss seien a und b die Geschwindigkeiten vor Kontakt und d(t) der signierte Schlupf. Dann gilt |a−b| ≤ D=4,02+η. Die endlichen Gegenkräfte erhalten den Mittelwert und bewirken −|d|′ ≥ c|d| bei c=2·0,002/m. Die Beträge bleiben in der anfänglichen Geschwindigkeitsgrenze. Aus S und n=64 folgt beim jeweiligen Ausschalten |d| ≤ R < 7,591·10⁻¹³. Die Geschwindigkeit von B weicht zu T höchstens R/2 von (a+b)/2 ab. Die Differenz der beiden B-Geschwindigkeiten liegt damit innerhalb η+R um die halbe orientierte A-Differenz.

Für die Lage zählen wir zunächst den freien Lauf beider B bis T. Ab dem Einschalten tᵢ kommt je Körper der zusätzliche Weg (aᵢ−bᵢ)(T−tᵢ)/2 abzüglich des Integrals von dᵢ/2 hinzu. Dieses Integral enthält auch das freie Stück nach dem eigenen Ausschalten. Während Kontakt begrenzt die integrierte Differentialungleichung das Integral von |dᵢ| durch D/c. Danach gilt die Restgrenze R für höchstens σ+ℓₘₐₓ. Bei der Differenz der beiden Hauptterme wird der gemeinsame Lauf mit der Differenz der Anfangsschlüpfe multipliziert. Nur für die ungleiche Dauer muss man den ganzen Schlupfbetrag ansetzen. Folglich gilt

    |q₂(T)| ≤ 2(ε+ηH) + Dσ/2 + (0,0202/2+η)(L+ℓₘₐₓ)
              + D/c + R(σ+ℓₘₐₓ) ≤ 2,863359021·10⁻⁶.

Die Geschwindigkeit ist dann neutral im Betrag höchstens 0,000210000001 oder aktiv in korrekter Richtung zwischen 0,009889999999 und 0,010110000001. Sämtliche Geschwindigkeitsreserven überschreiten 10⁻⁶. Die Einzelkraft ist höchstens 0,003D. Der Impuls je Körper ändert sich höchstens um mD/2. Die Abnahme der Relativenergie m d²/4 ist die Wärme mit Zuwachs unter 4,041·10⁻¹⁰ je Speicher. Auch bei spätestem Ausschalten bleiben die Einzelorte bis H im Betrag unter 0,041.

## Fälle und Eingriffe

Vier freie Einträge erzeugen alle nichtnegativen ganzzahligen 3×3-Matrizen mit Zeilen- und Spaltensummen drei. Unter `receiver.cases.routes` stehen die 55 Matrizen zeilenweise als Schlüssel und je 84 lexikographische Tripel der neun Kantenpositionen als Zeichenfolge. Kanten mit identischen Endpunkten behalten ihre eigenen Positionen. Ein Strich kennzeichnet einen ausgeschlossenen Anschluss an Zeile oder Spalte drei. Die Ziffer gibt die Anzahl der an allen drei Kanten beteiligten Ecken an. Das ergibt 16 Häufigkeitslisten und 232/48/16 Tripel mit 0/1/2 gemeinsamen Ecken.

Für alle 296 Fälle prüft das Programm die freie Vorgabe und β=0, −50, +50, +100 in drei Verdrahtungen. Dabei dienen die Klassencodes nur zur Zuordnung der geprüften A-Hüllen und der Sollrichtung im Test. Bei vertauschten A-Anschlüssen kehrt sich der Beitrag der A-Differenz um. Alle Fehlergrenzen gelten unverändert, auch bei festen individuellen γ und Schaltzeiten an B. Bei beiden γ=0 verbleiben nur der freie Lauf und |u₂| ≤ 2η. Alle übrigen Parameter und die Steuerung lassen sich in den drei Versuchen punktweise identisch halten. Die Federlast hängt von keiner Verdrahtung ab. Bei identischen Verläufen hinter Z und identischen lokalen Starts entstehen wegen der eindeutigen, stückweise bestimmten Bewegung identische Antworten. Die Übergabe setzt die im Plan benannten idealen Schalter voraus.
