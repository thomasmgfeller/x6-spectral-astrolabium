# X6-QGC-01 · Prüfstand für Modell, Optik und Messvertrag

**23. Dezember 2026 · Interne Prüfung der Vorschläge ICD-001 und MTP-001 v0.1.** Der modulare Forschungsweg ist sinnvoll. Der Vorschlag taugt mit Änderungen für einen Prüfaufbau. Hardwarequalifikation, Bestätigungsmessung und eine physikalische Ableitung der X6-SCALE-Amplituden bleiben offen. P3 HOLD. Die neuen Spezifikationen sind ein Änderungsvorschlag, keine Projektfreigabe.

## Was wurde geprüft?

1. [Vertragsentwurf](vertrag/ICD-001.md) mit optischer Schnittstelle, Modellübersetzung, Mess- und Evidenzvertrag, Integrationstests und Freigabegrenzen. Fehlende Formelfelder im übermittelten Text wurden unter expliziten Annahmen rekonstruiert. [P0](vertrag/P0.json) und [Bindung von Modell und Ausführung](vertrag/Bindung.json) sind Maschinenbeispiele ohne Gerätesteuerung.
2. [Technischer Befund](technik/Technik.md) zu Optik, Quelle, Mechanik, Detektoren, CHSH und Datenformat. [Testprotokoll der vorhandenen Software](technik/Softwaretests.txt) aus dem angegebenen Projektstand. Die externen Projekttests werden durch das kompakte Paket nicht nochmals gestartet.
3. [Optische Gegenproben](optik/Optik.md) zur Zustandspräparation, Identifizierbarkeit, Messung in einer weiteren Basis und bedingten Zählung. Die fünf Kurvenwerte genügen nicht zur Prozessabnahme.
4. [Ordnung und Zählung](ordnung/Ordnung.md) zu beiden I1.18-Ordnungen mit Endteilung. Wortzahl, natürliche Beschriftungen und ein Wachstumsgesetz sind getrennte Grössen.
5. [Modellabbildung](modell/Abbildung.md) für einen eigens ausgewählten archivierten Randausleseversuch. Enthält Herleitung, exakte Mindestausgangszahlen, Unvereinbarkeit einer gemeinsamen Feinauslese und tomografische Gegenproben. Die drei Wege repräsentieren Klassen am frühen Schnitt. Das ist keine Herleitung der I1.18-Amplituden. [Soll](modell/Soll.json), [48 Analysatoren](modell/Netze.json) und [12 Zahlauslesen](modell/Zahlnetze.json) sind ideale Rechenobjekte.
6. [Interaktive Ansicht](X6_QGC_Pruefung.html) funktioniert mit lokalem JavaScript. Die Bedienelemente zeigen theoretische Werte. Die Logik wurde per Node mit simulierten Bedienelementen getestet. Die optische Darstellung im Browser wurde nicht geprüft.

## Offline wiederholen

Das Archiv in einen neuen Ordner entpacken und im Verzeichnis mit dieser README ausführen. Referenzumgebung ist CPython 3.12 unter Linux. Der Hauptlauf benötigt nur die Standardbibliothek und ein beschreibbares temporäres Verzeichnis. Keine Netzwerk- oder Gerätezugriffe.

```sh
python3 -IBS verify.py
```

Der Prüfer kontrolliert Bestand und SHA-256, berechnet die Sollwerte zunächst ohne Archivresultate, erzeugt die Zerlegungen neu, prüft die archivierten Gatter, führt Gegenproben aus und vergleicht die Ausgabe mit [Lauf.txt](Lauf.txt). Die Zeilen zur Zahlauslese erscheinen zweimal für Neuberechnung und gespeicherte Netze. Der Vergleich mit bekannten Originalfällen ist ein Reproduktionstest. Es gab keine verdeckten Messdaten. Der Originalplan und unsere bisherige Kenntnis des Modells waren verfügbar.

