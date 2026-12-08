# Unabhängige analytische Gegenrechnung

Die bereits ausgeführte Agentenprüfung liegt hier reproduzierbar vor.
Sie bestätigt **84 vollständige Q/P-Karten, 12 vollständige QQ/PP-Datensätze
und zwei Gleichpunktkontrollen**. Dafür werden ausschließlich die beiden
gepinnten Ergebnisregister gelesen. Weder die Gateimplementierung im
Studienroot noch der Code des Geometrieaudits wird importiert.

## Eingaben und Methode

Der Prüfer liest
[Traeger_Ergebnisse.json](../audit_traeger/Traeger_Ergebnisse.json) und
[Kanonische_Traegerkontrolle.json](../Kanonische_Traegerkontrolle.json).
Ihre Dateigrößen und SHA-256-Werte sind im Prüfskript festgehalten und im
[Gegenregister](Gegenrechnung.json) unter **input_pins** ausgewiesen.
Damit bleibt der Gegencheck an genau die geprüften Register gebunden.

Mit \(F=-G\) folgt die vollständige Positionskarte bei aktiver Quelle und
aktivem Zeiger unmittelbar aus den unabhängigen A/G-Daten:

\[
Q_{\mathrm{Feld}}=F,\qquad
Q_{\mathrm{Feld},A}=G_{\cdot s},\qquad
Q_{D,\mathrm{Feld}}=F_{r\cdot},\qquad
Q_{D,A}=G_{rs}.
\]

Sender und Zeiger behalten ihre eigenen Einheitskoeffizienten. Bei
abgeschaltetem Sender entfällt die entsprechende Quellspalte; bei
abgekoppeltem Zeiger bleibt dessen Einheitszeile. Bei vertauschten Rollen
werden \(s,r\) vertauscht. Für Lesen vor Senden am Gleichpunkt \(s=r\)
entfällt ausschließlich der Quellterm der gespeicherten Zeigerzeile;
die übrige Feldentwicklung enthält weiterhin den gesendeten Puls.

Die vollständige Impulskarte wird unabhängig als

\[
P=Q^{-\mathsf T}
\]

durch rationale Gauß-Jordan-Elimination gewonnen. Beide Inversenidentitäten
und \(QP^{\mathsf T}=I\) werden geprüft. Die so rekonstruierten vollständigen
Karten werden über ihre gespeicherten Hashes und, in den zwölf An-Armen,
zusätzlich eintragsweise mit den Root-Daten verglichen.

Der deklarierte reine Produktzustand besitzt für Feldpaare
\(\operatorname{Var}(Q)=\operatorname{Var}(P)=1/2\) und für beide
Gerätepaare \(\operatorname{Var}(Q)=1,\operatorname{Var}(P)=1/4\).
Aus den unabhängigen Karten werden sämtliche QQ- und PP-Einträge neu
gebildet. Der Prüfer bestätigt

\[
(4\Sigma_{QQ})(4\Sigma_{PP})=4I,\qquad \Sigma_{QP}=0.
\]

Positive Anfangsgewichte und invertierbare Gramfaktoren begründen den vollen
Rang und die positive Definitheit. Numerische Eigenwertschätzungen werden
nicht verwendet.

## Bestätigte Ergebnisse

| Endtyp | Terminaler Ort | Gewinn | Zeigervarianz |
|---|---|---:|---:|
| N23 | v21 | −1 | 273703 |
| N25 | v24 | +8 | 19690931/2 |
| N26 | v25 | −18 | 32671745/2 |

Die Werte stimmen für beide alten Empfängeranschlüsse überein.
Am N23-Gleichpunkt ergibt Lesen vor Senden **Gewinn 0**. Die gespeicherte
Zeigerzeile stimmt dann mit Sender aus überein; die vollständigen Karten
werden damit nicht gleichgesetzt. Vertauschte Rollen am Gleichpunkt
ergeben weiterhin −1. Bei strikt zukünftigen Empfängern verschwinden die
vertauschten Antworten.

Für alle zwölf Empfängerfälle wird der bereits vorhandene Spätkontrolltest
analytisch nachgebildet: Ein rein skalarer Kontrollpunkt wird über der
inklusiven Empfängervergangenheit angehängt. Sein A/G-Operator wird aus den
Intervallzählungen neu gebildet. Die alten A/G-Blöcke bleiben erhalten,
und weder der spätere Quellpuls noch dessen zusätzliches Feldrauschen
erreicht den zuvor gespeicherten Zeiger. Damit wird keine positive native
Staubgeburt eingeführt.

| Unabhängig ausgeführte Prüfung | Anzahl |
|---|---:|
| Ursprüngliche freie Geometrien | 6 |
| Verschiedene geometrische Positionskoeffizienten | 4.602 |
| Positive Empfängerfälle | 12 |
| Analytische vollständige Karten | 84 |
| Davon sechs reguläre Arme je Empfänger | 72 |
| Davon echte Spätkontrollen | 12 |
| Vollständige QQ/PP-Abgleiche | 12 |
| Gleichpunktfälle mit Lesen-vor-Senden-Gewinn null | 2 |
| Strikt zukünftige Empfängerfälle | 10 |

Die Root-Zählungen von 198 Schaltungen und 96 Reihenfolgevergleichen werden
zusätzlich arithmetisch aus ihrem Aufbau bestätigt. Diese Gegenrechnung
wiederholt die vollständige Root-Schaltungssuite nicht.

## Ausführen und Aussagegrenze

Vom Studienroot:

    python -B audit_gegenrechnung/gegenrechnung_pruefen.py --check

Der Standardaufruf ohne Option ist ebenfalls read-only. Nur die ausdrücklich
gewählte Option **--write** erzeugt das deterministische Gegenregister in
diesem Auditordner neu. Es sind keine Zusatzbibliotheken oder Netzwerkzugriffe
erforderlich.

Das Register enthält die kompakten Felder **status**, **counts** und
**input_pins**, außerdem die analytisch bestätigten Statistiken sämtlicher
Arme und die Kovarianz-Zertifikate. Der Status lautet
**PASS_INDEPENDENT_ANALYTIC_REVIEW**.

Der Befund bestätigt den deklarierten kanonischen Zusatzapparat. Positive
Träger, terminale Auswahl und gleiche stationäre Materialvorgeschichte werden
nicht miteinander gleichgesetzt. Materieller Transfer bleibt
**NOT_DERIVED**, physische Klassifikation **NOT_ESTABLISHED**, P3 **HOLD**;
acht Pilotradien und 60 P3-Prüfpunkte bleiben **NOT_RUN**.
