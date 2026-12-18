# X6 · Anfangsreaktionen in N25 und N26

Interner mathematischer Nachweis vom 18. Dezember 2026. Autonomie 5, offene Variante A. **P3 bleibt auf HOLD.**

Bei identischen q = (Reihe, k, W, K, p) gibt es kein gemeinsames Tripel (J₀,J₁,J₂). Falls beide Ordnungen eine Lösung haben, übersteigt der Betrag der Differenz bei mindestens einer Komponente 0,00018962. Die Schranke gilt über den gesamten in Nachweis.md definierten Bereich. Für einen Referenzfall wird die Existenz beider Lösungen mit jeweils eigenen Tripeln separat geprüft.

## Lesen und nachrechnen

X6_Anfangsreaktionen.html öffnet sich offline im Browser. Nachweis.md enthält die Voraussetzungen und den Beweis, einschliesslich der analytischen Schritte, die beim Prüfen der Zeitgrenzen verwendet werden. Der computerunterstützte Nachweis umfasst diese Argumente und die nachgerechneten Ungleichungen. Er ist keine maschinelle Formalisierung sämtlicher Beweisschritte.

Das ZIP entpacken und im Ordner X6_Anfangsreaktionen mit Python 3.10 oder neuer ausführen. Getestet mit Python 3.12.16. Für diesen Lauf genügen die Standardbibliothek und die mitgelieferten Dateien.

    python3 -IBS verify.py

Das Prüfprogramm liest die Dateien lokal, berechnet die Zeitintervalle neu, prüft alle 1’408 Zertifikate und vergleicht die neu erzeugten Ergebnisse byteweise mit Grenzen.csv und Bilanz.json. Es kontrolliert beide Existenzbeispiele, die separaten Ganzzahlrechnungen und die eingelagerten Berichtsdaten. Der letzte Eintrag muss «PASS | Kein gemeinsames Tripel in Variante A. P3 bleibt auf HOLD.» lauten. Ohne Optimierung ausführen, da die Programme Assertions verwenden. Bei Fehlern endet die Prüfung mit einem Fehlercode.

Für die optionale Herkunftsprüfung kann das unten verlinkte Originalarchiv ausserhalb des entpackten Ordners liegen. Der Schalter --node testet zusätzlich mit Node.js die Programmlogik der HTML-Auswahl für jedes Intervall. Beide Optionen können auch getrennt verwendet werden.

    python3 -IBS verify.py --quelle ../X6_Autonomie_Schritt_5_Pruefpaket.zip --node

SHA256SUMS enthält die SHA-256-Werte aller übrigen gelieferten Dateien. Der Vergleich dient der Integritätsprüfung. Eine externe Signatur ist darin nicht enthalten. Zusätzliche Dateien bitte ausserhalb des entpackten Ordners ablegen.

## Was geprüft wird

- **modell.py, Modell.json, intervalle.py** rekonstruieren die Kanten, die statischen Modellannahmen und 2’816 Zeitquader mit nach aussen gerundeten Endpunkten. Die algebraischen Zwischenschritte stehen in Nachweis.md, Abschnitt 2. Für die vier nach oben offenen Ausgangszeiten speichern die Felder lediglich die zur unteren Abschätzung eingesetzten Basiswerte.
- **Zertifikate.json** enthält pro Intervall die Reihe g, den Index k, die beiden Grenzen W, die Zeitfelder t25 und t26 sowie die Vektoren y25, y26 und den positiven Multiplikator m. Die Zeitfelder und Multiplikatoren sind ganze Zahlen mit Nenner 10¹⁸. W und k sind unskaliert. Jedes W-Intervall schliesst seine beiden Endpunkte ein.
- **pruefung.py** verwendet Brüche und prüft die Vorzeichen jeder freien Gewichtsspalte, jeder Ausgangssteigung und des zusammengefassten festen Anteils. Grenzwerte werden erst bei der Ausgabe nach unten gerundet. Die Berechnung der Hauptschranke liest Anker.json nicht.
- **ecken.py** berechnet die affinen Schranken separat anhand derselben Zeitquader und Multiplikatoren. Dabei werden die Kanten neu aufgebaut und die Ecken disjunkter Variablenblöcke mit ganzen Zahlen ausgewertet. Bei gemeinsamen Vorgaben sind es 9’741’232 Blockecken. Der weitere Lauf mit --getrennt erlaubt getrennte p und K sowie getrennte W innerhalb derselben Zelle. Dieser schwächere Zusatztest untersucht eine andere Eingabeklasse.
- **anker.py** prüft die beiden in Anker.json gelieferten Referenzzentren durch lokale Kontraktion. Die Dezimalrechnung schlägt eine Testmatrix vor. Die Fehlerschranken werden als Brüche geprüft.
- **quelle.py** vergleicht bei Angabe des Originalarchivs die alten Prüfsummen und die drei übernommenen Dateien. Aus den alten Archiven wird kein Code ausgeführt.
- **anzeige.cjs** testet Auswahl, Format und Werte der interaktiven Tabelle in einem vereinfachten Dokumentmodell. Das ist keine grafische Layoutprüfung.

