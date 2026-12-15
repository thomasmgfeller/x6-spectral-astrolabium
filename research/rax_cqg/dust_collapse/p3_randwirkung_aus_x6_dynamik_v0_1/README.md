# CST-DUST · Randwirkung aus der X6-Dynamik

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_randwirkung_aus_x6_dynamik_v0_1/) · [Vollständiger Prüfbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_randwirkung_aus_x6_dynamik_v0_1/pruefung/X6_Randwirkung.html) · [Mathematische Herleitung](pruefung/Nachweis.md) · [Prüfpaket herunterladen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_randwirkung_aus_x6_dynamik_v0_1/X6_Randwirkung_Pruefpaket.zip)

**15. Dezember 2026.** Was fehlt, wenn zwei Teile einer kausalen Geschichte getrennt ausgewertet werden? Die endliche Wirkung bestimmt eine exakte Korrektur. Sie erfasst auch Paare auf derselben Seite, sobald Zwischenereignisse auf der anderen Seite die Schichtgewichte ändern. Bei Abtrennung der vier Ereignisse mit Gewicht null betrifft dies in N25 und N26 jeweils elf Paare. Ihr geometrischer Beitrag beträgt jeweils +7.

## Reaktion auf einen Gewichtstausch

Der Test erhöht das Gewicht bei 8 und senkt jenes bei 9 um denselben Betrag. Ist diese Variation frei, gilt für die Steigung der normierten Wirkung im geprüften Zeitbereich beider Ordnungen

$$
\frac{-F_8 + F_9}{2} > \frac{197}{2} = 98{,}5.
$$

Eine rein zukünftige Erweiterung, welche die alten Zielspalten unverändert lässt und keine neuen Vorgänger der alten Ereignisse einführt, kann die fehlende Gegenreaktion innerhalb dieses Bereichs nicht liefern. Derselbe Ausschluss gilt für eine Zusatzwirkung, die den Gewichtstausch nicht erfasst. Die Gewichte sind hier integrierte Dichtegewichte. Eine physikalische Ruhemasse wurde daraus noch nicht bestimmt.

| Gegenprobe an den beiden Referenzlösungen | N25 | N26 |
| --- | ---: | ---: |
| Steigung beim Tausch in Arbeitseinheiten | +521,234 | +500,041 |
| Infimum des grössten Betrags der drei Gewichtsreste nach Einfügung eines Ereignisses bei festen Altdaten | zwischen 54,540719 und 54,540720 | zwischen 53,652295 und 53,652296 |

Die [geometrische Vergleichsrechnung](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_randwirkung_aus_x6_dynamik_v0_1/pruefung/X6_Randwirkung.html#s6) leitet die beiden Anschlussgleichungen unter Voraussetzung einer Lorentzmetrik und der Einstein-Hilbert-Wirkung her. Die Zuordnung der diskreten Randdaten zu dieser Geometrie bleibt offen. **P3 bleibt auf HOLD.**

## Prüfung und Reproduktion

- [Sieben Lean-Module](pruefung/X6Rand/) mit 65 Sätzen, darunter die [Verklebungsformel](pruefung/X6Rand/Verklebung.lean), die [Schranken am Ausgang](pruefung/X6Rand/Ausgang.lean) und die [Anschlussgleichungen](pruefung/X6Rand/Anschluss.lean).
- [Axiomenprotokoll](pruefung/Axiome.txt), [Volltest](pruefung/Prueflauf.txt) und [Anleitung](pruefung/README.md). Python prüft die Eingaben, 55 Schnitte, die [Randantworten](pruefung/Randantwort.json) und die [Einfügung eines Ereignisses](pruefung/Einfuegung.json) separat.
- [Prüfsummen der Veröffentlichung](SHA256SUMS) und [Prüfsummen des entpackten Pakets](pruefung/SHA256SUMS). Das ZIP enthält das Ausgangsarchiv aus [#532](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/532) unverändert. Die Referenzlösungen stammen aus [#527](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/527). Der Vergleich mit vorgegebener Randgeometrie steht in [#531](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/531).

Für den vollständigen Lauf mit Elan, Git und Python 3.12 oder 3.13 im Verzeichnis `pruefung/` oder im entpackten Ordner `X6_Randwirkung/` starten.

```sh
lake update
lake exe cache get
lake env python3 -I -B -S verify.py --full
```

SHA-256 des Prüfpakets ist `66580e3e1b58779e9e4d05b977f6a39fc2ebbfcb66ba2532fc1e4479e54c04fb`.
