# X6-SCALE · Lokaler Reaktionsspeicher für zwei Geburten

**19. Dezember 2026 · Fassung 1.0 · CST-DUST · Variante A · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_reaktionsspeicher_v1_0/) · [Forschungsbericht mit sieben Anhängen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_reaktionsspeicher_v1_0/X6_SCALE_Reaktionsspeicher.html) · [PDF, 9 Seiten](X6_SCALE_Reaktionsspeicher.pdf) · [Reproduktionspaket](X6_SCALE_Reaktionsspeicher_Pruefpaket.zip) · [Prüfsummen](SHA256SUMS)

Kann derselbe vorab präparierte lokale Speicher zwei nacheinander eintreffende Lasten ausgleichen, ohne frühere Felder zu ändern? Die Studie setzt die [Kompensationsprüfung aus #581](../x6_scale_kompensation_v1_0/) fort. Sie behandelt zwei echte Geburten nach Ereignis 18 und zwei getrennte Wahlzeitpunkte.

## Positiver Existenznachweis in der erweiterten Mechanik

Der [Beweis für das gemeinsame Register](pruefung/Register.md) gibt die Kopplung, die Anfangsdaten und die Bewegungsgleichungen an. Bei jedem Kontakt wird unabhängig eine der beiden Stärken 1/64 oder 1/32 gewählt. Das neue Gewicht beginnt beim Aufschalten bei null und wird danach positiv. Die Gewichte werden frei variiert. Das Gerät liest die kausale Vergangenheit des erreichten Ziels. Es erhält die zweite Wahl erst beim zweiten Kontakt.

Auf der konstruierten Bahn bleiben alle früheren Uhren, Gewichte und Quellenimpulse unverändert. Auch die alte Randreaktion an 2 und die erste neue Uhr werden berücksichtigt. Die dimensionslose Zusatzenergie von Schalter, Speichermasse, Federn, Feldkopplung und Vorrat bleibt exakt 73/25. Der Schalter läuft nach der zweiten Geburt weiter.

| Geprüfte Frage | Ergebnis |
|:--|:--|
| Welche zweite Geburt ist möglich? | Ohne zusätzliche alte Vorgänger hat die zweite Gewichtsgleichung keine geordnete Uhrwurzel. Bei erneuter S2-Rollenerkennung sind mindestens zwei zusätzliche alte Orte nötig. |
| Welche Anschlüsse gelingen? | Ereignis 3 mit einem der drei Kinder 4, 5 oder 6 sowie 3 mit allen drei Kindern. |
| Wie viele Kombinationen sind eingeschlossen? | 52 Zustandsboxen × 4 Anschlüsse × 4 Lastfolgen = 832. Das sind rechnerische Varianten mit gemeinsamen Voraussetzungen. |
| Wo liegt die grösste Datenenergie? | Beim Anschluss über 3 und 4 erreicht die Folge klein, dann gross rund 2,41065. In umgekehrter Reihenfolge sinkt die Energie im Datenteil um etwa 0,04180. Der übrige Speicher nimmt die Differenz auf. |

[Lastvektor](pruefung/Lastvektor.md) · [Geometrie der zweiten Geburt](pruefung/Kette.md) · [Einzelne Aufschaltung](pruefung/Rampe.md) · [Energiebilanz und Rücklesen](pruefung/daten/Register.json)

## Erweiterter Ausschlusssatz und Störtest

Für eine reguläre Dynamik mit eindeutigem Verlauf, genau einem wählbaren Lastsignal und einer in diesem Signal affinen alten Reaktionszeile mit von null verschiedenem Koeffizienten legt exakter Ausgleich aus demselben Anfangszustand höchstens ein stetiges Lastprofil fest. Der Existenzbeweis benutzt einen zusätzlichen unmittelbaren Eingang.

Eine Querstörung an der Speicheradresse 18 erzeugt eine lastabhängige Antwort in einer Richtung, in der Gewichtsnachstellung allein nichts bewirkt. Der genaue Ausgleich gilt auf der nachgewiesenen Bahn. Ein offener Bereich exakter Kompensation beliebiger kleiner Registerstörungen allein durch Nachstellen der Gewichte ist für diesen Mechanismus ausgeschlossen.

[Ausschlusssatz mit Schranke](pruefung/Ausschluss.md) · [Störtest und Beweis, Abschnitte 7 und 8](pruefung/Register.md) · [Ableitungskontrollen](pruefung/daten/Variation.json) · [Vergleich mit vorgegebenen Gewichten](pruefung/Speicher.md) · [Frühere Modelle](pruefung/Quellen.md)

**Reichweite.** Die Mechanik, die Vorgängerstruktur und die aktuellen Eingangswerte sind zusätzliche Annahmen. Eine autonome Herleitung aus S1 steht aus. Die Energie für die Erzeugung der Ordnung, die Herkunft der Eingänge, reale Übertragungsverluste und die Rückstellung des Geräts bleiben offen.

## Reproduktion

Im entpackten ZIP im Ordner **X6_SCALE_Reaktionsspeicher** oder im Unterverzeichnis **pruefung** eines Git-Checkouts mit Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

Der lokale Kernlauf prüft das unveränderte Archiv aus #581 mit seinen Vorgängern und vergleicht sieben neu berechnete Ergebnisdateien byteweise. Er benötigt nur die Standardbibliothek. Die 780 Ableitungskontrollen und 180 Auslesetests ergänzen die analytischen Beweise. Eine externe Replikation und eine vollständige Formalisierung in Lean stehen aus.

[Anleitung](pruefung/README.md) · [Prüfprogramm](pruefung/verify.py) · [Ergebnisdaten](pruefung/daten/) · [Markdown](pruefung/Forschungsbericht.md) · [LaTeX](pruefung/Forschungsbericht.tex) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)

## SHA-256 der Forschungsdateien

~~~text
8286e0d8fc31b5980af7f568aa4b9bcd48dfd093a07d6d9a3bf569e07cd3577d  X6_SCALE_Reaktionsspeicher.html
3b63def6c94589014f129b25a554eec29ed3a08914ff02b7a52a25907aab5b3a  X6_SCALE_Reaktionsspeicher.pdf
d0400afb2baa5553c1064a7685384ce6cce9ac903ba32acee3a2b1f7ba3175fd  X6_SCALE_Reaktionsspeicher_Pruefpaket.zip
~~~
