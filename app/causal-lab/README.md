# X6 Causal Lab · NS1–NS10

[Signale öffnen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/causal-lab/index.html#signal) · [Brückennetz prüfen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/causal-lab/index.html#modell) · [Prüfbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/causal-lab/index.html#nachweis)

**Version 1.0 · 28. Dezember 2026.** Die Anwendung unterstützt zwei getrennte Entscheidungen. In einer gleichmässig abgetasteten Zahlenreihe markiert sie auffällige Abschnitte. Für ein kleines X6-Netz bestimmt sie die Lastgrenze, findet fehlende Angaben und prüft einen Brückentausch. Die Auswertung läuft lokal im Browser. Sie benötigt weder ein Konto noch eine bezahlte API. Die praktische Eignung für reale Messgeräte bleibt offen. Die Anwendung steuert keine Geräte und gibt keine Betriebsfreigaben.

## Erster Versuch auf dem Tablet

1. Im Bereich **Signale** das Beispiel „Laut und leise“ öffnen. Die Messwerte sind synthetisch. Zu den Werten bei Index 184 und 544 wurden +10 und −10 addiert. Der schwache Versatz von +0,8 beginnt bei 280 und endet bei 439. Bei 128 Referenzwerten meldet das Labor die Impulse an beiden Positionen und den Versatz erstmals bei 314. Das Nachlaufen der Fenster illustriert den Unterschied zwischen Meldezeit und Störungsdauer.
2. Eine Meldung antippen, dann **Gesamte Reihe**. Beim Beispiel mit korreliertem Rauschen verweigert die Referenzprüfung ein Urteil.
3. Unter **Eigene Daten** eine Datei wählen oder Werte einfügen. Mindestens 128 stabile Referenzwerte voranstellen, danach mindestens einen Wert für den Impulstest oder 24 für den ersten Test auf schwache Änderungen. Für das längste Fenster sind 256 nachfolgende Werte nötig. Nur bei separat geprüfter Rauschannahme und stabilen Bedingungen bestätigen. Bei unbekannter Eignung bleibt die Anzeige auf Enthaltung.
4. Unter **Brückennetz** die Frage nach B–D beantworten. Bei Ja entsteht ein Stern. Wird B–D durch A–D ersetzt, sinkt die Modellspitze von rund 30 449 auf 22 324. Bei Nein bestehen beide möglichen Pfade den Test. Die Ausgangsdaten bleiben beim Tausch unverändert.
5. Unter **Deutsche Aussagen einlesen** eigene kurze Sätze prüfen. Jeden Vorschlag mit der Quelle abgleichen. Die Übernahme ersetzt den ganzen Zustand. Ungenannte Paare sind offen. Die Einzelentscheidung bleibt auf das [festgelegte Modell](MODEL.md) beschränkt.
6. **Bericht ↓** speichert einen lokalen JSON-Datensatz einschliesslich der Eingabewerte oder der übernommenen Aussagen. Beim Wechsel zu eigenen Daten werden die Beispiele nicht überschrieben. Vor dem Weitergeben eines Berichts auf vertrauliche Informationen prüfen.

## Signaldaten

Das Labor verarbeitet Amplituden eines einzelnen Kanals mit bis zu 100 000 Messwerten. Für den Dateidialog gilt zusätzlich 8 MiB. Zeitangaben müssen numerisch, streng steigend und gleichmässig sein. Die Darstellung verwendet nullbasierte Indizes. Einheiten stammen aus dem jeweiligen Gerät. Die Software bestimmt weder Lautstärke in dB noch abgestrahlte Leistung. Verarbeitete Textdateien werden nicht als Audiodateien interpretiert.

| Auswahl | Erste Zeile, optional | Beispiel einer Datenzeile |
|---|---|---|
| Wert pro Zeile | `Wert` | `-0,521` |
| Komma | `Zeit,Wert` | `0.010,-0.521` |
| Semikolon | `Zeit;Wert` | `0,010;-0,521` |
| Tabulator | `time` und `value` | Zwei Zahlen mit Tabulator |

Bei einer Spalte ist ein Komma das Dezimalzeichen. Für eine zweispaltige Datei das Format ausdrücklich wählen. Das Labor lehnt fehlende Werte, innere Leerzeilen, nicht endliche Zahlen und ungleichmässige Zeitabstände ab. Keine automatische Interpolation. Die Abstände dürfen höchstens um das grössere von 10⁻⁹ der Schrittweite und acht Maschinengenauigkeiten mal maximalem Zeitbetrag abweichen, begrenzt auf 0,1 % einer Schrittweite. Die [Importtests](test_io.js) enthalten genaue Beispiele.

**Entscheidungsgrenze.** Ein Alarm führt zu einer Nachprüfung an Rohdaten und einer unabhängigen Referenz. Er beweist keine Ursache. Auch die Abwesenheit eines Alarms beweist keinen störungsfreien Betrieb. Zeitlich korrelierte Reihen, periodische Träger, driftende Geräte und nicht repräsentative Referenzen sind problematisch. Rohdaten eines laufenden Experiments, etwa einer CHSH-Auswertung, behalten ihre vorab festgelegten Auswertungsregeln. Es erfolgt keine automatische Selektion von Messungen.

## Durchführung und Reichweite

| Schritt | Umgesetzt und geprüft | Reichweite |
|---|---|---|
| NS1 | Typisierte Zustände, zulässige Eingaben und [JSON-Berichte](replay.js) | Sechs Brückenfelder oder eine numerische Messreihe |
| NS2 | [Kleine lokale neuronale Klassifikation und kontrolliertes Deutsch](LANGUAGE.md) | Bestätigung erforderlich. Kein allgemeiner Freitextassistent |
| NS3 | Konflikt mit kleinster Anzahl Angaben, Ablehnung fehlerhafter Messdaten | Fehlende Information bleibt offen |
| NS4 | [Gradkriterium und 16 Vollrechnungen](verify_model.py) mit je 399 Orten | N262–N264 bei unveränderten Randdaten |
| NS5 | Vollständige Kandidatenlisten, bei Mehrdeutigkeit je ein Pfad und ein Stern als Zeugen | 729 mögliche Eingaben |
| NS6 | Minimierung der schlimmsten verbleibenden Fragetiefe | Höchstens vier zusätzliche wahrheitsgemässe Ja-Nein-Antworten für das Lasturteil bei konsistenten Eingaben |
| NS7 | 26 244 Kombinationen aus Zustand und angefordertem Tausch, einschliesslich ungültiger Versuche | Ein Eingriff verändert genau zwei Kantenindikatoren |
| NS8 | Erneute Berechnung jeder kompatiblen Variante, mit gleicher übriger Struktur | Bei 72 von 163 offenen Eingaben gibt es einen geeigneten Tausch. Keine empirische Kausalidentifikation |
| NS9 | [200 interne Sprachfälle](LANGUAGE.md), [1 152 Signalreihen](BENCHMARK.md), [Folgeversuche mit Referenzprüfung](GUARD.md) | Kein nachgewiesener Zusatznutzen der X6-Vollrechnung gegenüber dem Gradtest. Externe Blindstudie ausstehend |
| NS10 | Lokale Webanwendung, Import, Ausschnitt, Bericht und [Browserprüfungen](test_browser.py) | Simulierte Bildschirmgrössen. Kein physisches Tablet oder reales Messgerät abgenommen |

### Laut und leise

Der [Detektor](SIGNAL.md) trennt starke positive und negative Einzelabweichungen von schwachen anhaltenden Änderungen der Lage oder Streuung. Keine späteren Werte gehen in die erste Meldung ein. Der Maximalwert eines gruppierten Abschnitts ist erst nachträglich bekannt. Die Scorewerte sind keine Wahrscheinlichkeiten. Die Brückenprüfung liefert keinen kausalen Ursprung eines Signalalarms.

Der eingefrorene Detektor löste im ersten Test in **144 von 144** Nullreihen mit stark positiv korreliertem Rauschen aus. Die nach diesem Befund ergänzte Referenzprüfung wurde separat auf neu erzeugten Beispielen geprüft. Bei unabhängigen Daten wurden 5 von 512 Referenzen abgelehnt. Unter den übrigen 507 Reihen wurden 503 starke Impulse und 505 schwache Versätze in den jeweiligen gepaarten Versuchen erkannt. 9 von 507 Nullreihen lösten aus. Schon bei Korrelation +0,3 blieben 86 Fehlalarmreihen unter 248 zugelassenen Nullreihen. Bei +0,7 enthielt sich das Verfahren in der Folgeserie für alle 512 Referenzen. Damit ist dort keine Erkennungsrate bestimmbar. Ein Wechsel der Rauschstruktur nach der Referenz kann weiterhin zahlreiche Meldungen auslösen.

### Was die Sprachprüfung zeigt

Der lokale Hybrid traf in 172 von 200 Fällen die vorgegebene Urteilsklasse, gleichauf mit den festen Regeln. Die einmalige, separat archivierte Sprachmodellantwort erreichte 195 von 200, mit Gradregel und mit vollständiger X6-Rechnung jeweils ebenfalls 195. Nur acht Fälle hatten ein eindeutiges Lasturteil. Die übrigen Sollklassen unterscheiden offene Fragen, Eingabefehler und unmögliche Bäume. Die Ergebnisse rechtfertigen keine allgemeine Überlegenheitsbehauptung. Mehrere Durchgänge auf neuen, ausgewogenen externen Daten wären für eine Freigabe nötig.

## Reproduzieren

Aus einem vollständigen Checkout im Ordner `app/causal-lab` ausführen. Geprüft mit Python 3.12 und Node.js 24. Der Standardlauf verwendet die Standardbibliotheken und das vorhandene [X6-Intervallprogramm](../../research/rax_cqg/dust_collapse/x6_scale_n259_n298_v1_0/pruefung/grad/kern.py). Der Browserlauf benötigt zusätzlich Python Playwright und Chromium. Über die Umgebungsvariable `CHROMIUM` lässt sich ein lokales Programm angeben.

```sh
python3 -IBS verify.py
python3 -B test_browser.py
node replay.js X6-Signal.json
node replay.js X6-Bruecken.json
```

Die letzten beiden Aufrufe benötigen die entsprechenden eigenen Berichte. Die Wiederholung vergleicht Berechnungen mit den mitgelieferten Angaben. Sie kann weder die Herkunft der Messwerte noch die Wahrheit einer Eingabebestätigung belegen. Die archivierte Sprachmodellantwort wird im Vergleich erneut ausgewertet. Sie wird dabei nicht neu erzeugt. Das Browserlabor kommt ohne Serverberechnung aus. Ein lokaler Test ist aus dem Repository-Stamm mit `python3 -m http.server 8000 --bind 127.0.0.1` unter `/app/causal-lab/index.html` möglich.

Die [Prüfsummen](SHA256SUMS) decken die Dateien dieser Version ausser der Prüfsummenliste selbst ab. Die Prüfsummen der Veröffentlichung stehen zusätzlich in der zentralen Bestandsliste. Lizenz gemäss [Projektumfang](../../LICENSE_SCOPE.md). Der Status der physikalischen X6-Freigabe bleibt **P3 HOLD**.
