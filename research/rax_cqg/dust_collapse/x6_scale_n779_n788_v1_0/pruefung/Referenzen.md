# N779–788 · Reproduktion der Vorarbeiten

Basis [#681](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/681), [Quellstand](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/86f6638b43e9e4c2306277b1280b9bc206317405/research/rax_cqg/dust_collapse) einschliesslich [CST-DUST-MC-001 §2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/86f6638b43e9e4c2306277b1280b9bc206317405/research/rax_cqg/dust_collapse/model_contract_v0_1/CONTRACT.md). Variante II, Λ = 0 vorgegeben. Die offenen Modellanforderungen und P3 HOLD bleiben bestehen.

## Umfang und Ergebnis

Sechs getrennte temporäre Kopien, Linux, Python 3.12.16. Beide SHA-256-Listen je Block bestanden. Die entpackten Prüfbäume waren dateiweise identisch mit den jeweiligen Quellbäumen `pruefung/`. Alle sechs Originalprüfer aus den ZIPs liefen mit Exitcode 0. Die Spalte „Einträge“ zählt die äusseren und inneren Manifestzeilen.

| Prüfbaum | Einträge | SHA-256 des ZIP |
|---|---:|---|
| [N579–618](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/86f6638b43e9e4c2306277b1280b9bc206317405/research/rax_cqg/dust_collapse/x6_scale_n579_n618_v1_0/pruefung) | 23 / 17 | `c813c85f440448fab976be05a91def152746a01cd425ef55217324804ac39c48` |
| [N659–698](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/86f6638b43e9e4c2306277b1280b9bc206317405/research/rax_cqg/dust_collapse/x6_scale_n659_n698_v1_0/pruefung) | 24 / 18 | `5c8cb45f007b8729116ee20841aa5794420baae3c92270193080b9af8c8555c4` |
| [N699–738](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/86f6638b43e9e4c2306277b1280b9bc206317405/research/rax_cqg/dust_collapse/x6_scale_n699_n738_v1_0/pruefung) | 24 / 18 | `1d318988e08a9743765dd372000e52402ea64aa48b338c77d427fb121378104b` |
| [N749–758](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/86f6638b43e9e4c2306277b1280b9bc206317405/research/rax_cqg/dust_collapse/x6_scale_n749_n758_v1_0/pruefung) | 25 / 19 | `d640cf4376d9476006c5aa6ec1bfedca2fa2c81c2ce5f954980c1fb2311f0c8c` |
| [N759–768](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/86f6638b43e9e4c2306277b1280b9bc206317405/research/rax_cqg/dust_collapse/x6_scale_n759_n768_v1_0/pruefung) | 23 / 17 | `d900ebc6cd33baab6a9c6a3b11a4fc838cd5ddd52989de8603f6bf177d5c789a` |
| [N769–778](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/86f6638b43e9e4c2306277b1280b9bc206317405/research/rax_cqg/dust_collapse/x6_scale_n769_n778_v1_0/pruefung) | 20 / 14 | `29bd44f43e1974fed0b470c2c4235256d116a2264ba57f57548b3af6c4bcb5c9` |

## Für den Vergleich relevante Befunde

* N610, N616–617 (`auswahl.py`). Für t = 0, 1/14 und 2/7 je 512 Vorschläge. Bedingt auf drei Vorschlagskanten hat jede Seite das Profil (1,1,1) mit Wahrscheinlichkeit 9/28. Gemeinsame perfekte Paarung hat bedingt die Wahrscheinlichkeit t. Bei 19 Paaren gleich grosser, nichtleerer Restmengen prüft der Code die Annahme ganzer nichtleerer Teilpaarungen. Ein bestimmter Einzelvorschlag hat Gewicht 256/19683. Die Wartezeitrechnung setzt frische Ziehungen nach Annahme und Ablehnung voraus. Der Nachweis für das gesamte Intervall und das Gesetz abgeschlossener Runden gehören zu N780.
* N689–698 (`verify.py`). 2 258 074 beschriftete Zustände ergeben 66 092 Klassen einschliesslich Stopp, davon 775 blockiert, 203 mit späterem Verlust und 65 114 mit Gewinnstrategie. Diese Analyse der deterministischen Auswahl verwendet die Paarbelegung. Sie liefert kein Wahrscheinlichkeitsmass für die Endklassen.
* N709–714 (`partner.py`). Bei frischen gleichverteilten Paarungen ergeben sich nach zwei Runden 6, 18 und 12 Fälle unter 36 geordneten Folgen. Nach drei Runden ab leerer Matrix zählt J für 12 von 216 Folgen. Das ergibt 1/18 unter der dortigen Ziehungsannahme. Die Übertragung auf eine vorgegebene erste Paarung und auf die Vorschlagsregel ist eigens zu begründen.
* N749–758 (`ordnung.py`, `kontrolle.py`). 201 Orte fixiert, 2 592 zulässige Folgen unter 9! Nachordnungen von neun verschiedenen Zusatzkontakten. N753 STOP. Die Vorgabe aller neun Paare entfällt im neuen Fenster von sechs Zusätzen mit Wiederholung.
* N759–768 (`kegel.py`). Im geprüften 210-Orte-Beispiel 4 474 strikte Relationen und je 64 Vorfahren pro Kontakt ohne andere Kontakte darunter. N763 STOP, N764–766 NOT_RUN.
* N769–778 (`pfade.py`, `kontrolle.py`). Die erneute Zählung liefert 2 592 von 362 880. N773 STOP für die strikte CSG-Deutung, N774–777 NOT_RUN. Eine bedingte Endstatistik ändert diesen Beschluss nicht.

Die Reproduktion prüft die publizierten Programme und ihre gespeicherten Prüfwerte. Sie umfasst keine unabhängige Neuentwicklung dieser Programme, keine Messung und keine erneute Freigabe gesperrter Arbeiten.

## Ausführung ab Repository-Wurzel mit Bash

```bash
set -euo pipefail
base=86f6638b43e9e4c2306277b1280b9bc206317405
for d in research/rax_cqg/dust_collapse/x6_scale_n{579_n618,659_n698,699_n738,749_n758,759_n768,769_n778}_v1_0; do
  (
    tmp=$(mktemp -d)
    trap 'rm -rf "$tmp"' EXIT
    git archive "$base:$d" | tar -x -C "$tmp"
    cd "$tmp"
    sha256sum --quiet -c SHA256SUMS
    sha256sum *_Pruefpaket.zip
    wc -l SHA256SUMS
    unzip -qq *_Pruefpaket.zip
    diff -qr pruefung X6_SCALE_*/
    cd X6_SCALE_*/
    sha256sum --quiet -c SHA256SUMS
    wc -l SHA256SUMS
    python3 -IBS verify.py
  )
done
```
