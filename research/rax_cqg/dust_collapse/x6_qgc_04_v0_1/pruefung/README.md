# X6-QGC-04 · Vom Lichtweg zur Faserphase

**MTP-P0 · 23.12.2026 · Rechenstudie v0.1**  
Integration NOT_READY · Montage HOLD · Hardware und CHSH NOT_RUN · CST-DUST P3 HOLD

[Bericht als PDF](X6_QGC_04.pdf) · [Interaktiver Bericht](X6_QGC_04.html) · [Papier-Stellprobe M2](X6_QGC_04_Stellprobe.pdf) · [Prüfplan](Pruefplan.json)

M2 reserviert Platz für eine Ortskontrolle vor der Wegmaske und eine räumliche Auswahl vor dem Pilotabgriff. Die engere der beiden symmetrischen Gausslösungen senkt den Platzbedarf am zweiten Versetzer. Eine unabhängige Prüfung muss zusätzlich die Phase der von den Fasern ausgewählten Moden bestimmen. Schon 50 µrad Neigungsdifferenz bei 30 µm seitlicher Fehlanpassung können 5,818 mrad verborgene Phase erzeugen. Die Demonstration ist mit klassischen kohärenten Feldern reproduzierbar.

## Rechnen und kontrollieren

Im entpackten Ordner mit Python 3.12 und Standardbibliothek ausführen. Der Prüfer benötigt weder Netz noch Geräte. Geprüft mit Python 3.12 unter Linux.

~~~sh
python3 -IBS verify.py
~~~

Erwartetes Ende ist `PASS | X6-QGC-04 DESIGN_ONLY | Hardware and CHSH NOT_RUN | NOT_READY | Assembly and P3 HOLD`. PASS bezieht sich nur auf die Selbstprüfungen. Die SHA-256-Liste ist eine Integritätskontrolle. Sie belegt keine externe Begutachtung. Der Prüfer vergleicht auch numerische Textausgaben, die bei anderen Mathematikbibliotheken in der letzten Stelle abweichen können. Das unveränderte Paket separat aufbewahren. Neue Ausgaben und Laufkopien ausserhalb ablegen.

Optional mit einem lokalen Checkout von [bbb4f2bc46828e608df1803b5787520801c6fe03](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/bbb4f2bc46828e608df1803b5787520801c6fe03) die übernommenen Eingaben byteweise vergleichen. Der Langexport ist eine Liste von Kennungen für die Datenerfassung.

~~~sh
python3 -IBS verify.py --repo /pfad/zum/checkout
python3 -IBS gruppen.py --expand > ../Gruppen_lang.csv
python3 -IBS messbogen.py --template > ../Lauf.json
python3 -IBS messbogen.py ../Lauf.json
~~~

| Teil | Ablage und Prüfgegenstand |
|---|---|
| Herkunft | [24 Pfade mit SHA-256](Quellen.json), [Umfang der Lizenz](quelle/LICENSE_SCOPE.md), [Lizenz](quelle/LICENSE), [Hinweis](quelle/NOTICE). Die eingebetteten Bezugsdateien sind unverändert. Die früheren relativen Projektverweise gelten am jeweiligen Herkunftspfad. |
| Mechanik | [M1 und die zwei Lösungen](q04_mechanik/README.md), [Einbau M2](M2.csv), [Rechenlauf](M2.txt), [Berechnung](integration.py). M2 ersetzt M1 als Stellprobe. |
| Ortsbild | [Satz und Gegenbeispiele](q04_ort/README.md), [44 Gruppen](q04_ort/Folge.csv). Das dortige enge Beispiel betrifft M1. Das Ergebnis für x = 265 mm in M2 steht in M2.txt. |
| Phase | [Vier-Schritt-Normal, Statistik und Frequenzraster](q04_phase/README.md), [Referenzlauf](q04_phase/Lauf.txt), [89 kompakte Gruppenbereiche](Gruppen.csv). |
| Faserprojektion | [Herleitung](Moden.md), [neun Stellungen](Proben.csv), [numerische Gegenproben](Moden.txt). Der Winkel b in der Tabelle ist nach Abzug der gemeinsamen Krümmung definiert. |
| Erfassung | [Leerer Messbogen](Messbogen.json), [Vorprüfung](messbogen.py). Keine Geräteschnittstelle und keine automatische Freigabe. |

Der interaktive Bericht arbeitet lokal. Die Regler in Abschnitt 10 prüfen die Sensitivität des Rechenbeispiels. Das Eingabefeld für die Bewegung setzt die drei simulierten Streifenwerte aus Abschnitt 4 fest voraus. Die Breitenreserve bezieht sich auf die gesamte Fläche BD2. Für veränderte Geometrie muss die Optik neu gerechnet werden. Der HTML-Bericht wird mit `python3 -IBS bericht.py` auf der Standardausgabe erzeugt. Die zum Lesen mitgelieferten PDF-Dateien sind über das Prüfsummenverzeichnis gebunden. Sie werden beim Offline-Test nicht neu gerendert. Für eine optionale Neuausgabe in einer Arbeitskopie dienen der A4-Druck des HTML mit Hintergründen und ohne Seitenköpfe sowie `python3 -B stellprobe.py` mit ReportLab. Die vier Blätter der Stellprobe brauchen 100 % Druckmassstab und die Kontrolle beider Achsen.

## Schnittstellen und offene Abnahme

