# X6-QGC · Was die bestehende Photonik tatsächlich liefert

**23. Dezember 2026 · Technische Aktenprüfung und lokaler Softwaretest · Hardware NOT_RUN**

**Empfehlung.** Den P0-Versuch als gesonderte Messung mit zwei Pfadausgängen spezifizieren. Den vierkanaligen CHSH-Versuch als unabhängige Quellenprüfung beibehalten. Die vorhandene Software liefert Bausteine für Protokollierung und Gerätezugriff. Ein vollständiger Rohdatenweg vom Zeitstempler bis zur Primärstatistik ist noch offen.

Grundlage ist der [Git-Stand dcb68de7474f44ef7260e22cba521fe3479a3314](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/dcb68de7474f44ef7260e22cba521fe3479a3314/experiments/photonic-two-qubit/). Dateipfade beziehen sich auf `experiments/photonic-two-qubit/`, sofern sie nicht mit `/` beginnen. Zahlen nach dem Pfad sind Zeilennummern. Seitenangaben zum **Plan** beziehen sich auf `optics/optikplan-v0.1/Optikplan_v0_1.pdf`. Aussagen über Geräte beziehen sich ausschliesslich auf den Projektbestand. Es gab keine Gerätekontakte, Lieferantenanfragen oder externe Messungen.

## IF01 · Quelle und Pfadkodierung

Die Quelle ist ein **Entwurf** für 405 nm Dauerstrich, 10 mm Typ-II-ppKTP, 810 nm je Tochterarm. Der Zielzustand ist
$$
|\Psi^-\rangle=(|H_A V_B\rangle-|V_A H_B\rangle)/\sqrt{2}.
$$
Signal bleibt A, Idler bleibt B. CW liefert im idealen Portmodell HV, CCW liefert VH. Gleiche Intensitätsspektren belegen weder die relative Phase noch Kohärenz. Ohne die tatsächlichen Pumpdaten, Kristallachsen, Phasen und Filterkurven folgt daraus kein erzeugter Zustand.

Belege in `README.md` 3–20, `optics/optikplan-v0.1/README.md` 15–25, `optics/optikplan-v0.2/README.md` 12–31, 81–97 und `optics/optikplan-v0.2/abnahme.json` 3–31. Die dort modellierten 121,1 Paare/s sind keine Messung. In diesem Szenario sinkt der rohe D/A-Kontrast bei 1 ps Restversatz von 0,977 auf 0,698. Ein elektronischer Koinzidenztest allein prüft diese optische Kohärenz nicht.

| Befund | Folgerung für den Aufbau |
|---|---|
| Gaussian v0.1 rechnet mit 35 optischen Bezugspunkten, 800 × 600 mm Planfläche, 75 mm Strahlhöhe, O04 mit 300 mm Brennweite und 137,4945 µm Pump-Taillenradius. D4σ = 0,600 mm, M² = 1,20 und ebene Wellenfront sind Annahmen. | Kein gemessener Radius der 810-nm-Pfade. P1-Kaustik, Unsicherheiten und reale Gläser eintragen. Siehe `optics/gaussian-layout-v0.1/README.md` 3–15, 23–47 und `ENTWURF.md` 5–11, 41–43. |
| Der frühere ACVM-Entwurf plant 120 / 120 / 169,71 mm. Aus den neueren Spiegelkoordinaten folgen 100 / 100 / 141,42 mm. | Vor einem gemeinsamen CAD-Stand eine Geometrie wählen. Siehe `/docs/acvm/sagnac-components-v0.1/README.md` 17–31 und `optics/gaussian-layout-v0.1/ENTWURF.md` 45–66. |
| Optikplan v0.2 verwendet 160/5 mm für die 4f-Abbildung. Der spätere Layoutentwurf verwirft deren unveränderte Lage, prüft 250/8 mm und lässt die 810-nm-Rechnung offen. Die zentrierten H01-Sockel unter O04/DM überlappen nominal um 2,788 mm. | Kopplung und mechanische Freiräume neu rechnen. Die Kippgrenze der 5-mm-Linse nicht übertragen. Siehe `optics/optikplan-v0.2/README.md` 44–59, `optics/gaussian-layout-v0.1/ENTWURF.md` 91–111 und `mechanics/halter-v0.1/README.md` 24–28. |

