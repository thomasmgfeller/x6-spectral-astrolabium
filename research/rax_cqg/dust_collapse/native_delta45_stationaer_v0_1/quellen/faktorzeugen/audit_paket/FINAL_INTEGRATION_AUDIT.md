# Abschlussaudit der Faktorzeugen-Integration

**PASS.** Der erste Integrationslauf wurde tatsächlich mit `run_stage.py`, Label `first_integration`, ausgeführt. Laufzeit: 0,175365 Sekunden; Exit 0; stderr leer. Alle 268 gepinnten Dateien, einschliesslich der 252 Quellen, blieben in Inhalt, Mitgliedschaft und Änderungszeiten unverändert. Das eigene Integrationssiegel liegt zeitlich vor dem Lauf; sein Erstsiegel liegt innerhalb des beobachteten Laufzeitfensters. Sämtliche darin gebundenen aktuellen Dateihashes stimmen.

Integriert sind zwei feste Faktorisierungen, zwei vollständige Produktbelege mit 64 Koeffizientenzellen und dieselben 32 wissenschaftlichen Fälle. Die vollständige Gegenrechnung stimmt in 192 Faktoraufzeichnungen, 352 Monomaufzeichnungen und 352 Variablenpotenzaufzeichnungen überein. Das sind 3.680 serialisierte Intervallfeld-Vorkommen und 7.360 Endpunktvorkommen, einschliesslich Wiederholungen; es sind keine zusätzlichen wissenschaftlichen Fälle.

Zeugenstatus und Gesamtrangstatus bleiben jeweils **32 OPEN**. Nur f4 = y4 − y5 enthält in allen 32 Fällen null. Die anderen fünf Faktoren sind in allen 32 Fällen nullfrei. Alle 32 neuen Endintervalle liegen echt und sogar mit beiden Grenzen strikt innerhalb der alten expandierten Intervalle.

Die nachträgliche Auslese der bereits gespeicherten Grenzen ergibt für neue Breite / alte Breite ungefähr **8,395396919 %** im Minimum (`N25_light_20`) und **32,882504498 %** im Maximum (`N25_heavy_20`). Die vollständigen exakten rationalen Quotienten und Fallnamen stehen im Integrationsregister und im maschinenlesbaren Audit. Diese Zahlen sind nachträgliche Datenbeschreibungen und keine zusätzlichen vorab vorhergesagten Versuchsergebnisse.

Die getrennte nachträgliche Theorieauswertung weist die neuen Intervalle als exakte Wertebereiche der vollständigen kartesischen Boxen aus. Die paarweise disjunkten linearen Faktorsupports erlauben die gemeinsame Realisierung der Faktorwerte. In allen 32 Boxen existiert daher ein Zeugen-Nullwert; **kein** solcher Nullwert wurde damit an der eingeschlossenen stationären Lösung bewiesen. Gesamtrang, physikalische Anfangspräparation und P3 bleiben in ihren bisherigen offenen Zuständen.

Der Integrator und dieser Abschlussaudit berechneten keine neue Faktorisierung und kein Polynom auf einer Zustandsbox. Sie prüften ausschliesslich gespeicherte Daten, Hashes, Ablaufrollen und Aussagen. P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.
