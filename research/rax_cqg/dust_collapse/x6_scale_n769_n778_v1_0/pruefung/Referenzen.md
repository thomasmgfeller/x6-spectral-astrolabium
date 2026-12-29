# Reproduktion der Vorläufer

Am 29.12.2026 unter Linux mit CPython 3.12.16 aus [Revision 260ea71d](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/260ea71d9a1c132382de91fbb5b644ddb3e90991/research/rax_cqg/dust_collapse) geprüft. Jedes Verzeichnis wurde getrennt aus Git exportiert. Beide Prüfsummenlisten stimmten jeweils, und die entpackten Prüfdateien waren bytegleich mit dem jeweiligen Verzeichnis `pruefung`. Alle vier Originalprüfer endeten mit Status 0. Dies reproduziert die Vorläufer und ersetzt keine unabhängige Überprüfung ihrer Interpretation.

| Paket | Einträge der äusseren Liste | Reproduzierter Befund |
|---|---:|---|
| N579–618 | 23 | Vier Programme, darunter die Vorschlagsgesetze und die Grenze von 111 gestützten Kontakten |
| N739–748 | 21 | 1 296 Viererwörter, vier Bijektionen auf je 210 Orten, bei festem W acht negative Beiträge zu X und zwölf positive zu Y |
| N749–758 | 25 | 201 fixierte Orte, 4 474 Relationen, 2 592 zugelassene Einzelfolgen, N753 STOP |
| N759–768 | 23 | 210 Vergangenheiten je Ordnung, 512 Teilmengen, 45 Ablesepaare, 64 Kanalauswahlen, N763 STOP, N764–766 NOT_RUN |

## SHA-256 der Referenzarchive

```text
c813c85f440448fab976be05a91def152746a01cd425ef55217324804ac39c48  X6_SCALE_N579_N618_Pruefpaket.zip
baaa3dc23feac1e70d2f2ab5d544b13ad6128e77ff21d26cbd778c8f3a652f07  X6_SCALE_N739_N748_Pruefpaket.zip
d640cf4376d9476006c5aa6ec1bfedca2fa2c81c2ce5f954980c1fb2311f0c8c  X6_SCALE_N749_N758_Pruefpaket.zip
d900ebc6cd33baab6a9c6a3b11a4fc838cd5ddd52989de8603f6bf177d5c789a  X6_SCALE_N759_N768_Pruefpaket.zip
```

## Wiederholung ab Repository-Wurzel mit Bash

```bash
set -euo pipefail
base=260ea71d9a1c132382de91fbb5b644ddb3e90991
for p in research/rax_cqg/dust_collapse/x6_scale_n{579_n618,739_n748,749_n758,759_n768}_v1_0; do
  t=$(mktemp -d)
  git archive "$base:$p" | tar -xf - -C "$t"
  (
    cd "$t"
    sha256sum -c --quiet SHA256SUMS
    wc -l SHA256SUMS
    sha256sum *_Pruefpaket.zip
    unzip -qq *_Pruefpaket.zip
    diff -qr pruefung X6_SCALE_*/
    cd X6_SCALE_*/
    sha256sum -c --quiet SHA256SUMS
    python3 -IBS verify.py
  )
done
```

## Welche Gewichte sind tatsächlich angegeben?

[N616–617](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/260ea71d9a1c132382de91fbb5b644ddb3e90991/research/rax_cqg/dust_collapse/x6_scale_n579_n618_v1_0/pruefung/auswahl.py) prüfen für t aus {0, 1/14, 2/7} je 512 Vorschläge und 19 Paare verfügbarer Zweigmengen. Ein bestimmter Einervorschlag hat bei jedem t in der Familie die Wahrscheinlichkeit (1/3)(2/3)⁸ = 256/19683 pro Versuch. Alle neun zusammen haben 768/6561. Bei n minimal belegten Zweigen je Seite werden n² der Einervorschläge akzeptiert. Ablehnungen und Mehrfachvorschläge gehören zum selben Versuchsgesetz. Der Nachweis der Normierung auf Vorschlägen liefert noch kein unbedingtes Einzelgeburtengesetz auf Kausalordnungen.

**Bereits in N610 dokumentierte Berichtigung.** In [N565](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/260ea71d9a1c132382de91fbb5b644ddb3e90991/research/rax_cqg/dust_collapse/x6_scale_n539_n578_v1_0/pruefung/Herleitung.md) ist die bedingte Wahrscheinlichkeit des Profils 111 auf einer festen Seite bei K = 3 zweimal mit 5/14 angegeben. Richtig ist 9/28. In der gleichverteilten Referenz wählt man je einen von drei Partnern für jeden der drei Zweige, also 27 von 84 Teilmengen. Auch die publizierte Bahnformel ergibt M + (V+S)/2 = t + (4/7 − 2t + 1/14)/2 = 9/28. Der Term 5/14 + t für die andere Bahn P bleibt korrekt. N617 prüft bereits den richtigen Wert 9/28. Die Abweichung berührt keine Einervorschläge. Die historischen Dateien bleiben unverändert.