**Empfohlene Abgrenzung.** Für ein einzelnes Pfadqubit muss der Eingangszustand des gewählten Arms definiert sein. Wer B ungelesen verwirft, erhält beim idealen Singulett auf A die Dichtematrix I/2. Ein PBS allein erzeugt daraus keine reine Superposition. Bei bedingter Präparation über B dessen Messbasis, akzeptierte Resultate, gesonderten Zeitkanal und Auswahlregel vorab festlegen. Bei Erhalt beider Qubits benötigt die direkte Zweipfadkodierung je Arm zwei Moden. Die Zuordnung für H und V, die gemeinsame Ausgangspolarisation, relative Phase, Verlust, Übersprechen und Interferenz an beiden Ausgängen messen. Auch ein klassischer Lichttest kann die Transferfunktion prüfen, aber keinen Einzelphotonennachweis liefern. Die Pump-Bezugsebene P0 in `optics/pump-input-v0.1/README.md` 18–24 ist eine andere Bezeichnung als die QGC-Stufe P0.

## IF03 · Ausgänge und Detektion

Vier Excelitas SPCM-AQRH-14-FC und ein Swabian Time Tagger Ultra sind **vorgesehen**. Für einen vorhandenen, betriebsbereiten Satz fehlt der Nachweis. Die Arbeitsstückliste bevorzugt Leihe. Sie weist 0 verifizierte, 32 offene und 51 blockierte Positionen aus. Die Ultra-Familie ist benannt, die genaue Konfiguration und Lizenz sind offen. Seriennummer und Schwellen in der Treibervorlage sind leer.

Belege in `optics/rfq-bom-v0.1/README.md` 5, 21–34, `optics/rfq-bom-v0.1/BOM_und_RFQ_Daten.json` 1253–1268, 1364–1379, 1475–1490, 1586–1601, 1640–1654 und `laborbetrieb-v0.1/examples/swabian.template.json` 1–10.

| Messung | Vorab zu definieren |
|---|---|
| QGC-P0 mit zwei Ausgängen | Beide Portzählungen und Verluste getrennt berichten. Ein zusätzlicher Herald benötigt einen weiteren nachvollziehbaren Kanal. Zwei Ausgänge allein ergeben keine vier CHSH-Ergebnisse. |
| CHSH-Referenz | SDK 1, 2, 3, 4 entsprechen logisch 0, 1, 2, 3 für A+, A−, B+, B−. Feste Analysatorbasis, beide Ausgänge je Arm gleichzeitig. |
| Sechs simultane Moden | Sechs getrennte Messketten oder ein gleichwertig nachgewiesenes Verfahren. Genügend gleichzeitig lizenzierte Eingänge inklusive allfälliger Heralds separat verifizieren. Kanalplan, Schwellen, Zähler und Timing erweitern. Für sechs Kanäle gibt es 15 ungeordnete Zeitdifferenzen und 30 gerichtete Übersprechtests bei vollständiger Paarprüfung. |

Acht physische Eingänge laut `laborbetrieb-v0.1/README.md` 40–49 genügen als Nachweis der Softwareunterstützung nicht. `laborbetrieb-v0.1/drivers.py` 22–24, 197–218, 241–262 und `laborbetrieb-v0.1/labor_server.py` 44–64 setzen genau vier Messkanäle voraus. Ein Schwellenklick belegt keine Photonenzahlauflösung bei Mehrfachbelegung.

**Gerätefreigabe.** Der Referenzvertrag R00–R14 fordert Identität, Verlust-, Zeit- und Driftprüfung, SDK-Rücklesen, Fehlerfälle und unabhängige Prüfung. Der Kaskodenentwurf hat weder ein geroutetes PCB noch eine abgenommene APD-/Quench-Kette. Sein CML-Pfad ist vom TTL-Referenzpfad getrennt. Siehe `hardware/detection-qualification-v0.1/Referenzvertrag.json` 337–470, dort insbesondere R05–R10 und R14, `hardware/detection-qualification-v0.1/README.md` 3–11, 21–23, 37–39 und `hardware/pcb-cascode-v0.1/README.md` 3–11.

## IF04 · Drei unterschiedliche Datenformate