## Tabellen lesen

Die ersten vier Spalten von Grenzen.csv sind Reihe, k und die beiden unskalierten W-Grenzen. Ab Spalte fünf gilt der Nenner 10¹⁸. Zur verlustfreien Weiterverarbeitung grosse Zahlen als ganze Zahlen oder als Text lesen. Bilanz.json fasst diese Daten zusammen.

| Spalte | Bedeutung |
|---|---|
| y0, y1, y2 | Exakte Komponenten des jeweiligen Vektors ℓ |
| C_min | Untergrenze des festen Anteils |
| Norm_min | Untergrenze für die Maximumsnorm von ΔJ bei gemeinsamen Eingaben |
| D_min, Steigung_min | Untergrenzen für freie Gewichtsspalten und Ausgangssteigungen |
| Norm_bei_gleichem_d_getrennte_K_p | Untergrenze bei gleichem W und gleichem d, wenn K und die übrigen Impulsdaten verschieden sein dürfen |
| d_Differenz_min | Notwendige Untergrenze für d₂₅−d₂₆ bei hypothetisch gleichem J und gleichem W, wenn die Impulsdaten variieren dürfen |
| Betrag_m | Positiver Multiplikator in der Differenzidentität |

Die Schranken werden jeweils aus ungerundeten Werten berechnet. Für die Differenz der tatsächlichen Impulskombinationen ist die Grenze für d₂₅−d₂₆ mit ε = 10⁻¹¹ zu multiplizieren. Eine notwendige Bedingung beweist keine Existenz. Das kleinste Norm_min bezeichnet die schwächste der zertifizierten Schranken. Das tatsächliche Infimum über Lösungspaare ist unbekannt.

## Optionale erneute Suche

Die exakte Prüfung benötigt keinen Optimierer. Wer die Kandidatensuche wiederholen möchte, kann mit NumPy 2.3.5 und SciPy 1.17.0 aus diesem Ordner eine neue Vorschlagsdatei erzeugen. Je nach Plattform oder Löser können andere Vorschläge entstehen. Die Richtigkeit von Vorschlägen muss immer separat geprüft werden.

    python3 -B suche.py ../Vorschlag.json
    python3 -B -c "from pathlib import Path; from pruefung import calculate; print(calculate(Path('../Vorschlag.json'))['Bilanz.json'].decode())"

Die zweite Anweisung verlangt dieselbe Intervallaufteilung und mindestens die hier genannten Prüfgrenzen. Bei einer abweichenden Aufteilung oder zu kleinen Abständen bricht sie ab.

## Herkunft und Lizenz

- [Ausgangsmodell Autonomie 5, insbesondere § 2 und die beiden Existenzbeispiele](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/685c8fc21b2bd7860e4ca4f52e8fab20b35cbee3/research/rax_cqg/dust_collapse/p3_autonomie_ereignis_21_v0_1/Nachweis.md)
- [Originalarchiv Autonomie 5](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/685c8fc21b2bd7860e4ca4f52e8fab20b35cbee3/research/rax_cqg/dust_collapse/p3_autonomie_ereignis_21_v0_1/X6_Autonomie_Schritt_5_Pruefpaket.zip) mit SHA-256 `57f1d9012a455ae76d4f388b545ddce9df6380bbebcfa3face5ef60589c87ae0`
- Modell.json, intervalle.py und Zeugen.json (hier Anker.json) wurden unverändert übernommen. Die vollständigen alten Archive sind für den Standardlauf entbehrlich. Es gelten LICENSE und NOTICE.