Zwei zusätzliche Gegenprüfungen verwenden NumPy bzw. Node.js. Getestet mit NumPy 2.3.5 und Node.js 24.24.0. Letzte Rundungsstellen des [numerischen Protokolls](review/Numerik.txt) sind maschinenabhängig.

```sh
python3 -IB review/netze_numpy.py
node review/ansicht.cjs
```

Mit einer lokalen Kopie des Quellprojekts prüft optional `python3 -IBS technik/formatcheck.py --repo PFAD` zusätzlich das ursprüngliche Formatbeispiel. Der SHA-256-Wert des ZIP steht im separaten Bericht. Prüfsummen belegen Integrität relativ zu einem bekannten Stand. Sie bezeugen weder Erstellungszeit noch eine Vorregistrierung.

## Projektgrundlage

[Fixierter Stand dcb68de](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/dcb68de7474f44ef7260e22cba521fe3479a3314) mit [Quellenverzeichnis und SHA-256](Quellen.json). Die sechs unveränderten Dateien aus der Randauslese in [original](modell/original/) enthalten die [Lizenz](modell/original/LICENSE) und den [Hinweis](modell/original/NOTICE) des Projekts.

- [RAX-CQG §§4–5](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/dcb68de7474f44ef7260e22cba521fe3479a3314/docs/research/rax/cqg-v0.1/ARCHITECTURE.md) beschreibt den Rahmen der Amplituden und des Dekohärenzfunktionals. Die konkrete Wahl für diesen Test folgt aus [DERIVATION.md](modell/original/DERIVATION.md) und [plan.json](modell/original/plan.json).
- [I1.18](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/dcb68de7474f44ef7260e22cba521fe3479a3314/research/rax_cqg/dust_collapse/x6_scale_i1_wachstum_2_delta_v1_0/pruefung) liefert die beiden Ordnungen für den getrennten Zähltest. S1 und S2 dienen zur Abgrenzung der stationären Daten.
- [Photonik](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/dcb68de7474f44ef7260e22cba521fe3479a3314/experiments/photonic-two-qubit) liefert Entwürfe und Testvorgaben. Die Fundstellen stehen im technischen Befund.

## Externe Grundlagen und Geltungsbereich

- Rideout und Sorkin, [A Classical Sequential Growth Dynamics for Causal Sets](https://arxiv.org/abs/gr-qc/9904062), Gleichung 18 und Fussnote 13 zur Multiplizität in der klassischen Dynamik.
- Dowker, Johnston und Sorkin, [Hilbert Spaces from Path Integrals](https://arxiv.org/abs/1002.0589), zum Zusammenhang zwischen Ereignissen, Dekohärenzfunktional und Hilbertraum.
- Pellonpää, [On coexistence and joint measurability of rank-1 quantum observables](https://arxiv.org/abs/1308.3154), zur minimalen Naimark-Erweiterung. Der Rangbeweis und die konkreten Portzahlen für den hier gewählten Versuch stehen in der Modellabbildung.
- Clements et al., [An Optimal Design for Universal Multiport Interferometers](https://arxiv.org/abs/1603.08788), zur Synthese interferometrischer Netze. Unsere Zerlegung verwendet benachbarte Zweimodenrotationen, ohne einen optimierten Chip zu beanspruchen.
- Moyano-Fernández und García-Escartín, [Linear optics only allows every possible quantum operation for one photon or one port](https://arxiv.org/abs/1508.04342), zu den Grenzen im Mehrphotonensektor.
- Grangier, Roger und Aspect, [Experiment zur Antikorrelation und Interferenz](https://doi.org/10.1209/0295-5075/1/4/004), zu den verschiedenen experimentellen Aussagen. Bowdrey et al., [Fidelity of Single Qubit Maps](https://arxiv.org/abs/quant-ph/0201106), zu sechs Testzuständen.

Diese Literatur betrifft die verwendeten Methoden. Die X6-Zahlen und Vorschläge sind Ergebnisse dieser internen Rechnung. Es gab keine unabhängige externe Replikation.
