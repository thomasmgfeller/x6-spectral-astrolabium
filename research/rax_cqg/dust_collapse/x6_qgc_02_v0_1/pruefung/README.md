# X6-QGC-02 · Zwei Wege hinter einer Faser

23. Dezember 2026 · Entwurf v0.1 · Hardware und CHSH NOT_RUN · Integration NOT_READY · Fertigung und CST-DUST P3 HOLD.

[Bericht](X6_QGC_02.pdf) · [Offline-Rechner](X6_QGC_02.html) · [Stellprobe](X6_QGC_02_Stellprobe.pdf) · [Schnittstellenstand](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/b30d5e5109c87fe5e23d2bcc7ca832f6fcc5546f/research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/mtp-p0/)

Die gemeinsame Dreierfolge setzt die logische Operation mit einem festen Z-Rahmen um. Die Versetzer selbst sind aus den Endsignalen nicht identifizierbar. Die räumliche Diagnose ist daher ein eigener Test. Die Kombination aus Ort und Polarisation ist eine neue Realisierungshypothese. Sie reproduziert die registrierten MTP-P0-Wahrscheinlichkeiten unter idealen Bedingungen. Für eine Forderung nach zwei gleich polarisierten Ortsmoden wäre diese Umsetzung neu zu bewerten.

## Reproduzieren

In einen leeren Ordner entpacken. Im Ordner mit dieser Anleitung unter Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

Der Prüfer kontrolliert zuerst Bestand und SHA-256. Dann laufen zwei unabhängige optische Rechenwege, die Pilot- und Raumtests, eine alternative Zentrierung von BD2, die Verlustrechnung und die beiden Kontrastmodelle. Die Berichtsquelle erzeugt das HTML im Speicher. Referenzausgaben wurden mit Python 3.12.16 unter Linux geschrieben. Abweichende Rundungen in letzten Stellen können bei anderen mathematischen Laufzeitbibliotheken eine manuelle Abklärung erfordern. Die Schalter unterdrücken Umgebungsimporte und Cachedateien. Es sind weder externe Pakete noch Netz, Messplattform oder Gerätesteuerung erforderlich.

Optional vergleicht der folgende Aufruf 17 Dateien des mitgelieferten Eingabestandes mit einem vertrauenswürdigen lokalen Projektstand. Die Geometrieprüfung liest für ihre sieben Quellvergleiche teilweise dieselben Dateien. Sie verwendet die in [Vorgaben.json](q02_lab/Vorgaben.json) dokumentierte Auswahl.

~~~sh
python3 -IBS verify.py --repo /pfad/zum/x6-spectral-astrolabium
~~~

[Quellen.json](Quellen.json) nennt die Projektpfade und SHA-256. Originalunterlagen samt Lizenzinformationen liegen in [original](original/). Bestehende Statuswerte und ältere Hardwarevorschläge gelten im Kontext des jeweiligen Originals. Die übernommene Layoutgestaltung wurde für diese Untersuchung angepasst. Eine Prüfsumme belegt keine externe Replikation, zeitliche Vorregistrierung oder physische Durchführung.

## Lesepfade

