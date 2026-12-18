# CST-DUST · Randzustand und Reichweite der Modelluhr

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_randzustand_v0_1/) · [Interaktiver Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_randzustand_v0_1/X6_Randzustand.html) · [Prüfpaket als ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_randzustand_v0_1/X6_Randzustand_Pruefpaket.zip) · [Offline nachrechnen](pruefung/README.md)

**18. Dezember 2026 · Anschluss an [#561](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/561) · P3 offen**

## Wie weit trägt die Eichung an Ereignis 9?

Jeder Verlauf erhält bei 9 eine eigene Eichung. Die Uhr schätzt danach jede Zeitspanne aus den mechanischen Signalen des jeweiligen Kontakts. Die Feldzeit wird erst zum Vergleich aufgedeckt. Hinter 10 werden die zusätzlichen Orte X₁ bis X₈ als Kette mit jeweils einem direkten Vorgänger angefügt.

| Modellvariante | Bei 10 im 2-%-Band | Bei X₁ im 2-%-Band |
| --- | ---: | ---: |
| Zwei gespeicherte Werte, Feder 4H, bisherige Zusatzträgheit | 15/15 | 0/15 |
| Zwei gespeicherte Werte, Feder 4H, keine Zusatzträgheit | 15/15 | 0/15 |
| Freier Rand, bisherige Zusatzträgheit | 0/15 | 0/15 |
| Freier Rand, keine Zusatzträgheit | 15/15 | 15/15 |

Bei der freien Regel ohne Zusatzträgheit bleiben alle 15 Fälle bis X₆ im Band. Die grösste obere Fehlergrenze beträgt dort 1,934 %. Bei X₇ liegt Fall Z zwischen 2,0058 % und 2,0110 %. Bei X₈ würde der Messimpuls in allen 15 Fällen beide Zeigerpaare umkehren. Der Versuch stoppt vor dem Impuls. Es gibt keinen gültigen achten Messwert. Am Antriebsrad sind dann noch über 58 von 64 Energieeinheiten verfügbar.

Die Hüllen umfassen unabhängige Lasten zwischen −10⁻⁶ und +10⁻⁶ an jedem Kontakt. Die 15 gewählten Präparationen sind Modellfälle. Die Speicherregel, die Kontrolle ohne Zusatzträgheit und die längere Kette wurden nacheinander anhand der jeweiligen Vorbefunde gewählt. Der [Nachweis](pruefung/Nachweis.md) legt die Reihenfolge und die Voraussetzungen der Schranken offen.

## Was bleibt von der Endkraft?

Die [Vorstudie](../p3_eingangsregel_v0_1/) setzte die Endkraft von aussen. Für vier geprüfte Anfangszustände kann keine Endkraft an 10 die frühere freie Zeitgleichung an 9 wiederherstellen, wenn die beiden Schritte 8 und 9 bereits durch ihre Eingänge festgelegt sind. Die lokale Speicherregel ist eine zusätzliche Modellannahme. Die physikalische Zuordnung der Modellzeit und die Freigabe von P3 bleiben offen.

## Nachrechnung

Das Archiv enthält [599 Dateien](pruefung/), davon 551 unverändert aus #561. Im entpackten Verzeichnis X6_Randzustand genügen CPython 3.12 und die Standardbibliothek. Der zweite Aufruf prüft zusätzlich die gesamte Kette der Vorstudien.

~~~sh
python3 -I -B -S verify.py
python3 -I -B -S verify.py --with-base --jobs 4
~~~

- [Versuchsplan](pruefung/Plan.json) · [Speicherregel](pruefung/Anschluss.json) · [Zusatzereignis](pruefung/Fortsetzung.json) · [Kontrolle](pruefung/Kontrolle.json) · [Dauerprüfung](pruefung/Dauer.json)
- [Feldbilanzen](pruefung/bilanzen.py) · [Rückstellung](pruefung/passiv.py) · [Fortsetzung](pruefung/fort.py) · [Reichweite](pruefung/reichweite.py) · [Zeigergrenze](pruefung/horizont.py)
- [Gerätevergleich](pruefung/daten/Nachfolger.json) · [Reichweite](pruefung/daten/Reichweite.json) · [Anzeigen](pruefung/daten/Reichweite_Anzeigen.json) · [Schranken](pruefung/daten/Zeigergrenze.json)
- [Prüflauf](pruefung/Prueflauf.txt) · [Prüfsummen](SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)

GitHub Pages setzt die drei Teile zum oben verlinkten Originalarchiv zusammen. Im Studienordner des Repositorys lässt sich dasselbe Archiv auch lokal wiederherstellen.

~~~sh
sha256sum -c SHA256SUMS
cat X6_Randzustand_Pruefpaket.zip.00[123] > X6_Randzustand_Pruefpaket.zip
echo '59e97c21a8a96c041b3349675ac37bfd1b07179533b5a2f52fdb97f1a0bbe524  X6_Randzustand_Pruefpaket.zip' | sha256sum -c -
~~~