**Faserübergabe.** Der Ausgang FC_A+ der geplanten Zwei-Qubit-Referenz speist das separate Modul. Vor der Präparation sind Transmission, Polarisation und Spektrum vor und nach der Eingangsprojektion sowie die Auswahl über B− nachzuweisen. Die vier Zählkanäle bleiben O0, O1, B+ und B−. Referenzempfänger und Ortsbilder erfordern eigene Instrumente. Die Laborvorlage [abnahme.json](quelle/abnahme.json) enthält keine Messwerte für diese Prüfung. Die Nachrüstung ist keine Wiederholung der CHSH-Qualifikation.

**T0 und Test.** T0 ist ein Einbauplatz für austauschbare Diagnoseoptik. Gegenstand des Streifentests ist die Bildebene der Maske am Ort Test. Ein direkter Sensor bei T0 misst eine andere Strahlebene. Die Zuordnung zur richtigen Ebene, Bildfehler für beide Polarisationen sowie ein eigener, reproduzierbarer Zugriff auf die Maskenaustrittsseite müssen belegt werden. Diagnoseoptik bei Bedarf auf einen eigenen Messplatz auslagern und den Träger neu berechnen, falls die Reservierung nicht reicht.

**D und Tap.** Vor der Auswahl alle drei Orte sowie übriges Licht erfassen. Im Signalbetrieb nur die Mitte y = 2 bis 6 mm weiterführen und den Verbleib des Seitenlichts messen. Ohne Nachweis über die tatsächliche Apertur und Beugung sind die Ein-Ort-Breiten hinter D ungültig. Der externe Vergleich benutzt eine eigene Bezugsfläche im Durchgang vor Wmix und einen gesonderten Messplatz. REF bezeichnet im mechanischen Plan den Pilotarm. In Gruppen.csv meint REF die unabhängig zu vergleichende zentrale Bezugsprojektion. Ein gemeinsamer Nullpunktfehler darf sich nicht durch dieselbe Messkette bestätigen. Umbauten, Zugang und Umschaltfehler sind offen.

**Zusammenhang der Daten.** Gruppen 1 bis 8514 betreffen das Spektrum, 8515 bis 8756 die räumlichen Kontrollen. Gruppen 8757 bis 9216 sind unbesetzt und für Blind- und Nullversuche reserviert. Die Reihenfolge der IDs ist keine registrierte zeitliche Reihenfolge. Vor dem Lauf alle Kontrollen ausarbeiten, Geräte unabhängigen Normalen zuordnen und die Reihenfolge samt Vorzeichen, Zeitfenstern und Auswertung festschreiben. Die Kontingente setzen unveränderte Moden über die acht Umkehrstellungen voraus. Das Profil mit 88 560 Pilotablesungen setzt die blockweise Planung im Phasenanhang voraus. Jede Erweiterung und jedes Wiederholungsrecht sind vorab in die Fehlerrechnung aufzunehmen.

Die QGC-03-Tests mit 200 H/V-Paaren und 2 808 000 zulässigen B−-Ereignissen sind gesonderte Planungen. Die neuen Diagnosegruppen ersetzen diese Tests nicht. In jedem Lauf bleiben die vier Zählausgänge leer, nur 0, nur 1 und doppelt erhalten. Die konditionierte optische Fehlergrenze im Bericht ist kein Grenzwert für die Zahl der Leer- oder Doppelereignisse. Kontrollieren, wie räumliche Auswahl, Verluste und Detektoren auf den vorab definierten Nenner wirken. Weder einzelne Profile noch der Pilot allein tragen eine Schlussfolgerung über Quantengravitation.

## Verwendung des Messbogens

Die Laufkopie braucht eine Kennung und je ein eigenes Evidenzdokument für die zwölf Vorgänge. Die Schlüssel bezeichnen Mechanik, optische Charakterisierung, Sicherheit, Bilddaten, Bewegung, externes Normal, Lernserie, Festlegung der Regeln, unabhängige Blindserie, Übertrag auf die Signalmoden, Spektrum und gemeinsame Statistik. Das SHA-256-Feld enthält jeweils 64 kleine Hexadezimalzeichen. Die Dokumente selbst müssen Geräte, Zeitbezug, Einheiten, Unsicherheiten, Rohdaten und zugehörige Prüfsummen enthalten. In der endgültigen Auswertung sind Inhalt, Herkunft, Reihenfolge, Abhängigkeiten, Gültigkeitsdauer und tatsächliche Prüfsummen an den Originalen separat zu kontrollieren.

Die Felder unter `bounds` verlangen gleichzeitige konservative Unter- bzw. Obergrenzen einschliesslich aller Unsicherheiten. Öffnungen sind projizierte freie Breiten in mm. `left_low`, `right_low` und `bridge_high` sind dimensionslose Anteile derselben Gesamtleistung. `travel_high_mm` bezeichnet eine unabhängige obere Grenze der Lageänderung innerhalb der Belichtung. D, A, S, B sind die Normgrenzen aus Moden.md. Der Vorprüfer prüft nur Format, ausgewählte Zahlen und ob sie in das feste Profil passen. Die eingetragenen Hashwerte werden dabei nicht mit Laborakten verglichen. Bei fehlenden Feldern bleibt der Bogen unvollständig oder ungültig. Selbst ein vollständig ausgefülltes Beispiel kann höchstens REVIEW_ONLY erreichen. Alle Freigaben erfordern die gesonderte fachliche Prüfung.
