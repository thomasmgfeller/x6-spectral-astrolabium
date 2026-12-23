# X6-SCALE I1.14 · Uhr und Gewicht bei Ereignis 21

**23. Dezember 2026 · Offene Variante A · Interne mathematische Prüfung · P3 HOLD**

Bei festgelegter Paarregel kann Ereignis 21 seine Uhr und sein Gewicht aus der eigenen Vergangenheit bestimmen. Seine direkten Eltern 19 und 22 können die neun Vorgängeruhren, die Gewichte bei 16 und 19, die Anfangsreaktionen bei 0 und 1 und das Signal von 2 weitergeben. Der [Rechner](pruefung/ort21.py) benötigt keine Tabellenwerte für Ereignis 21.

Bei freier Wahl der Eltern der beiden Enden kann dieselbe Vergangenheit von 21 zwei verschiedene Gewichte verlangen. Die frühen Felder bleiben kalibriert. Der Nachweis liefert keine autonome Auswahl von $w_{16}$ und $w_{19}$. Eine unabhängige Replikation steht aus.

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_gewicht_21_v1_0/) · [Interaktiver Rechner](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_gewicht_21_v1_0/X6_SCALE_I1_14.html) · [Forschungsbericht](X6_SCALE_I1_14.pdf) · [Prüfpaket](X6_SCALE_I1_14_Pruefpaket.zip) · [Herleitungen und Quelltexte](pruefung/README.md)

## Ergebnisse

### Unter festgelegten Anschlüssen

Die [Herleitung](pruefung/Herleitung.md) reduziert die Reaktionen auf zwei lineare Gleichungen für $q=w_{21}$ und das Gewicht $r$ je gemeinsamem Kind.

$$
Bq+Dr=-C, \qquad -G_{21}q+Mr=-bHX.
$$

Die Determinante $BM+DG_{21}$ bleibt in allen sechs untersuchten Parameterbereichen von null getrennt. Der Rechner nutzt die Reaktionsgleichung bei 18 als Modellwissen. Zwischen 18 und 21 gibt es keinen gerichteten Weg. Ohne diese zusätzliche Gleichung lässt das [geprüfte Teilsystem](pruefung/Kegel.md) ein offenes Intervall von Gewichten bei 21 zu.

- 180 Vorwärtsläufe prüfen 6 120 Gleichungen und beide Schnittbilanzen.
- Die Intervallrechnung begrenzt den Abstand des neu berechneten Gewichts zum exakten Referenzwert auf weniger als 3,41 · 10⁻²⁵.
- Die 216 wählbaren Eingaben des interaktiven Rechners dienen der gesonderten Kontrolle der Rechnung bei 21.

### Bei freier Elternwahl

Die [beiden Gegenproben](pruefung/Gegenprobe.md) halten alle Felder der strikten Vergangenheit und die Uhr bei 21 exakt gleich. Im ersten Vergleich tragen beide Enden je die Hälfte des Endgewichts. 72 Gleichungen koppeln die beiden stationären Lösungen über gleiche Gewichte bei 16 und 19. Der Abstand ihrer Gewichte bei 21 ist grösser als 5,34115 · 10⁻⁸. Damit verfehlt jede gemeinsame Vorhersage mindestens eine Lösung um mehr als 2,67057 · 10⁻⁸.

Im zweiten Vergleich mit 37 Gleichungen gelten die exakten Referenzgewichte bei 16 und 19. Die beiden Enden tragen ungleiche Anteile in einem für beide Lösungen gemeinsamen Verhältnis. Auch hier unterscheiden sich die Gewichte bei 21. Die Gegenproben erlauben Anschlüsse ausserhalb der Paarregel. Sie zeigen keine Rückwirkung aus der Zukunft.

## Reproduktion

Das [ZIP](X6_SCALE_I1_14_Pruefpaket.zip) entpacken und im Ordner **X6_SCALE_I1_14** mit Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

Die Standardbibliothek genügt. Das Programm kontrolliert 346 SHA-256-Werte und wiederholt die Rechnung einschliesslich der Vorstufen. Die [Prüfsummen der Veröffentlichung](SHA256SUMS) und die [Prüfsummen der Leseansicht](pruefung/SHA256SUMS) gelten separat. Beide Listen lassen sich jeweils in ihrem Verzeichnis mit **sha256sum -c SHA256SUMS** prüfen.

[Prüfprotokoll](pruefung/Lauf.txt) · [Vorstudie I1.13](../x6_scale_i1_schnittbilanzen_v1_0/README.md) · [Lizenz](../../../../LICENSE) · [Hinweis](../../../../NOTICE)