1. **Klickdatensatz laut Plan, S. 6.** Genau 24 Byte, unsigned, Little Endian, ohne Auffüllung. Python-Format `<QQBBHI`. Die Schicht beschreibt einen Klick, keine Koinzidenz.
2. **SGNCv007.** 244 Byte je Zählersnapshot, davon 48 Byte Kopf, 24 × 8 Byte Zähler und 4 Byte CRC32. Die Sequenz gehört zum Frame. Die vier synthetischen Frames umfassen 976 Byte. Die einzelnen Ankunftszeiten sind daraus nicht rückgewinnbar. Siehe `reference/sagnac_v0_7/docs/TRANSPORT.md` 3–44, 51–56 und `laborbetrieb-v0.1/vendor/frame_codec.py` 11–33.
3. **Native .ttbin-Dateien.** Das SDK schreibt je Segment eine oder mehrere Herstellerdateien. Das Speicherformat und die Länge je Tag dürfen nicht aus dem 24-Byte-Plan abgeleitet werden. R10 verlangt separat geprüftes Wiederlesen mit vollständiger Markerbilanz.

| Byte ab 0 | Format | Inhalt des Plans |
|---|---|---|
| 0–7 | uint64 | event_id, monoton im Gesamtstrom. Geräte- und Transportsequenz gesondert erhalten. |
| 8–15 | uint64 | timestamp_ps seit Laufstart. Rohtick und Skala erhalten, in JSON dezimal als Zeichenfolge. |
| 16 | uint8 | channel_id, im Referenzprofil 0–3 |
| 17 | uint8 | setting_id, 0–3 für 00, 01, 10, 11. Der Wert 255 kennzeichnet Übergang oder Kalibrierung. |
| 18–19 | uint16 | flags für Überlauf, Gerätefehler und Timingstatus. Der Plan nennt hier keine Bitnummern. |
| 20–23 | uint32 | Reserve, immer null |

**Empfehlung.** Das 24-Byte-Layout behalten und die Semantik pro Messprofil versionieren. Experiment, Kanalabbildung, Zuordnung der Einstellungen, Flagbelegung, Geräte-/Softwarestand, Nullpunkt, Skalen, Sequenzen, Intervalltabelle, Ausfälle und Kalibrierdaten als gehashte Begleitdaten zum Lauf sichern. Kein automatisches Erkennen nur nach Länge. Sechs Frames und 61 Klickdatensätze belegen jeweils 1 464 Byte. Neue Kanalnummern dürfen im alten CHSH-Profil nicht stillschweigend gültig werden.

**Datenbudget.** Die folgende Rechnung verwendet 100 000 Klicks/s je Kanal, 2 400 s netto und dezimale MB und GB. Zwei und sechs Kanäle sind Vergleichsszenarien. Die Pufferwerte gelten bei gleichmässigem Eingang für eine Auslesepause von 10 ms ohne Reserve.

| Kanäle | Klicks/s | MB/s | GB netto | Plätze / kB | Verhältnis zu 1 MBaud 8N1 |
|---:|---:|---:|---:|---:|---:|
| 2 | 200 000 | 4,8 | 11,52 | 2 000 / 48 | 48 |
| 4 | 400 000 | 9,6 | 23,04 | 4 000 / 96 | 96 |
| 6 | 600 000 | 14,4 | 34,56 | 6 000 / 144 | 144 |

8N1 benötigt zehn Leitungsbits pro Byte. Bei 1 MBaud bleiben maximal 0,1 MB/s. Ein Vierkanaltest mit 4 MHz Gesamtlast entspräche bei Vollausgabe im Klickformat 96 MB/s. Burstreserve, native Dateien, Kalibrierungen und Übergänge kommen gesondert hinzu. Siehe Plan, S. 5–6 und `optics/optikplan-v0.2/README.md` 75–77.

### Was die Software wiederverwenden kann

