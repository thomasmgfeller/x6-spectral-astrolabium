# CST-DUST · Fünf Elemente · Konfiguration «Klein»

[Direkt in Google Colab öffnen](https://colab.research.google.com/github/thomasmgfeller/x6-spectral-astrolabium/blob/main/research/rax_cqg/dust_collapse/community_n5_v0_1/X6_N5_Klein_Replikation.ipynb) · [Anleitung für Prüfpersonen](REPLIKATION_KLEIN.md) · [Aufruf #259](https://github.com/thomasmgfeller/x6-spectral-astrolabium/issues/259)

[Studienübersicht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/community_n5_v0_1/) · [Interaktiver Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/community_n5_v0_1/X6_N5_Klein.html) · [Vollständiges Prüfpaket](X6_N5_Klein_Pruefpaket.zip) · [Colab-Nachrechnung](X6_N5_Klein_Colab.zip)

## Befund vom 12. Dezember 2026

Bei h = μ = ¼ wechselt die Rangfolge der Sichtbarkeit zwischen vier und fünf neuen Elementen. Gemessen am Wert für g = π/18 liegt die Sichtbarkeit für g = π/9 bei vier Elementen um rund 0,78319 Prozentpunkte tiefer und bei fünf um rund 0,15436 Prozentpunkte höher. Die Umkehr ist schon bei μ = 0 vorhanden. Die Materiephase vergrössert den positiven Abstand bei fünf Elementen auf das 2,506-Fache. Diese Aussage gilt im gewählten Referenzmodell für die beiden verglichenen Kopplungen.

**Die externe Nachrechnung steht aus.** Wir haben den lokalen Ergebniskandidaten auf einer zweiten Plattform selbst reproduziert. Die drei übrigen Konfigurationen sind offen. Die Folgerungen für die Restschranken bleiben vorläufig. P3 und die acht physikalischen Prüfungen bleiben auf HOLD.

## Nachweise und Herkunft

- [Vorab festgelegte Frage und Entscheidungsregel](Hypothese.md) · [Zeit der lokalen Festlegung](Festlegung_UTC.txt) · [Prüfliste vor dem Erstlauf](Vorab.sha256). Die Pfade in dieser Prüfliste beziehen sich auf den entpackten Ordner X6_N5_Klein. Die Festlegung vor dem Volltest erfolgte nach früheren Zeitstichproben.
- [Sichtbarkeit und Differenzen](Sichtbarkeit.csv) · [357 Ordnungen](Ordnungen.csv) · [exakte Auswertung](Analyse.json) · [Gesamtergebnis](Sammlung.json).
- [Eingangskontrollen](Kontrollen.json) · [numerischer Vergleich mit einer eigenen Gauss-Jacobi-Implementierung](Vergleich.json). Die Angabe zu nicht ausgeführten Produktionsintegralen im Kontrollprotokoll bezieht sich allein auf die Kontrollen.
- [Öffentliche Vorbereitung vom 7. November](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/c21600d6f594dacd3a5e053fec39651ef408b33c/research/rax_cqg/dust_collapse/community_n5_v0_1) · [damalige mathematische Herleitung](MATHEMATICS.md) · [unverändertes Quellarchiv](CST_DUST_N5_Community_v0_1.zip). Die Statusangaben in dieser Vorbereitung dokumentieren den Stand vor der Rechnung. Das lokale Paket enthält die Originalquellen, alle vier Ergebnisse, ihre Wiederholung sowie die Eingangsdaten der Viererreferenz. Der archivierte HTML-Bericht beschreibt den lokalen Versuch vor der Colab-Nachrechnung.
- [Prüfsummen der veröffentlichten Dateien](SHA256SUMS) · [Aufruf und Koordination](https://github.com/thomasmgfeller/x6-spectral-astrolabium/issues/259).

## Vergleich der beiden Umgebungen

| Lauf | CPU | Python | Messdauer der vier Abschnitte |
|---|---|---|---:|
| Lokale Erstberechnung mit Zusammenführung | AMD EPYC 9V74 | 3.12.16 | 40,045 s |
| Eigene Colab-Nachrechnung mit Zusammenführung | Intel Xeon, 2,20 GHz | 3.13.18 | 92,924 s |

Der Colab-Lauf einschliesslich Eingangskontrollen und Zeitstichprobe dauerte 130,219 s. Die Zeiten sind Einzelmessungen mit unterschiedlichen Aufgaben und enthalten keine Wartezeit für die Zuteilung. Colab war auf Standard-CPU ohne Abonnement oder verfügbare Recheneinheiten eingestellt. Das Notebook bindet kein Drive ein und versendet keine Ergebnisse.

Alle vier Abschnitte, die Kontrollausgabe und Sammlung.json stimmen überein. Der Browser stellte das ZIP nach dem Lauf nicht als direkten Download bereit. Wir haben die sichtbaren Laufzeitdaten in die übereinstimmenden Rechendaten eingesetzt und das Archiv deterministisch wiederhergestellt. Die in Colab angezeigten SHA-256-Werte für [Protokoll.json](Colab_Protokoll.json), Sammlung.json und das vollständige ZIP wurden abgeglichen. Die ZIP-Prüfsumme ist `c091d5697bf4a2bb32c86b94492802a5b43f98b69568b14e70d15ec74cd6e53c`. Die Übereinstimmung belegt die Datenkonsistenz. Eine unabhängige Beglaubigung der Laufzeit oder des Urhebers fehlt.

## Offline nachrechnen

Im entpackten Verzeichnis X6_N5_Klein unter Linux mit Python 3.12 ausführen. Die erste Prüfung verwendet die Python-Standardbibliothek. Der vollständige Lauf benötigt zusätzlich g++ mit C++17 und __int128, NumPy und SciPy.

~~~sh
python3 -B verify.py --check
python3 -B verify.py --full
~~~

Die Anleitung im Prüfpaket erklärt die getrennten Rechenwege. Für die Colab-Rückgabe die Prüfliste SHA256SUMS im jeweils eigenen entpackten Ordner verwenden. Jede unabhängige Rückgabe hat wegen der Laufzeitdaten ihre eigene ZIP-Prüfsumme. Das Notebook vergleicht die gemeinsamen Rechendaten.
