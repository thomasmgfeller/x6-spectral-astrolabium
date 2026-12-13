# Wie gut misst ein blinder Leser die Fläche einer kollabierenden Staubschale?

**Gemeinsamer 4D-Kontrollversuch, 3. Dezember 2026.** In 96 unabhängigen simulierten Punktwolken wurden Schalenverfolgung, Radardicke und Winkelabdeckung am selben Ereignisbestand geprüft. Bei Vollsicht enthielten 96 von 96 Flächenintervallen die zurückgehaltene äusserste Materialfläche. Von 48 Versuchen mit höherer Zähldichte lagen 48 vollständig innerhalb ihres ±5-%-Flächenbands. Liegt die Maskenklasse falsch, kann selbst ein enges Intervall eine deutlich zu kleine Fläche liefern. [Messplan](plan.json) · [Ergebnisse](results.json) · [Einzellaufdaten](runs.jsonl)

## Was der Leser sieht

Vierzehn mitbewegte Stationen tragen geeichte Uhren. Jede hat einen inneren Reflektor und einen äusseren Materialfühler. Die Kontrollkörper sind rund und vom Zentrum bis zum Rand mit Materie gefüllt. Die Station liegt beim Versuch um einen wechselnden, verborgenen Anteil der Kragenbreite innerhalb des tatsächlichen Randes. Frühe und späte Meldungen verknüpfen die Materialkennung derselben Geräte. Der Leser fordert an beiden Enden die Folge „Materie, Materie, Vakuum“. Der Abstand vom Sender zum äusseren Fühler ist durch die Präparation auf höchstens eine lokale Kragenbreite beschränkt. Diese Unsicherheit geht vollständig in die obere Flächengrenze ein. Bei getrennten weiteren Staublagen wäre die Folgerung auf den äussersten Rand offen.

Im selben Messfenster verlangt der Leser eine Sendung, eine zugehörige sofortige Reflexion und den Empfang an derselben Uhr, unterstützt durch die kausalen Relationen der Geräteereignisse. Die Radardicke ergibt sich aus der halben Eigenumlaufzeit. Gezählt werden die eindeutigen Ereigniskennungen des inneren Kragens während des Fensters. Die Messstationen geben je einen Winkelbericht ab. Bestätigte Ausfälle haben hier eine bekannte Ursache und falsche Gerätetreffer sind im Generator ausgeschlossen. Vor dem Lesen wird die zulässige Maskenklasse vereinbart. Im eingeschränkten Protokoll sind Vollsicht und ein fehlender offener 90°-Keil beliebiger Orientierung zugelassen. Im offenen Protokoll ist die Form unbekannt.

