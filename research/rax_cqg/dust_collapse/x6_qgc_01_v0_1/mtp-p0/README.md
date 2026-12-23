# X6-QGC-01 · MTP-P0 · Vom Polarisationsversuch zu zwei Pfaden

**23. Dezember 2026** · Interner Entwurf und Rechenprüfung. Hardware NOT_RUN, Integration NOT_READY, CHSH NOT_RUN, CST-DUST P3 HOLD. Keine Gerätesteuerung. Der Stand berechtigt weder zur Beschaffung noch zur Inbetriebnahme.

Der [Bericht](X6_QGC_01_MTP_P0.pdf) und die [interaktive Fassung](X6_QGC_01_MTP_P0.html) erklären die Entscheidung. Der Rechner auf Seite 5 arbeitet lokal und verwendet weder Netzwerk noch Messdaten.

1. Die bestehende Plattenfolge kann die Zielzustände und die gemischte Kontrolle in Polarisation nachstellen. Die H-Gegenprobe schliesst die Gleichsetzung mit der vollständigen Operation aus.
2. Für den räumlichen P0-Versuch zunächst FC_A+ wählen. Die Wege entstehen hinter derselben Faser. Ein bereits angekündigtes Photon ist im Idealmodell über |0⟩ am Eingang zu beschreiben. Eine kohärente Teilung und ein relativer Phasenausgleich erzeugen den vertraglichen Pluszustand. Dies ist eine zusätzliche Präparation. Die gewählte Einzelfaser kann keine ursprüngliche relative Phase von A+ und A− weitertragen.
3. Die Zweifaservariante bleibt als Vergleich erhalten. Dort entfällt der erste Koppler, falls Restpolarisation, Laufzeit, Phase und Verluste nachgewiesen sind. B+ liefert im Idealmodell die antipodische Präparation. Im Einzelfaserfall liefert B+ im gewählten Eingang Vakuum. Die Auswertungen sind getrennt.

## Offline-Prüfung

In einen leeren Ordner entpacken und im Ordner dieser Anleitung mit Python 3.12 ausführen. Die Kernprüfung benötigt nur die Standardbibliothek.

~~~sh
python3 -IBS verify.py
~~~

Der Prüfer vergleicht Bestand und SHA-256, startet die getrennten Programme, prüft Rechenausgaben und repliziert den HTML-Inhalt. Bei einem Fehler bricht er ab. Eine abweichende mathematische Laufzeitbibliothek kann Rundungen der letzten ausgegebenen Stellen verändern. PDF und Archivprotokolle sind über Hashwerte gebunden. Der PDF-Druck und die optionale 2D-Rechnung laufen nicht im Kernprüfer. Prüfsummen allein beweisen keine Vorregistrierung, Autorschaft oder Laborherkunft.

Mit einem lokalen, vertrauenswürdigen Projektstand kann zusätzlich der Vergleich mit den Originaldateien einschliesslich des originalen Zeitstempel- und Zählerpfads laufen. Dabei werden die referenzierten Arbeitsdateien verglichen. Die Umgebung muss separat bereitgestellt werden.

~~~sh
python3 -IBS verify.py --repo /pfad/zum/x6-spectral-astrolabium
~~~

Die optionale zweite spektrale Rechnung importiert die unveränderte Datei [model.py](original/model.py) mit NumPy 2.3.5 und SciPy 1.17.0. Sie verwendet die beiden Gitter 1201² und 1601². [Vergleich.txt](Vergleich.txt) enthält den Referenzlauf mit 30 Vergleichen, davon 15 verschiedene Parametersätze. Das Vorzeichen der Verzögerung ändert bei der symmetrischen Verteilung den Betrag nicht. Für Abweichungen zwischen den beiden Entstehungsrichtungen, frequenzabhängige Bauteile und Filterversatz müssen die tatsächlichen komplexen Spektren beider Teilwege neu eingesetzt werden.

~~~sh
python3 -IB spektrum.py --original
~~~

## Wo was geprüft wird

| Teil | Datei | Aussage |
|---|---|---|
| Optischer Bestand | [Anschluss](p0_lab/Anschluss.md) | 14 Quelldateien, Mechanik, zwei A-Ausgänge, zwei Spalten der Polarisationsoperation |
| Ideale Polarisationsoptik | [Achsen](p0_math/Achsen.md) | Exakte Rechnung im Kreisteilungskörper, ohne Umbau, mit HB in A, Gegenproben |
| Pfadmodul | [pfad.py](pfad.py) | Beide Pfadvarianten, 361 Winkel inklusive beider Randpunkte, drei Restphasen, alle logischen Achsen, Präparationsverwechslung und Fehlerszenarien |
| Laufzeit | [spektrum.py](spektrum.py) | Reduzierte Integration, Vergleich der Gitter, getrennte Phasenbudgets |
| Zeitmarken | [13er-Grenztest](p0_daq/README.md) | Rohzeitkorrektur, Fenster, 48 Grenzprüfungen, 21 Fehlerfälle und 400 gleiche Zählerframes |
| Übertragung | [15er-Profil](p0_bruecke/README.md) | Orthogonaler Partner als Kontrolle, 60 synthetische Vierfelderbilanzen und sechs Negativtests |
| Bevorzugter Anschluss | [einzelfaser.py](einzelfaser.py) | 15 Einstellungen mit leerem B+-Kontrollzweig im Einpaarfall. Sechs getrennte deterministische Datensätze bis zur Kontrastberechnung |
| Stichproben | [planung.py](planung.py) | Simultane Chernoff-Intervalle für zwölf marginale Klickanteile. Zusätzliche Prüfung einzelner Deckungswahrscheinlichkeiten mit exakten Binomialgewichten |
| Messvorbereitung | [Stellungen](Stellungen.csv) und [Messplan](Messplan.json) | Kennungen sind keine zeitliche Reihenfolge. 20 fehlende Angaben sind bewusst leer. Die Vorlage erteilt niemals eine Freigabe. |

