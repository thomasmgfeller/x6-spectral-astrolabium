# X6-SCALE I1.13 · Kausale Herleitung der beiden Schnittbilanzen

**22. Dezember 2026 · Offene Variante A · Interne mathematische Prüfung · P3 HOLD**

Die Gesamtwerte Q und K sind bei gegebenen lokalen Feldern des festen Abschnitts U ohne Abfrage späterer Ereignisse herleitbar. Für jeden Zwischenstand ergibt sich eine exakte Bilanz aus gebuchten Beiträgen und verbleibenden Verpflichtungen. In der festgelegten Paarregel lassen sich zusätzlich Uhr und Gewicht der gemeinsamen Kinder und die mittlere Endzeit aus früheren Daten berechnen.

Drei stationäre Fortsetzungen mit denselben Daten vor der Wahl von Uhr 3 und Gewicht 19 liefern verschiedene Sollwerte. Aus den bisher zugelassenen Gleichungen allein folgt daher keine eindeutige frühe Auswahl. Die Überprüfung verwendet die bisherigen Stammfelder bis einschliesslich Rolle 22 als Testdaten. Deren Kalibrierung anhand vollständiger Ordnungen ist nicht beseitigt. Die Zahlen 3, 19 und 22 sind Rollen, keine globale Geburtsnummerierung.

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_schnittbilanzen_v1_0/) · [Interaktive Bilanz](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_schnittbilanzen_v1_0/X6_SCALE_I1_13.html) · [Forschungsbericht](X6_SCALE_I1_13.pdf) · [Prüfpaket](X6_SCALE_I1_13_Pruefpaket.zip) · [Herleitungen und Quelltexte](pruefung/README.md)

## Ergebnisse

Die beiden Sollwerte sind frühestens bei einem gemeinsamen Nachfolger von 3 und 19 zusammen verfügbar, sofern die Meldungen weitergegeben werden. Die direkte Schlusskontrolle benötigt die getrennten Beiträge von 10, A und B. Geprüft wurden 180 Vorwärtsläufe und alle 506 bzw. 518 Zwischenstände von N25 und N26 an jeweils drei Kontrollpunkten. Eine gesonderte Intervallrechnung deckt sechs vollständige Parameterbereiche ab.

## Reproduktion

Das [ZIP](X6_SCALE_I1_13_Pruefpaket.zip) entpacken und im Ordner **X6_SCALE_I1_13** mit Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

Die Standardbibliothek genügt. Das Programm kontrolliert 325 SHA-256-Werte und wiederholt die Rechnung einschliesslich der Vorstufen. Die [Prüfsummen der Veröffentlichung](SHA256SUMS) und die [Prüfsummen der Leseansicht](pruefung/SHA256SUMS) gelten separat. Beide Listen lassen sich jeweils in ihrem Verzeichnis mit **sha256sum -c SHA256SUMS** prüfen.

[Prüfprotokoll](pruefung/Lauf.txt) · [Grenzen der Vorhersage](pruefung/grenzen/grenzen.md) · [Vorstudie I1.12](../x6_scale_i1_reaktionskanal_v1_0/README.md) · [Lizenz](../../../../LICENSE) · [Hinweis](../../../../NOTICE)