- [Winkel.csv](Winkel.csv) führt 15 IDs aus MTP-P0 als 21 Zeilen. Die sechs Mischstellungen haben je zwei Vorzeichen. Die Einträge sind in Grad und auf nominale Achsen bezogen. Die Reihenfolge ist kein Ablaufplan. [Pruefplan.json](Pruefplan.json) ergänzt die weiterhin offenen Felder aus [Messplan.json](original/Messplan.json).
- [Versetzer.md](q02_math/Versetzer.md) beschreibt exakte Matrix- und Ortsprüfungen. [optik.py](optik.py) propagiert räumliche Felder separat mit komplexen Gleitkommazahlen. [Optik.txt](Optik.txt) enthält 6 498 Vergleiche, eine Weggegenprobe und Störtests. In der Maskentabelle steht das V-Bit zuerst. Für die drei gemeinsamen Platten werden je acht Phasen und drei Achsen an 64 Ecken geprüft. Bei ±0,1° und ±2π/100 rad Retardanzfehler erreicht die Abweichung der bedingten Wahrscheinlichkeit 0,9381 Prozentpunkte, das Seitenlicht 0,8868 %. Die Stichprobe begrenzt das kontinuierliche Fehlervolumen nicht.
- [Bauraum](q02_lab/README.md), [Lageplan](q02_lab/Geometrie.json) und [Aperturvergleich](Oeffnung.txt) unterscheiden Hüllmodell und optische Öffnung. Der zusätzliche Ort REF liegt bei (440, −58,5) mm. Die gestrichelten Kanten an BD2 zeigen eine mögliche Korrektur um 2 mm. Für die Stellprobe vier Seiten bei 100 % auf A4 drucken. Beide 100-mm-Strecken je Blatt kontrollieren. Blattpaare an den gemeinsamen Kreuzen ausrichten und nur die überstehenden Ränder entfernen. Keine Bohr- oder Fertigungszeichnung. Im Grundmodell sitzt das Zentrum von BD2 bei y = 4 mm, in der Variante bei 2 mm.
- [Phasenführung](q02_stabil/README.md) beschreibt die genaue Bedeutung der synthetischen 1 500 Blöcke und der 29 Stopptests. Die optische Isolation ist ungeprüft. Kein Gerätezugriff.
- [Budget.txt](Budget.txt) und [Kontrast.txt](Kontrast.txt) sind Szenarien. Für die Phasen- und Zählrechnung wurden keine Messdaten angepasst. Der vorgeschlagene Vorzeichentest verwendet für die zwei Richtungen jeweils 100 randomisierte Paare aus zwei 90-ms-Fenstern. Die Zuordnung vor jedem Paar müsste unabhängig und fair sein. Bei Zeitüberträgen, selektiven Ausfällen oder zustandsabhängiger Partnerwahl sind die Modellvoraussetzungen erneut zu prüfen.
- [Stueckliste.json](Stueckliste.json) enthält Katalogverweise und 19 Positionen für den Zusatz. Mengen in Sätzen sind Planungsgrössen. Drei Preiszeilen enthalten neun Kandidaten. Offene Preise bleiben unbekannt. Für die interaktiven Kostenfelder werden Dezimalbeträge je Stück oder Satz in einer einheitlichen Währung vorausgesetzt. Die Felder speichern keine Angebote. Keine Beschaffungsfreigabe.

## Überprüfung der Teststärke

u und v bezeichnen die Wahrscheinlichkeiten für die erwartete und die entgegengesetzte Einzelportkategorie pro Partner bei gespiegelten Extremstellungen. Bei festem n je Stellung ist die Zahl K aller Ereignisse mit Vorzeichen binomialverteilt mit 2n Versuchen und Erfolgswahrscheinlichkeit u+v. Bei unabhängigen Poisson-Zahlen mit Mittel n je Stellung ist K poissonverteilt mit Mittel 2n(u+v). Bedingt auf K zählt eine Binomialverteilung mit Parameter u/(u+v) die richtigen Vorzeichen. Über die Hälfte bedeutet Gewinn und genau die Hälfte Gleichstand. Die Zahl der Paare ohne Gleichstand ist wiederum binomialverteilt. Für jede solche Zahl m wird die kleinste Schwelle h mit 500 mal der Summe der Binomialkoeffizienten von h bis m höchstens 2 hoch m exakt bestimmt. Bei unerreichbarer Schwelle ist die Ablehnungswahrscheinlichkeit null. Die Tabelle zeigt gerundete Ergebnisse des Poisson-Modells. Die Untergrenze für beide Tests ist max(0, 2p−1) bei gleichem p. Die Summen werden gleitkommanumerisch ausgewertet. Für die Poisson-Abschneidung wird die Restmasse separat begrenzt.

## Bericht und Druck

Die beiden PDFs sind über das Manifest gebunden. Für einen Neudruck des Berichts im Browser die HTML-Datei verwenden, A4 mit Hintergrundgrafiken, keine Kopf- und Fusszeilen und keine zusätzlichen Seitenränder. Die HTML-Prüfung benötigt kein JavaScript. Die Rechner für Wegprobe, Verlust und Stückliste benötigen lokal aktiviertes JavaScript. Bei eingeschränkter Vorschau die Datei direkt im Browser öffnen. Für die optionale Neuausgabe der vierseitigen Stellprobe in einer Arbeitskopie dient das Skript lehrplan.py mit ReportLab 4.4.10. Das Standardprüfprogramm startet keinen Druck und schreibt keine Dokumente.
