# CST-DUST · #259 · Interferenz bei fünf Elementen · «Klein»

Interne Festlegung vor der ersten vollständigen lokalen Berechnung von h1d4_mu1d4. Vorbekannt waren die Ergebnisse für n ≤ 4, die Kontrollrechnung ohne Materiephase bei n = 5 und ausgewählte Laufzeitstichproben. Keine externe Präregistrierung. Das Zeitprotokoll dient der lokalen Reihenfolge. Es ist kein beglaubigter Zeitstempel.

## Primäre Frage

Bei festem h = 1/4 bezeichnet V_n(g, μ) den quadrierten Betrag der normierten kohärenten Amplitude bei fester Zahl n neuer Elemente. Es gilt D_n(μ) = V_n(π/9, μ) − V_n(π/18, μ). Ohne Materiephase (μ = 0) gilt D₄ < 0 < D₅. Bei μ = 1/4 ist D₄ nach der Vorgängerstudie ebenfalls negativ. Die gerichtete Hypothese lautet, dass D₄(1/4) < 0 < D₅(1/4) gilt. Die Kontrolle ohne Materiephase muss die bereits bekannte Umkehr reproduzieren.

## Entscheidung

Für zwei Intervalle A und B verwende [A_unten − B_oben, A_oben − B_unten]. Nur strikt positives D₅ bei strikt negativem D₄ bestätigt die Richtung im Modell. Bei D₅ vollständig ≤ 0 und D₄ < 0 entfällt die Umkehr. Überlappt die Einordnung mehrere Fälle, bleibt sie offen. Fehler der Normierung, unvollständige Blöcke, gescheiterte Kontrollen oder unvereinbare Rechenwege blockieren das Urteil. Keine nachträgliche Änderung der Kopplungen, Gewichte oder Genauigkeit.

## Rechenvertrag

Das unveränderte Paket von Commit c21600d6f594dacd3a5e053fec39651ef408b33c legt h = μ = 1/4, 357 natürliche Uhrordnungen mit zusätzlichem Anfangsanker, 241’920 Punkte und vier Blöcke 0 bis 3 fest. Die Materiephase verwendet das vorgegebene Mischmass. Die Quadratur-, Rechen- und Gesamtgrenzen betragen 5·10⁻⁹, 4·10⁻⁹ und 10⁻⁸ je Amplitude. Keine freien Parameter. Zwei lokale Prüfungen folgen der Berechnung. Ein vollständiger Wiederholungslauf prüft die ganzzahligen Endpunkte und die Eingabeprüfsummen. Eine eigene numerische Implementierung verwendet direkte Transitivitätstests, eine geschlossene Formel für die Materiephase und Gauss-Jacobi-Quadratur. Für die numerische Gegenprobe dürfen die komplexen Werte die zertifizierten Radien um höchstens 10⁻¹⁰ überschreiten. Die Gegenprobe ersetzt keinen Intervallbeweis.

## Sekundäre Auswertung und Grenzen

Berichte die Werte bei g = 0, π/18, π/9, die Änderung gegenüber μ = 0 und die bedingten Restschranken für α = 1, 2. Diese Auswertungen entscheiden die primäre Hypothese nicht. Nur die lokale Studie wird durchgeführt. Keine Vergabe von Community-Kennungen, keine Buchung im externen Prüfregister. Externe Nachrechnung und anschliessende wissenschaftliche Prüfung bleiben erforderlich. Alle physikalischen Freigaben bleiben offen.
