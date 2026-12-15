# CST-DUST · Der fehlende Nettostrom bei Ereignis 7

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_nettostrom_v0_1/) · [Prüfbericht mit Regler](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_nettostrom_v0_1/pruefung/X6_Nettostrom.html) · [Herleitung](pruefung/Nachweis.md) · [Prüfpaket herunterladen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_nettostrom_v0_1/X6_Nettostrom_Pruefpaket.zip)

**15. Dezember 2026.** Die [Randprognose aus #537](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/537) zeigte, dass bei unveränderter Vorgeschichte eine zusätzliche Reaktion von mehr als 0,201 nötig ist. Jetzt bestimmen wir den erforderlichen Wert aus der Zeitbilanz ausserhalb der Kette 7 bis 10. Die Auslese verwendet 16 Uhren und 10 Gewichte bis einschliesslich Ereignis 7. Die späteren Zeiten und Zielgewichte bleiben dabei verborgen.

## Was die Bilanz bestimmt

Verschiebt man die vier Modelluhren gemeinsam, heben sich die Beiträge aller inneren Paare auf. Den verbleibenden Strom δ erhält man aus den Reaktionen an 0, 1, 2 und am zweiten Ausgang T sowie aus den Stellerkräften. Bei der gewählten Vorzeichenkonvention muss die neue Gegenkraft an 7 den Wert −δ haben.

| Referenzgeschichte aus [#527](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/527) | N25 | N26 |
| --- | ---: | ---: |
| Schwelle für ein positives Gewicht bei 8 | 0,201039295055 | 0,201750253374 |
| Erforderlicher Nettostrom δ | 0,212961043814 | 0,213664487471 |
| Rekonstruiertes Gewicht bei 8 | 0,003305006665 | 0,003302924183 |
| Rekonstruiertes Gewicht bei 9 | 0,004021375961 | 0,004121278169 |

**Wo die physikalische Erklärung offenbleibt.** Der Nettostrom ist eine dimensionslose Reaktion der diskreten Wirkung auf eine Zeitverschiebung. Die frühen Werte stammen aus stationären Modelllösungen. Eine autonome Quelle aus den Anfangsdaten und die Identifikation mit einem messbaren Energie- oder Materiestrom bleiben offen.

## Zwei Grenzen des untersuchten Randgesetzes

- Der Abstand zwischen 0 und 7 ist in N25 grösser als in N26. Der benötigte Strom ist kleiner. Eine gemeinsame monoton nicht fallende Funktion allein dieses Abstands kann daher beide Fälle auch mit gemeinsamer Vorspannung nicht treffen.
- Selbst bei bereitgestelltem Strom an 7 scheitert die gemeinsame lineare Kopplung der beiden Abweichungen von Takt und Gewicht an den drei Gliedern. Die Determinante müsste verschwinden. Mit den alten Werten beträgt sie rund −0,189759 in N25 und −0,127980 in N26. Der Ausschluss gilt auch bei Kreuztermen und unterschiedlichen Steifigkeiten für Takt und Gewicht.

**P3 bleibt auf HOLD.** Der Ausschluss setzt die unveränderten frühen Referenzwerte und die angegebenen lokalen Kraftgleichungen voraus. Die neu gelösten Zustände aus [#536](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/536) und #537 bleiben davon unberührt.

## Prüfungen und Reproduktion

In 52 Fällen stimmt die frühe Auslese mit der direkten Schnittrechnung überein. Die Fälle umfassen zwei Referenzgeschichten, 40 Nullkontrollen, acht vorgegebene Lasten und zwei neu gelöste Geschichten mit Hilfsuhr. Zwölf Nullkontrollen überschreiten die Stellgrenze und bleiben als verworfene Fälle gekennzeichnet.

Lean 4.24.0 und Mathlib prüfen 59 neue Sätze einschliesslich der gerundeten Bilanzen. Python prüft die konkreten Intervallgrenzen mit rationaler Arithmetik.

- [Schnitt und Erhaltung](pruefung/X6Strom/Schnitt.lean) · [Nebenast](pruefung/X6Strom/Nebenast.lean) · [Hilfsuhr](pruefung/X6Strom/Traeger.lean) · [Kopplung](pruefung/X6Strom/Kopplung.lean) · [Zahlenprüfung](pruefung/X6Strom/Zahlen.lean)
- [Frühe Messpakete](pruefung/Eingaben.json) · [Auslese](pruefung/Strom.json) · [Kontrollrechnung](pruefung/Kontrolle.json) · [Neue Zustände](pruefung/Quellen.json)
- [Anleitung](pruefung/README.md) · [Prüflauf](pruefung/Prueflauf.txt) · [Axiome](pruefung/Axiome.txt) · [Prüfsummen der Veröffentlichung](SHA256SUMS) · [Prüfsummen im Paket](pruefung/SHA256SUMS)

Im Ordner `pruefung/` oder nach dem Entpacken in `X6_Nettostrom/` mit Elan, Git und Python 3.12 ausführen.

```sh
lake update
lake exe cache get
lake env python3 -I -B -S verify.py --full --jobs 3
```

SHA-256 des Archivs `b5f06534cbe2662b5e99e6b21bfc05ccd518df8747185e46842717588d5d5631`
