# X6-QED · SW01–SW10 · Zwei Pauli-Kanäle im Quantum Switch

**SW10 · Abschluss am 31. Dezember 2026. Modell-PASS, keine Laborfreigabe.** Zwei unabhängige, je verschränkungsbrechende X/Y-Kanäle ergeben im geprüften Switch nach Korrektur den Identitätskanal. Das ist eine Reproduktion des bekannten Pauli-Beispiels. Das geordnete Optimum gilt für die in SW01 definierte Vergleichsklasse K. Die kohärente Kontrolle ist eine vorausgesetzte Ressource. Kein allgemeiner Vorteil über alle physikalischen Realisierungen.

| Schritt | Nachweis und Grenze |
|---|---|
| [SW01](Pruefplan.md) | Hypothese, Kontrollen und Entscheid vor der Auswertung fixiert. Frühere Vorhersagen bekannt |
| [SW02](SW02.md) | 8 Paar-Ausgang-Kombinationen, inklusive Nullgewichten. Beide korrigierten Teilkarten sind die halbe Identität |
| [SW03](SW03.md) | Unabhängige Rang-eins-Krausdarstellung, Choi-Test und fünf Negativkontrollen. Keine Hardware |
| [SW04](SW04.md) | Maximum 2/3 in K. Konstante Ersatzgeräte schliessen einen freien Quantenweg im Ersatztest aus, klassische Spuren möglich |
| [SW05](SW05.md) | PASS mit F=1 und Abstand 1/3 gegenüber K. Kein Prozesszeuge |
| [SW06](SW06.md) | Mittlere Grenze s(1+2v)>1 bestätigt. Optische Sichtbarkeit allein bestimmt v nicht |
| [SW07](SW07.md) | Zehn Modellfälle mit Verlusten. Ausbeute und bedingte Güte getrennt. Keine Geräteparameter geschätzt |
| [SW08](SW08.md) | OFFEN. Öffentlicher Sagnac-Entwurf und SGNCv007 belegen weder Router noch Versuchserfassung |
| [SW09](SW09.md) | Vier synthetische Serien nach [Blindplan](Blindplan.md). Selektionsangriff täuscht den Zahlentest. Kein Laborlauf |
| SW10 | Theorie weiterverwendbar. Aufbau und empirische Behauptungen bleiben gesperrt |

**Nächste Forschungsfrage.** Wie lässt sich jeder START vor der Erfassung unabhängig registrieren und seine Zuordnung zu beiden Ausgängen vor Kenntnis des Sollwerts unveränderlich nachweisen? Erst danach wäre ein realer Blindversuch sinnvoll. Kein weiterer Block gestartet. Teleportation, kausale Nichtseparierbarkeit, C0, CHSH und X6-SCALE sind eigenständige Fragen.

## Offline wiederholen

Im Studienordner oder im entpackten Paket mit Python ≥ 3.10 ohne Zusatzpakete `python3 -IBS verify.py` aufrufen. Die sieben Programme schreiben je eine gleichnamige JSON-Datei auf stdout. Die Prüfung rechnet die Daten neu und kontrolliert die SHA-256-Werte. Die Quellen unter reference im ZIP sind unveränderte öffentliche SGNCv007-Prüfabhängigkeiten aus db35a25 samt Lizenz und NOTICE. Im Repository werden die Originalpfade benutzt. SHA-256 bindet Dateiinhalt, keine Signatur. Die Commit-Kennungen stehen in [status.json](status.json).

[Studie](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw01_sw10_v1_0/index.html) · [PDF](X6_QED_SW01_SW10.pdf) · [Prüfpaket](X6_QED_SW01_SW10_Pruefpaket.zip) · [SHA-256](SHA256SUMS)

## Primärquellen

- Chiribella et al., [Indefinite causal order enables perfect quantum communication with zero capacity channels](https://arxiv.org/abs/1810.10457), Pauli-Beispiel.
- Kristjánsson et al., [Resource theories of communication](https://arxiv.org/abs/1910.08197), Rolle von Nebenkanälen.
- Hoeffding, [Probability Inequalities for Sums of Bounded Random Variables](https://doi.org/10.1080/01621459.1963.10500830), unabhängige beschränkte Variablen.
