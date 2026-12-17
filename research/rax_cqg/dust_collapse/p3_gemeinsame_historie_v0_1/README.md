# CST-DUST · Gemeinsame Historie und materielle Grenze

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_gemeinsame_historie_v0_1/) · [Markentausch im interaktiven Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_gemeinsame_historie_v0_1/pruefung/X6_Gemeinsame_Historie.html) · [Prüfpaket herunterladen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_gemeinsame_historie_v0_1/X6_Gemeinsame_Historie_Pruefpaket.zip) · [Reproduktion](pruefung/README.md)

**17. Dezember 2026 · Anschluss an [#547](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/547)**

Gravitationsmasse, Eigenzeit und Arealradius sollen auf einer einzigen präparierten Historie unabhängig bestimmt und gemeinsam ausgewertet werden. Dafür untersuchen wir, ob sich eine markierte Staubportion auf ihrem Weg zu einem festgelegten Ende wiedererkennen lässt. Der Feldzustand V25− mit W = 2042 wurde erneut berechnet. Sein Messpaket stimmt mit der Referenz aus #547 überein.

## Welche Wege das Messfenster erreichen

Nach der Sichtung von N15 bis N26 wurden ausgewählte Ordnungen und Feldzustände geprüft. Auf N25 und N26 betrachten wir ein Fenster zwischen 15/32 und 17/32 der auf die Uhren 3 und 7 normierten Modellzeit.

| Modellgruppe | Positive Orte im Fenster | Wege zur Hauptkette durch das Fenster |
|---|---|---|
| 32 ältere, neu eingeschlossene Gleichgewichte | 21 | Selbst bei beliebigen kausalen Sprüngen keiner |
| 252 eingespannte und 13 104 gefederte Konfigurationen aus #547 | 18 und 19 | Zwei von acht Wegen in der auf besetzte Orte reduzierten Ordnung |

Die Wege starten in 0 bis 3, enthalten mindestens einen positiven Innenort und enden beim ersten Eintritt in 7 bis 10. Die beiden reduzierten Wege verwenden 2→16 über den Nullort 15 hinweg. Beschränkt man sich auf direkte Links der vollen Ordnung zwischen besetzten Orten, führt keiner der sechs Wege durch das Fenster. Die Fallgruppen unterscheiden sich auch in ihren Modellgleichungen.

## Was die Ströme über die Herkunft aussagen

An den beiden zukunftsabgeschlossenen Mengen {10} und {9, 10} haben die Summen der rohen Zeitbilanzen entgegengesetzte Vorzeichen. Ein nichtnegativer kausaler Strom kann daher bei keiner einheitlichen Vorzeichenwahl alle Einzelbilanzen wiedergeben. Die Feldlösungen bleiben gültig.

In einem zusätzlich definierten passiven Transport teilen sich zwei gleiche Portionen bei 16 auf die Äste über 18 und 19 auf und treffen sich bei 7. Der Tausch der markierten Hälfte ändert keinen Gesamtstrom. Die vier Gleichungen für die Astsummen und die Mengen nach Markierung haben Rang 3. Eine eigene Messung der markierten Anteile könnte den Rang auf 4 erhöhen.

In der vollständigen Ordnung erreichen 18 zwei direkte Links von den unbesetzten Stellen 17 und 20. An 19 gibt es keinen solchen Link. Diese Information liegt erst am Durchgang vor. Für die zwei ungeteilten Alternativen würde auch ein markengebundener Zeitstempel mit einem normierten Gesamtfehler bis 1/512 genügen. Die Schwelle 0,481 wurde nach Sichtung der Konfigurationen gewählt.

**P3 bleibt auf HOLD.** Die Weitergabe der Marke, die Rückwirkung des Messgeräts und die Verbindung zur äusseren Schale sind noch herzuleiten. Für Masse, Staubeigenzeit und Arealradius gibt es auf diesem Zustand noch keine unabhängige gemeinsame Messung. Alle 60 physikalischen Prüfpunkte einschliesslich der acht frühen Radiuswerte bleiben offen.

## Reproduktion

Im Ordner [pruefung](pruefung/) oder nach Entpacken im Ordner X6_Gemeinsame_Historie mit CPython 3.12 und der Standardbibliothek ausführen.

~~~sh
python3 -I -B -S verify.py --jobs 4
~~~

Mit <code>--with-base</code> werden auch die Vorstudien #547 und #546 nachgerechnet. Im Studienordner kontrolliert <code>sha256sum -c SHA256SUMS</code> die äussere Prüfsummenliste.

- [Herleitung](pruefung/Nachweis.md) · [Katalog N15 bis N26](pruefung/Katalog.json) · [Herkunft der Eingaben](pruefung/quellen/Herkunft.json)
- [Stationäre Lösungen](pruefung/daten/Stationaer.json) · [Neuere Konfigurationen](pruefung/daten/Neu.json) · [Pfade](pruefung/daten/Pfade.json) · [Gegenversuch](pruefung/daten/Identitaet.json)
- [Prüfprogramm](pruefung/verify.py) · [Prüflauf](pruefung/Prueflauf.txt) · [Prüfsummen](SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunftshinweise](pruefung/NOTICE)

SHA-256 des unveränderten Archivs <code>6a20f89cbae4c04c20ce0dfd521412cc2956b7037d7479af77b139a2d4f67a81</code>