Der Leser erhält die Gerätekennungen, die Material- und Zählmeldungen, die zwischen den Geräten beobachteten Relationen, Uhren und Kalibrierungen. Koordinaten, Sollfläche, tatsächliche Maske und Kontraktionsparameter verbleiben im Generator. Die Streifenzugehörigkeit und die Anordnung der Fühler sind simulierte Messkanäle. Eine selbständige Rekonstruktion dieser Kanäle aus einer nackten Ordnung ist offen. „Blind“ bezeichnet hier die Datentrennung beim Lesen. Code und Versuchsaufbau sind öffentlich. [Leser](reader.py) · [Grundlagen der Radarzeit](https://arxiv.org/abs/0708.0170)

## Wie die 4D-Historien entstehen

Im Messgebiet ist die vorgegebene Metrik $ds^2=a(\eta)^2(-d\eta^2+d\mathbf{x}^2)$ mit $a(\eta)=(1-b\eta)^2$. Der Innenraum kontrahiert. Die Materiegrenze wird als mitbewegte Kugel eingeprägt. Dieselbe Metrik wird im kleinen äusseren Messgebiet weiterverwendet. Ein dynamisch gekoppelter Einstein-Staub-Vakuum-Übergang ist damit nicht konstruiert. Das Messfenster läuft von $\eta=0$ bis $1/8$. Die beiden Stationsradien in mitbewegten Koordinaten sind 8 und 11, die jeweiligen Ratenparameter $3/256$ und $9/512$. Die unbekannte Randlage wird je Historie neu aus 13 Abständen zwischen 2/16 und 14/16 der mitbewegten Kragenbreite 1/64 gezogen. Die physische Referenz am Endschnitt ist $4\pi[a(1/8)\chi_{\rm Rand}]^2$. Die Fenster decken rund 0,29 % bzw. 0,44 % Radiusabnahme ab. Aus diesem Lauf folgt keine aufgelöste Messung dieser kleinen zeitlichen Differenz.

Der Generator streut einen Poisson-Prozess auf einem dreidimensionalen Kugelring und einem Zeitintervall. Er zieht den räumlichen Ort gleichverteilt im Koordinatenvolumen und akzeptiert die konforme Zeit mit Wahrscheinlichkeit $a^4$. Das ergibt die bekannte Zähldichte $\rho$ pro Eigen-Viervolumen. Dazu kommen 252 gezielt eingesetzte Geräteereignisse für zwei Anordnungen der 14 Stationen. Sie gehören zur selben Kausalordnung und sind von der Poisson-Zählung ausgeschlossen. Die zweite Anordnung liegt tiefer im Material und dient der Gegenprobe.

Alle zeitlich und räumlich verträglichen Paare im endlichen Messgebiet werden anhand der Lichtkegel bestimmt. Eine räumliche Suchstruktur verwirft nur Paare ausserhalb der maximal möglichen Lichtlaufweite. Auf jeder ersten Historie der vier Geometrie-Dichte-Kombinationen prüft eine zweite, direkte Durchmusterung die Vergangenheit und Zukunft aller 252 Geräteereignisse und 64 weiterer Streupunkte gegen alle Ereignisse. Die Referenzuhren sind exakt auf einem binären Taktgitter darstellbar. Die Auswertung umfasst 12 682 287 gestreute Ereignisse und 6 503 178 strikte geordnete Paare einschliesslich der Geräte. [Generator](generator.py)

## Fehlerbudget und Ergebnisse

Seien $D$ die gemessene Eigenzeit des Fensters, $d$ die halbe Radarlaufzeit, $h_*$ die Eigendicke am Fensterende und $\kappa=0{,}04$ die vorgegebene Obergrenze von $|d\log a/dT|$. Dann ist $d\,e^{-\kappa D}\le h_*\le d\,e^{\kappa D}$. Für den arealen Stationsradius $R_s$ am Endschnitt und die zeitliche Mittelung $s=\langle (a/a_*)^3\rangle_T$ gilt bei Vollsicht

$$
V_4=4\pi D\,s\,h_*\left[(R_s-h_*/2)^2+h_*^2/12\right],
\qquad e^{-3\kappa D}\le s\le e^{3\kappa D}.
$$

Ein zweiseitiges Garwood-Intervall für den erwarteten Zählwert schränkt $\rho V_4$ ein. Über alle zugelassenen Dicken und Driften ergibt sich ein Intervall für die Stationsfläche. Der Materialfühler erlaubt zusätzlich $R_s\le R_{\rm Rand}\le R_s+d\,e^{\kappa D}$. Das Flächenintervall enthält diese gesamte radiale Unsicherheit. Die 95 % betreffen die Überdeckung je Einzelmessung bei gültiger Präparation. Das strengere 5-%-Kriterium verlangt, dass das *ganze* Intervall innerhalb $[0{,}95A_*,1{,}05A_*]$ liegt. [Intervallrechnung](area.py) · [Garwood, Biometrika 28 (1936)](https://doi.org/10.1093/biomet/28.3-4.437)

| Stationsradius in mitbewegten Koordinaten | Zähldichte | Wahre Randfläche im Intervall | Ganzes Intervall im ±5-%-Band |
|---:|---:|---:|---:|
| 8 | 4 500 | 24/24 | 9/24 |
| 11 | 4 500 | 24/24 | 19/24 |
| 8 | 19 000 | 24/24 | 24/24 |
| 11 | 19 000 | 24/24 | 24/24 |

Für jede der 96 Historien wurden acht gepaarte Lesemeldungen erzeugt. Die Auswertungsroutine hat sämtliche 768 Meldungen verarbeitet, bevor sie die Sollflächen hinzufügte. Jedes Ergebnis zählt pro Zeile genau einmal je Historie. Die Zeilen teilen sich die Punktwolken.

| Eingriff am selben Ereignisbestand | Ergebnis in 96 Historien |
|---|---|
| Vollsicht, eingeschränktes Protokoll | 96 Flächenintervalle, 96 überdecken die Wahrheit, 76 erreichen das 5-%-Ziel |
| Fehlender 90°-Keil, eingeschränktes Protokoll | 96-mal unvollständige Abdeckung erkannt, 0 Flächenfreigaben |
| Vollsicht oder ein verdecktes 25-%-Breitenband, jeweils offenes Protokoll | Je 96-mal unbestimmt, 0 Flächenfreigaben |
| Fehlende Reflexionsmeldung | 96-mal Echo ungesichert |
| Vertauschte frühe Materialkennung | 96-mal Materialverfolgung verworfen |
| Zu tief liegende Station mit äusserem Fühler im Staub | 96-mal äusserer Rand ungesichert |
| Dasselbe verdeckte Band, fälschlich als Vollsicht-oder-Keil-Versuch angemeldet | 96 Flächenfreigaben, **0** überdecken die wahre Randfläche |

Das Band $1/32<z<17/32$ auf der Richtungs-Einheitskugel verdeckt exakt ein Viertel des Raumwinkels und verfehlt alle 14 registrierten Richtungen. Bei falscher Anmeldung lag selbst die höchste der 96 oberen Intervallgrenzen relativ zum jeweiligen Sollwert mindestens 19,4 % zu tief. Eine richtige Typangabe ist eine überprüfungsbedürftige Bedingung des Gerätemodells. Mehr Ereignisse derselben Art beseitigen diesen Fehler nicht. Die geometrische Garantie für den 90°-Keil ist im vorausgehenden Winkeltest bewiesen. [Geometrischer Nachweis](../collar_measurement/README.md)

## Nachrechnen und P3-Status

Im Verzeichnis dieser Datei, mit Python 3.12.16, NumPy 2.3.5 und SciPy 1.17.0, lässt sich sowohl eine archivierte Meldung als auch der ganze Versuch wiederholen. Der Leser für das komprimierte Beispiel gibt das Intervall [768,4278; 841,3279] aus. Die separat archivierte Sollfläche beträgt 800,7173. Dieses Intervall überdeckt den Sollwert und verfehlt knapp das strenge 5-%-Ziel.

```sh
python3 -B reader.py blind-example.json.gz
OPENBLAS_NUM_THREADS=1 python3 -B run.py --out /tmp/cst-joint-replay
cmp results.json /tmp/cst-joint-replay/results.json
cmp runs.jsonl /tmp/cst-joint-replay/runs.jsonl
```

Der Messplan hat die SHA-256-Summe `e4e94d3e29e8a94e5a13add91598cbcb1775387368f25014f87db1f8b7bce32d`. Pro Lauf sind Prüfsummen für die gesamte sortierte Ordnungsrelation und alle blind gelesenen Meldungen archiviert. Die 96 Vollsichtmessungen sind modellbedingte Kontrollen. Im N23-Archiv endet die einzige positive Fenstermarke 21 ohne Nachfolger. Der erneut ausgeführte materielle Oberflächenprüfer weist null neue gekoppelte 4D-Historien aus. Beide physischen Zielflächen fehlen. Die acht Pilotradien und 60 P3-Prüfpunkte stehen weiter auf **NOT_RUN**. [Physischer Oberflächenprüfer](../../material_current_surface_v0_1/README.md) · [N23-Flächenprüfung](../../p3_schritt_3_flaeche_der_stauboberflaeche_v0_1/README.md)
