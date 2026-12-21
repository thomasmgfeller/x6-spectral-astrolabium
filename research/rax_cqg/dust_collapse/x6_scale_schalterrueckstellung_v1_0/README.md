# X6-SCALE · Rückstellung von Schalterphase und Schaltertempo

**21. Dezember 2026 · Fassung 1.0 · CST-DUST · Interne Modellprüfung · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_schalterrueckstellung_v1_0/) · [Interaktiver Versuch](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_schalterrueckstellung_v1_0/X6_SCALE_Schalterrueckstellung.html#versuch) · [PDF, 14 Seiten](X6_SCALE_Schalterrueckstellung.pdf) · [Reproduktionspaket](X6_SCALE_Schalterrueckstellung_Pruefpaket.zip) · [Prüfsummen](SHA256SUMS)

**Der auslaufende Träger kann den alten Stand und das Tempo des Schalters übernehmen.** Ein zweiter räumlicher Kontakt löst den Tausch selbständig aus. Bei einer exakt laufenden Archivuhr und einer präzise in Ruhe vorbereiteten Reserveachse je Träger erreicht der Schalter wieder die Sollphase und das Solltempo. Das gilt im geprüften Anflugbereich für jede vorab festgelegte endliche Folge.

In der [Vorstudie #592](../x6_scale_schalter_und_kraefte_v1_0/) konnte der Schalter beim dritten Einsatz zu früh abschalten. Die neue Kopplung nutzt die bestehende Archivuhr. Sie korrigiert den Schalter für den nächsten Einsatz. Ein bereits entstandener Fehler am örtlichen Arbeitszeiger bleibt bestehen.

## Wo liegt die Grenze?

| Vorbereitung | Befund im Modell |
|:--|:--|
| Alle verfügbaren Zeiten gemeinsam verschiebbar | Die Mechanik kann eine absolute Zeitverschiebung nicht erkennen. |
| Frische laufende Referenz | Der Schalter übernimmt auch ihre Fehler. Bei je +1/512 Phasen- und Tempofehler kann die zweite Freigabe zu früh enden. |
| Archivuhr mit kleinem Gangfehler, ruhende Reserve exakt | Im bewiesenen Bereich sinkt der Betrag des Gangfehlers der Archivuhr je Tausch auf höchstens 10,8 % seines vorherigen Werts. Ein gemeinsamer Phasenfehler kann bleiben. |
| Archivuhr anfangs exakt, neue Reserve wiederholt mit je −1/16’384 Lage- und Tempofehler | Im langsamen, verspäteten R+-Anflug mit den Gerätefehlern aus Abschnitt 9 beginnt beim vierten Einsatz das Abschalten vor der räumlichen Trennung. Die weitere Bewegung bleibt offen. |

## Kräfte, Energie und Information

Für den gesamten Aufbau genügen weiterhin 42’523 normierte Einheiten je geprüfter Kraftkomponente. Jede ideal vorbereitete Reserve bringt zwei Energieeinheiten mit. Ein Teil der Energie läuft wieder aus. In vier Folgen zu je sechs Übergaben liegt der Betrag des Energierests einschliesslich der äusseren Arbeit unter 10⁻⁸.

Bei festem Schalter- und Archivende bleiben in der untersuchten offenen Familie sieben veränderliche Lage-Impuls-Paare erforderlich. Sechs laufen mit dem Träger aus, eines bleibt am örtlichen Zeiger. Mit geeichter Auslesezeit und bekannter Lastfolge lassen sich die früheren Zustände rekonstruieren.

Die Bilanz reicht bis zum freien Auslauf. Herstellung, Rücknahme und Wiederaufladung der Träger sowie Messrückwirkung und unabhängige Replikation bleiben offen. **P3 bleibt auf HOLD.**

## Offline nachrechnen

Alle 29 [entpackten Dateien](pruefung/) stimmen byteweise mit dem ZIP-Inhalt überein. Im Verzeichnis `pruefung/` oder nach dem Entpacken im Ordner `X6_SCALE_Schalterrueckstellung/` mit Python 3.12 und der Standardbibliothek ausführen.

~~~sh
python3 -IBS verify.py
~~~

Der [Standardlauf](pruefung/README.md) prüft die Vorarbeiten einschliesslich #592 und vergleicht zehn neu berechnete Ergebnisdateien byteweise.

- [Zeitfenster und Gegenbeispiele](pruefung/daten/Vertrag.json) · [Kraftgrenzen](pruefung/daten/Kraefte.json) · [Hamilton-Tests](pruefung/daten/Hamilton.json)
- [Archivuhr](pruefung/daten/Archiv.json) · [Zweiertausch](pruefung/daten/Variation.json) · [Zyklischer Tausch](pruefung/daten/Zyklus.json)
- [56 Vergleichsfälle](pruefung/daten/Vergleich.csv) · [Auswertung](pruefung/daten/Vergleich.json)
- [24 Einsätze unter Last](pruefung/daten/Folgen.csv) · [Energie und Rücklesen](pruefung/daten/Folgen.json)

**SHA-256 des Reproduktionspakets**

~~~
9def96a7d77d5a0cbbb308f9367fafd721427f86b8e7b697c9b4e41c8ff0629e
~~~

[Beweise](pruefung/Forschungsbericht.md) · [LaTeX](pruefung/Forschungsbericht.tex) · [Prüfsummen im Paket](pruefung/SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)
