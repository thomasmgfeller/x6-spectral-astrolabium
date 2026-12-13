# Unabhängige symbolische Sechsargument-Ableitung

Dieser interne Plan wird vor der ersten Auswertung gehasht. Er betrifft
zunächst ausschliesslich die zwei tatsächlichen G_q-Blöcke des veröffentlichten
Anschlussvertrags der gemischten Randkarte. Er legt keine numerischen
Parameter und keinen stationären Rangzeugen fest.

Die Rohquelle ist Stationaritaetsdaten.json.gz mit SHA-256
d81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f.
Die unveränderte vorherige unabhängige Implementierung liefert ausschliesslich
ihre allgemeinen Fraction-Polynomoperationen; ihr SHA-256 lautet
3632f4a8f4431fcdb1e30d19a6179db9d69bd349a8309ea8beecfe5f62c49f77.
Es werden keine neuen Hauptimplementierungen oder neuen Hauptergebnisse gelesen.

Die vollständige Wirkung wird aus allen ursprünglichen gewichteten Kanten
und dem Dichteterm aufgebaut. Die ursprünglichen Dichte-/Flussresiduen
werden getrennt aus der Inzidenz aufgebaut. Beide Definitionen werden exakt
gegeneinander geprüft. Der frühe Uhrkovektor wird mit Q_e/38 normiert.

Es gilt unverändert:

- q=(w7,w8,w9,w10,tau,W), in dieser Reihenfolge.
- a=(y0,y1,y2,y3,w0,w1,w2,w3,pbar0,pbar1,pbar2,pbar3) bleibt fest.
- u=(z,l), mit den ursprünglichen freien Uhren, danach freien Gewichten,
  anschliessend l=(y7,y8,y9,y10).
- Die Nullgewichte w15,w17,w20,w22 bleiben fest; ihre Uhren bleiben frei.
- tau und y7 bleiben verschiedene Argumentplätze.
- Die Residuenreihenfolge bleibt Dichte, Fluss, frühe Kovektorbedingungen.

Die Ableitung von G nach q wird mit eigener exakter Fraction-Polynomarithmetik
gebildet. Eine zweite Zusammensetzung differenziert jeden einzelnen
Kantenbeitrag nach den sechs Argumentplätzen und muss exakt übereinstimmen.
Ausgegeben werden vollständige kanonische Matrixrecords mit reduzierten
rationalen Koeffizienten, lexikographisch sortierten Monomen und sämtlichen
Zeilen-/Spaltenlabels.

Vor der ersten Einsicht in neue Hauptergebnisse werden Code und Register
gehasht. Zunächst werden Root ausschliesslich Schema und Hashwerte gemeldet.
Neue stationäre Intervallbewertungen, Rangzeugen, Parameterpunkte oder
Numerik sind in diesem ersten unabhängigen Schritt nicht enthalten.
Ein späterer Nachvollzug festgelegter Zeugen beginnt erst nach Bekanntgabe
des versiegelten Zeugenplans.