Die Brücke prüft den Datentransport mit definierten Häufigkeiten. Die Einzelfaserregression rundet die Zielanteile für den Zeitstempeltest. Die Kurven folgen aus dem Modell, nicht aus einem zufälligen oder beobachteten Photonenzug. Unabhängige Gruppen haben hier getrennte Rechenwege geprüft. Eine externe experimentelle Replikation steht aus.

## Anforderungen vor dem realen Lauf

- Das [Laborprotokoll](original/LAB_PROTOCOL.md) und die [offene optische Abnahme](original/abnahme.json) bleiben massgeblich. Verantwortliche Personen müssen Betrieb, Sicherheit, mechanische Montage, Elektronik und Übertragung separat freigeben.
- Für die Mischung eine unabhängige, vorab festgelegte gleiche Verteilung zweier Gegenphasen verwenden. Die Auswahl darf nicht vom A-Ausgang abhängen. Abweichungen der beiden bedingten Präparationsraten separat ausweisen. Bei blockweiser Schaltung sind Drift und die tatsächliche Zahl unabhängiger Blöcke relevant.
- Für die zeitliche Kontrolle alle B-Partner vor der Selektion erfassen. Keine Löschung von Randfällen aus dem Roharchiv. Die 13er-Grenzregeln sind ein synthetischer Test. Über tragfähige Fenster und Ausschlüsse entscheidet ein getrennter Pilot. Das physische Ausführungsprofil muss wiederholte, randomisierte Blöcke mit eigener Segmentkennung statt einer festen Einmalfolge unterstützen. Diese Erfassungssteuerung ist offen.
- Für die sechs primären Stellungen der Kontraste sind die Einzelportanteile pro gültigem Partner massgeblich. Im Idealverlustmodell gilt für einen Signalanteil q im ausgewählten Eingang und konstante Effizienzen η₀, η₁ die Beziehung S = q[(η₀−η₁)+(η₀+η₁)⟨O⟩]/2. Eine Verschiebung der Effizienzen zwischen Teilmessungen kann jede Differenz verfälschen. Insbesondere bedeutet ein kleiner Wert von X ohne Effizienznachweis keine Äquivalenz. Für Modellabweichungen zusätzlich alle Zellen und Kontrollen prüfen.
- Die Schranke für drei W-Kontraste ist keine gemeinsame Abnahme sämtlicher Kriterien. Unter stationären unabhängigen Versuchen liefert Hoeffding für das halbe Differenzmittel zweier n-Stichproben im Bereich [−1,1] eine zweiseitige Fehlergrenze 2 exp(−n ε²). Die seltenen Treffer motivieren die getrennte Inversion binomialer Randwahrscheinlichkeiten. Das Verfahren, die Aufteilung der Fehlerwahrscheinlichkeit und die Mindestzahl unabhängiger Einheiten sind vor Kenntnis der Bestätigungsdaten festzulegen. Modell und Hardwarekalibrierung getrennt versionieren.
- P0 lässt sich mit einem klassischen Interferometer in den mittleren Intensitäten imitieren. Eine getrennte bedingte Antikorrelation prüft ein definiertes klassisches Gegenmodell. Eine vollständige Prozessprüfung braucht unter anderem unabhängig präparierte zusätzliche Eingänge. Für das Sechs-Zustände-Protokoll des Hauptprojekts fehlen hier der Nachweis aller Eingänge und die verlusttolerante Abnahme.

## Herkunft

[Referenzstand abf3249](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/abf32491189fb07e89c931d1f894222c098c6ca4) mit [Hauptbelegen](Quellen.json), [Optikbelegen](p0_lab/quellen/Quellen.json) und [Auslesebelegen](p0_daq/Quellen.json). Der in Achsen.md verlinkte frühere Stand enthält identische Photonik- und P0-Prüfdateien. Die Originale stehen unter den beiliegenden [Lizenzbedingungen](original/LICENSE_SCOPE.md) einschliesslich [LICENSE](original/LICENSE), [NOTICE](original/NOTICE) und [Projektvermerk](original/LICENSES.md). Neue Rechen- und Dokumentationsanteile dieses Entwurfs folgen für eine spätere Integration der Apache-2.0-Projektbasis.

[Quelle bei 405/810 nm](https://doi.org/10.1364/JOSAB.437808) und [beispielhafte Wegteilung nach einer Faser](https://pmc.ncbi.nlm.nih.gov/articles/PMC3826620/) dienen der methodischen Einordnung. Die Bandbreiten, Kristalllängen und Übertragungsdaten der fremden Laborversuche sind keine X6-Daten.
