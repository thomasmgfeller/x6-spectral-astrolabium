# Nächster physikalischer Prüfvertrag · CST-DUST / Materiestrom v0.2

**Status: NOT_RUN. P3 HOLD.** Vor Beginn Quellen und Auswahlregeln extern bzw. per SHA-256 fixieren. Nicht nachträglich die Stationaritätsboxen verändern.

## 1. Physikalische Stromquelle auswählen
Eine explizite diskrete Staubwirkung `S_dust[C,T,J,ρ, ...]` (einschliesslich Definition der dynamischen Staubvariablen, Signatur, Randterme, Variation und Einheiten) oder eine unabhängig kalibrierte, lokale Bilanzgleichung wird benötigt. Der jetzt abgeleitete *Uhr-Verschiebungsstrom* `k_ij w_j(y_j-y_i)` ist **nicht** als physikalischer J_dust freigegeben. Physikalischer Massestrom auf Links erfordert eine eigene Kopplungs-/Projektionsregel. Die Entscheidung darf nicht aus der gewünschten Rangzahl rückwärts erfolgen.

## 2. Echte Kontrollreihen
Aus der Quelle auf mindestens einem Vakuum- und zwei unterschiedlichen positiv geladenen Materiezweigen exakt herleiten: `J_dust`, lokale Diskretbilanz, positiver Massenmarker, intrinsisch bestimmter materieller Schnitt und Schnittunabhängigkeit mit ausgeschlossenen Quellen-/Randtermen. Bei mehreren gleichwertigen Routingwegen Ambiguität markieren. Alle Auto- und Umetikettierungen prüfen. Nullstrom-Vakuum muss auch die relevanten physikalischen Zwangsgleichungen erfüllen.

## 3. Informations- und Fehlertest
Erst mit den tatsächlich konstruierten Stromobservablen `O_1,O_2`, vier physikalisch identifizierten Uhren und fixierten frühen Daten die 6×6-Jacobi-Matrix und die Fehlerverstärkung erneut berechnen. Der Rang-6-Nachweis für Modellgewichte `w5,w6` kann **nicht** ohne Nachweis `O_a=w_a` übernommen werden.

## 4. Kalibrierung und Freischaltung
Zwei Massen und mindestens zwei Dichten mit gehaltenem Test; unabhängige positive Massen-/Flächen-Daten `M_phys`, `A_phys`; Blindkalibrierung und passendes R_phys. Ohne diese Gates bleiben die acht Pilotradien und 60 P3-Punkte unberührt.

### Klare STOP-Regeln
Fehlt eine physikalische Stromquelle: `NOT_AVAILABLE`/`NOT_DERIVED`. Fehlt der materielle Schnitt: `A_phys=NOT_DERIVED`. Fehlt ein positiver, einheitlich kalibrierter Massenmarker: `M_phys=NOT_DERIVED`. Fehlt eine physikalische Auslese mit nachgewiesener Genauigkeit: `G4=HOLD`. Keine Singularitäts-, Bounce- oder globale Regularitätsaussage.