- **Vorhanden.** Profile, Kalibrierhash und Originaldatei, Planhash, Encoder-Rückmeldung, Segmentmetadaten, Zählerabgleich, Überlauffehler und Laufmanifest. Der Server setzt bei Abschluss weiterhin `physical_qualification=NOT_RUN`. Siehe `laborbetrieb-v0.1/labor_server.py` 119–125, 166–193, 249–253 und `laborbetrieb-v0.1/drivers.py` 97–119, 146–186, 188–276.
- **Übergangslücke.** Der Plan auf S. 6 und 8 verlangt einen RUN_START-Marker und laufende Erfassung auch bei Bewegung mit Kennung 255. Die Software positioniert zuerst, wartet und startet dann die Segmentaufzeichnung. Fehlende Klicks sind nicht rekonstruierbar. Kontinuierliche Aufzeichnung samt synchronen Markern implementieren oder ein eigenes Segmentprotokoll vorab definieren. Siehe `laborbetrieb-v0.1/README.md` 57–64 und `drivers.py` 224–244.
- **Frist und Speicher.** 30 s Antwortfrist je seriellem Befehl garantieren keine gemeinsame 30-s-Frist für die Positionierung beider Achsen. Die Laufreserve von 64 MiB im Server ersetzt nicht die Vorgabe des Plans von mindestens 64 GB vor Start und gemessenen über 15 MB/s. Siehe `laborbetrieb-v0.1/drivers.py` 84–119, `labor_server.py` 31, 146–147 und Plan, S. 6, 8. Den tatsächlichen Gesamtstrom unter Last prüfen.
- **Replay.** Das vorhandene Browser-Replay für Zählerframes verwendet eine eigene Hoeffding-Auswertung mit α = 0,0027. Es ist kein Primärtest nach OPTIK-CHSH-0.1. Ein unabhängiger, validierter Konverter samt vollständiger Rohdatenpaarung fehlt. Siehe `/docs/SAGNAC_INTEGRATION.md` 14–28, 73–87, 92–108 und `hardware/detection-qualification-v0.1/README.md` 37–39.

## CHSH · Entscheidungsregel der Quellenprüfung

Einem vorab fixierten Primärlauf entsprechen 20 Zyklen mit je vier Stellungen von 30 s. Je Stellung entstehen 600 s netto über alle Zyklen. Nach Positionierung kommen je Segment 2 s Einschwingen hinzu. Die Analyseachsen sind A = 0°, 45° und B = +22,5°, −22,5°. Winkel und Vorzeichen werden vorab festgelegt. Die Vorgaben stehen in `optics/optikplan-v0.1/protocol_v0_1.json` 6–66 und im Plan auf S. 8–11.

Je gültigem Intervall gilt nach fester lokaler Korrektur $t'_c=t_c-d_c$ die Bedingung $|t'_B-t'_A|\le1000$ ps. Das sind **2 ns Gesamtbreite**. Jede Zusammenhangskomponente mit genau einem A und einem B zählt einmal, unabhängig vom Ausgangsvorzeichen. An beiden Rändern 1 ns sperren. Keine Paare zwischen Segmenten. Mehrdeutige Komponenten getrennt zählen und höchstens 0,001 Anteil an den eindeutigen plus mehrdeutigen Komponenten je Einstellung zulassen. Die vier um ±50 bzw. ±100 ns verschobenen Fenster dienen der Diagnose. Keine Untergrundsubtraktion oder Effizienzkorrektur.

Für Einstellung $s$ mit $n_s=\sum_{a,b}N^s_{ab}$ gilt
$$
E_s=\frac{N^s_{++}+N^s_{--}-N^s_{+-}-N^s_{-+}}{n_s},
\qquad T=-E_{00}-E_{01}-E_{10}+E_{11}.
$$

Setze $k_s=N^s_{+-}+N^s_{-+}$ für 00, 01, 10 und $k_{11}=N^{11}_{++}+N^{11}_{--}$. Der einseitige Clopper-Pearson-Wert ist bei $k_s=0$ gleich null, sonst das 0,0025-Quantil der Betaverteilung mit Parametern $k_s,n_s-k_s+1$. Mit diesen vier Werten $\ell_s$ ergibt Bonferroni die gemeinsame Untergrenze $L_T=2\sum_s\ell_s-4$. Bei fehlenden Daten bleibt die Entscheidung gesperrt.

