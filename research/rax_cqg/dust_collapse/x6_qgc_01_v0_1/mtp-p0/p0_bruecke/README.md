# X6-QGC · MTP-P0 · Übertragungsprüfung für 15 Einstellungen

**Nur synthetische Softwareprüfung.** Geprüft wird, ob die aus analytischen Sollwerten gebildeten Testfolgen den Weg durch das binäre Klickformat und die Klassifikation rechnerisch unverändert überstehen. Die Photonenstatistik, die tatsächliche Präparation und der optische Aufbau werden dabei nicht getestet. Keine statistische Inferenz. Hardware NOT_RUN.

## Nachrechnung

In diesem Ordner mit Python 3.12 und Standardbibliothek ausführen. Der Nachbarordner [p0_daq](../p0_daq/) muss vorhanden sein.

```sh
python3 -IBS bruecke.py
```

[bruecke.py](bruecke.py) lädt den unveränderten [Decoder](../p0_daq/replay.py) in eine private Modulinstanz. Die SHA-256-Prüfsumme des Quelltextes ist im Skript festgehalten. Nach Abgleich des ursprünglichen Profils ergänzt die Instanz ausschliesslich die beiden Einstellungen, eine je Szenario getrennte synthetische Laufkennung und deren Plan mit eigener Profilkennung. Die drei Funktionen für Dekodierung, Zeitfenster und vollständige Laufprüfung bleiben unverändert. Es entsteht keine Binärdatei. [Lauf.txt](Lauf.txt) enthält die Sollprüfsummen der beiden flüchtigen Bytefolgen und den Teststatus.

## Profil

| IDs | Eingang | Logische Auslese | Phasen in Grad |
|---|---|---|---|
| 0–4 | Plus | Z | 0, 45, 90, 135, 180 |
| 5–9 | Mischung | Z | 0, 45, 90, 135, 180 |
| 10 | Plus | Y | 90 |
| 11 | Mischung | Y | 90 |
| 12 | Plus | Y | 270 |
| 13–14 | Plus | X | 90, 270 |

Die Indizes 0–12 stimmen mit dem 13er-Grenztest überein. X und Y bezeichnen die logischen Achsen nach der Transformation. Welche Messoptik diese Achsen realisiert, hängt von der verwendeten Kodierung ab. Die zusätzliche X-Auslese wird hier nur als Datensatztyp geprüft.

Für den logischen Pluszustand nach $H D_φ$ gilt $(⟨X⟩,⟨Y⟩,⟨Z⟩)=(0,-\sin φ,\cos φ)$. Die Mischung liefert alle drei Erwartungen null. Der Plusanteil eines Tests mit Messgrösse $O$ ist $(1+⟨O⟩)/2$. Im idealisierten Test treten 1’000 gültige B−-Fenster und separat 1’000 B+-Kontrollfenster je Einstellung auf. Für die B+-Kontrolle wird die orthogonale Präparation angenommen, bei der Mischung dieselbe gemischte Präparation. Diese Vorgabe modelliert keine experimentelle Verteilung der Partnerklicks.

Für jedes B−-Profil wird zuerst die ideale Anzahl am Port 0 zur nächsten ganzen Zahl gerundet. Port 1 erhält den Rest. Die beiden nichtganzzahligen Werte $500±250\sqrt{2}$ ergeben 854 und 146. Die Rundung wird über eine ganzzahlige Quadratwurzel und einen Vergleich mit der halben Stufe entschieden. B+ erhält die vertauschten idealen Anteile. Die Verlustkontrolle wendet auf die bereits gerundeten Sollzahlen deterministisch die Faktoren 1/5 an Port 0 und 4/5 an Port 1 an. Jede verbleibende Anzahl wird zur nächsten ganzen Zahl gerundet. Ein Gleichstand kann hier nicht auftreten. Ein fehlender Treffer bleibt als leeres Fenster im Nenner. Das Beispiel illustriert eine Verschiebung durch ungleiche Effizienz. Es setzt keine Geräteeigenschaften voraus.

## Was genau geprüft wird

Der Generator verteilt die Testfälle nach einer festen Folge und schreibt die Felder einzeln in den Arbeitsspeicher. Rohzeitmarken liegen auf dem **100-ps-Raster**. Die Felder speichern ganzzahlige Pikosekunden. Die ursprünglichen synthetischen Offsetwerte bleiben erhalten. Relativ zu einem gemeinsamen Testzeitpunkt liegen die vier Rohzeitmarken nominell bei 0, +100, −200 und +500 ps. Nach der einmaligen Korrektur betragen die vier Restabweichungen 0, −37, +41 und −3 ps. Der grösste hier relevante Signal-Partner-Abstand liegt innerhalb der geschlossenen ±1 000-ps-Grenzen. Es gibt keine Zufallsziehungen, Überlappungen, Signaldoppel oder Randereignisse in diesen beiden Übertragungsfolgen. Diese Grenzfälle prüft das separate 13er-Profil.

Die Kontrolle vergleicht alle Leer-, Einzel- und Doppelzählungen mit einer eigenständig hinterlegten Ganzzahltabelle und exakter Bruchrechnung. Beide Szenarien müssen am unveränderten 13er-Profil ohne Erweiterung scheitern, einmal an der zeitlichen Abdeckung des Rohdecoders und einmal an der Laufbindung des vollständigen Prüfers. Je ein absichtlich vertauschter Signalausgang mit intern konsistentem Manifest muss an der Kontrolle der analytischen Sollwerte scheitern. Das zeigt, weshalb eine korrekte Prüfsumme allein die Portzuordnung nicht belegt.

Der Test enthält keine übersetzten Hersteller-Rohdaten, keine verbindliche Messreihenfolge, keine nominelle Leistungsvorgabe und keine Stichprobenplanung für ein reales Experiment.
