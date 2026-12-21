# X6-SCALE · Auslaufkanal an Adresse 18

21. Dezember 2026 · v1.0 · CST-DUST · interne Prüfung · P3 HOLD

Ein vorbeifliegender Träger mit drei inneren Lage-Impuls-Paaren und einer zusätzlichen Flugachse nimmt die Spur eines Störfensters auf. Das System benötigt einen vorbereiteten Träger je Fenster. Seine Energieänderung hat das Vorzeichen der äusseren Arbeit. Die lokale Wiederbereitschaft ist damit im angegebenen erweiterten Modell für jede endliche Zahl von Fenstern konstruiert. Die Vierstossfolge zeigt eine Entnahme grösser als 7/2000 je weiterem Einsatz. Ein endlicher Vorrat reicht bei vollständiger Energiebilanz ohne Nachschub nicht für alle Folgen über unbeschränkt viele Einsätze.

Die beiden Geburten bleiben unverändert. Der Versuch setzt das bisherige Halten des Kerns fort. Er liefert keine neue Geburt, Labormessung, externe Replikation oder physikalische Herleitung der Kopplung.

## Lesen und nachrechnen

Der Bericht liegt als Markdown und als LaTeX-Quelle mit den Abbildungen sowie als PDF und eigenständige HTML-Fassung vor. Im HTML zeigt Abschnitt 9 sieben Belastungsfälle mit je 61 wählbaren Zeitpunkten. Zum Bedienen ist ein Browser mit JavaScript und MathML nötig. Die mathematischen Ergebnisse sind auch im PDF enthalten.

Das Paket vollständig entpacken und im enthaltenen Verzeichnis mit Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

Der Prüfer verwendet ausschliesslich die Python-Standardbibliothek. Der Standardlauf prüft das Manifest, das unveränderte Vorgängerarchiv und dessen verketteten Standardlauf. Danach berechnet er die sieben Ergebnisdateien neu und vergleicht deren Bytes. Mit der Option --kurz entfallen nur die Standardläufe der Vorgänger. Zur ausschliesslichen Integritätsprüfung dient `sha256sum -c SHA256SUMS`. Optimierungen mit -O sind wegen der Assertions ausgeschlossen. Die Tabellen und Programme lassen sich offline verwenden. Die Manuskripte gehören zur Integritätsprüfung und werden nicht automatisch neu gesetzt.

## Ergebnisse und Methoden

| Programm | Ausgaben und Methode |
|:--|:--|
| arbeit.py | Energie.json und Entnahme.csv. Intervallgrenzen je Geburtsfall aus #587, exakte Dreistossarbeit und rationale Schranken zum einfachen Zweistossbeispiel. |
| vierstoss.py | Vierstoesse.json. Unabhängige Einschliessungen aus Arbeits- und Energiebilanz. Alle Stösse mit Vor- und Nachgeschwindigkeiten. |
| kontakt.py | Kontakt.json. Rationale Variation aller sieben Koordinaten, Ortsimpuls, Symplektizität und drei Gegenproben. Verwendet die hyperdualen Zahlen aus dem eingebetteten mechanik.py. |
| schreiben.py | Kopie.json. Variation der lokalen Übernahme von C sowie zeitliche und räumliche Freigabe. Gezielte Fehler im Schreibterm, in der Taktung und in der Zeigerphase. |
| flug.py | Flug.csv und Flug.json. Unabhängige numerische Integration der kanonischen Bewegung im Kontakt und Vergleich mit der freien Entwicklung. Zusätzlich drei Folgeläufe mit Übernahme der ungerundeten Werte im Arbeitsblock. |
| rechnung.py und verify.py | Koordination, Herkunftsprüfung und Vergleich der Dateien. |

## Daten lesen

Entnahme.csv ist durch Semikola getrennt und enthält die Kennungen aus #587, beide Lasten und nach aussen gerundete Grenzen der Arbeit sowie der Trägerenergie. Die 832 Zeilen bezeichnen unterschiedliche Fälle, keine unabhängigen Labormessungen.

Flug.csv verwendet Kommas. Die Kennung A bezeichnet die Abgabe des Archivs und W die des Arbeitsblocks. Das Zeichen 0 steht für den leeren Versuch, + für die Belastung aus #587, - für die jeweilige kürzere Entnahmefolge und W4 für die vier Stösse aus Abschnitt 7. u ist die seit Beginn der Übergabe verstrichene Zeit, z der Flugort. P_z und z_punkt sind kanonischer Impuls und Geschwindigkeit. a und b bestimmen die Drehung. U und pU gehören zum ortsfesten Block, V und pV zum Träger. E_Kontakt schliesst beide Blöcke und die Flugenergie ein. Die Anzeige ist auf acht Nachkommastellen gerundet. Fehlergrenzen stammen aus den ungerundeten Zuständen. Die Beispielbahnen sind Gleitkommakontrollen. Auf anderer Hardware oder mit einer anderen Python-Version können letzte Stellen abweichen.

Für die Folgeläufe bleiben c=C und s=τ vorgegeben. Die vollständige Variation der zusätzlichen Kopplung auf der Sollbahn ist im Bericht hergeleitet. Der Lastvergleich mit einer freien Dämpfungsgleichung betrifft nur diese Gleichung. Ein optimaler Energiepreis ist offen. Die Zeigerwege und die Zahl der Träger sind bei unbeschränkter Fortsetzung nicht gemeinsam beschränkt.

## Herkunft

[GitHub · #587 auf main](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/2de62cc10f2301b25fef25c207994a580a7546fc/research/rax_cqg/dust_collapse/x6_scale_rueckstellung_v1_0)

SHA-256 des mitgeführten Originalarchivs

~~~text
045137648e15897b0aaca7e94ce749b4469035827006d1f89036464cdb80de11
~~~

Die optionalen Prüfungen mit Fremdsystemen in älteren Archiven gehören nicht zum Standardlauf. Lizenz und Herkunft sind in LICENSE und NOTICE dokumentiert.