**Statistisches Kriterium.** Jede Einstellung benötigt mindestens 2 000 eindeutige Paare und es muss $L_T>2$ gelten. Verwendet wird die vorgegebene Orientierung, kein Betrag. Modellannahmen sind bedingt unabhängige, identisch verteilte Bernoulli-Paritäten je Einstellung bei gegebener Paarzahl, Stationarität und Fair Sampling einschliesslich Paarselektion. Der reine Zählprüfer `optics/optikplan-v0.1/chsh_check.py` 14–67 kann keine technische oder physische Freigabe erteilen.

| Tor | Vor dem Primärnachweis zu belegen, Plan S. 5–9 |
|---|---|
| G0 | Komponenten, Mechanik, Schutz und verantwortliche Laborfreigabe |
| G1 | Vier unabhängige Kanäle, Pegel und Last, eine Million Impulse je Kanal bei 1 MHz, danach 4 MHz gesamt, keine Verluste |
| G2 | 600 s Dunkelmessung nach Stabilisierung, obere einseitige 99-%-Poisson-Grenze je Kanal höchstens 150/s, Totzeit höchstens 50 ns, Nachpulse charakterisiert |
| G3 | Tick höchstens 100 ps, relativer Elektronikjitter höchstens 200 ps RMS, Restoffset höchstens 100 ps, optischer Paarpeak höchstens 1 ns FWHM |
| G4 | Räumliche und spektrale Überlappung und rohe Sichtbarkeit mindestens 0,90 sowohl in H/V als auch D/A, kalibrierte Achsen und Portlabels |
| G5 | Dunkel- und Blockierkontrollen, Zufallskoinzidenzen in verzögerten Fenstern höchstens 1 % des Zentralpeaks |
| G6 | Nur eine Sagnac-Pumprichtung für die Produktzustandskontrolle mit demselben 80-Segment-Plan anregen. Eine bestandene CHSH-Schwelle dort sperrt den Hauptlauf. |

Alle sieben Tore stehen auf `NOT_RUN` (`protocol_v0_1.json` 67–102). Zusätzlich fordert der Plan u. a. Prüfung der Drift, konstante Kalibrierung, null Überläufe und keine Sequenzlücken. Das Verfahren kann bei Erfüllung aller Bedingungen einen bedingten Laborbefund liefern. Es belegt weder eine schlupflochfreie Bell-Verletzung noch ein QPU-Gatter.

## Reproduzierte Softwareprüfungen

In temporären Kopien des genannten Git-Stands liefen **99 Python-Tests** (Detektion 47, Laborbetrieb 19, Optikplan v0.1 11, v0.2 7, Polarisation/Filter 15) und **13 Node-Tests** für Gaussian sowie die separate Prüfung der Worksheet-Dateien erfolgreich. Der Labortest nutzt virtuelle serielle Anschlüsse, SDK-Ersatz und einen lokalen HTTP-Test. Es wurden keine Instrumente angesprochen. Die synthetische Zähltabelle ergibt $T=2{,}8288$ und $L_T=2{,}7474337305888685$. Das Protokoll mit Programmnamen und Versionen steht in [Softwaretests.txt](Softwaretests.txt).

Die fünf Python-Suiten laufen in den jeweiligen Originalordnern mit `python3 -B -m unittest -v`. Die Optikpläne verwenden NumPy bzw. SciPy. Im Gaussian-Ordner laufen `node --test test_model.cjs` und `python3 -B test_assets.py`. Im Optikplan v0.1 reproduziert `python3 -B chsh_check.py counts_SYNTHETIC.csv --data-kind synthetic` die Zählung.

Der zusätzliche [Formatprüfer](formatcheck.py) benötigt nur die Python-Standardbibliothek. Der erste Aufruf ist unabhängig vom Projekt. Der zweite prüft zusätzlich die beiden synthetischen Frame-Dateien, Protokolle und Messpläne im angegebenen Repository.

~~~sh
python3 -IBS formatcheck.py
python3 -IBS formatcheck.py --repo /pfad/zum/x6-spectral-astrolabium
~~~

[Formatlauf.txt](Formatlauf.txt) zeigt das Ergebnis. Die strenge Prüfpolitik verlangt fortlaufende Test-IDs, sortierte Zeiten und Flags null. Das Profil DEMO-6 dient allein der Grenzprüfung. Es implementiert weder einen .ttbin-Konverter noch die physische Gerätequalifikation. Die Datenraten sind rechnerische Budgets.
