# N799–808 · Prüfung der Vorarbeiten

[PR #683](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/683) · [Basis d17671c759d31d4f32640ee73908f8ce943aa566](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/d17671c759d31d4f32640ee73908f8ce943aa566/research/rax_cqg/dust_collapse) · [CST-DUST-MC-001 §2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d17671c759d31d4f32640ee73908f8ce943aa566/research/rax_cqg/dust_collapse/model_contract_v0_1/CONTRACT.md)

Variante II, Λ = 0 vorgegeben. P3 HOLD und die offenen Modellanforderungen bleiben bestehen. Neun isolierte Archivprüfungen unter Linux mit Python 3.12.16. Alle 18 SHA-256-Listen bestanden, jeder entpackte Prüfbaum war byteweise identisch mit dem zugehörigen Verzeichnis im Quellstand. Alle neun Originalprüfer liefen mit Exitcode 0. Die Eintragszahlen beziehen sich auf die äussere und innere Prüfsummenliste. Die Wiederholung der Originalprogramme ist eine Reproduktion ihrer gespeicherten Werte. Sie ersetzt keine unabhängige Neuentwicklung der neun Prüfungen.

| Prüfbaum | Einträge | SHA-256 des ZIP |
|---|---:|---|
| [N579–618](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/d17671c759d31d4f32640ee73908f8ce943aa566/research/rax_cqg/dust_collapse/x6_scale_n579_n618_v1_0/pruefung) | 23 / 17 | `c813c85f440448fab976be05a91def152746a01cd425ef55217324804ac39c48` |
| [N619–658](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/d17671c759d31d4f32640ee73908f8ce943aa566/research/rax_cqg/dust_collapse/x6_scale_n619_n658_v1_0/pruefung) | 24 / 18 | `8d0be9558906e04689ef45441cde122c72410cbe7876b44411faab10cb0e9192` |
| [N659–698](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/d17671c759d31d4f32640ee73908f8ce943aa566/research/rax_cqg/dust_collapse/x6_scale_n659_n698_v1_0/pruefung) | 24 / 18 | `5c8cb45f007b8729116ee20841aa5794420baae3c92270193080b9af8c8555c4` |
| [N699–738](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/d17671c759d31d4f32640ee73908f8ce943aa566/research/rax_cqg/dust_collapse/x6_scale_n699_n738_v1_0/pruefung) | 24 / 18 | `1d318988e08a9743765dd372000e52402ea64aa48b338c77d427fb121378104b` |
| [N749–758](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/d17671c759d31d4f32640ee73908f8ce943aa566/research/rax_cqg/dust_collapse/x6_scale_n749_n758_v1_0/pruefung) | 25 / 19 | `d640cf4376d9476006c5aa6ec1bfedca2fa2c81c2ce5f954980c1fb2311f0c8c` |
| [N759–768](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/d17671c759d31d4f32640ee73908f8ce943aa566/research/rax_cqg/dust_collapse/x6_scale_n759_n768_v1_0/pruefung) | 23 / 17 | `d900ebc6cd33baab6a9c6a3b11a4fc838cd5ddd52989de8603f6bf177d5c789a` |
| [N769–778](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/d17671c759d31d4f32640ee73908f8ce943aa566/research/rax_cqg/dust_collapse/x6_scale_n769_n778_v1_0/pruefung) | 20 / 14 | `29bd44f43e1974fed0b470c2c4235256d116a2264ba57f57548b3af6c4bcb5c9` |
| [N779–788](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/d17671c759d31d4f32640ee73908f8ce943aa566/research/rax_cqg/dust_collapse/x6_scale_n779_n788_v1_0/pruefung) | 27 / 21 | `69b9f74143adde4b4495ffd411cd6e030c8bd12b83fb0868b56bb5002b0fdb47` |
| [N789–798](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/d17671c759d31d4f32640ee73908f8ce943aa566/research/rax_cqg/dust_collapse/x6_scale_n789_n798_v1_0/pruefung) | 26 / 20 | `1c0c9433e70b32590e96bca3594822e88e388ea81643b9b1599c3fe7d5225f7c` |

## Ergebnisse mit direktem Bezug zur Leitfrage

* **N599–608, N610 und N614–618.** Die beiden vorbereiteten X/Y-Aktivierungen in `traeger.py` besitzen im gewählten Hilfsmodell eine negative Änderung der potentiellen Energie. Reserven, Kennlinien und Startbewegung sind vorgegeben. Der folgende Test mit einzelnen X bei r = 1,8 ist ein anderer Aufbau. Hier liefert `auswahl.py` x★ ≈ 2,670704591 und m ≈ 43,187631877. Die Lastspitze beträgt nach 111 ausgeglichenen Einsätzen 24 689,409410 und nach dem 112. Einsatz 25 391,485971. Bei der Grenze 25 000 sind 37 Einsätze je Zweig möglich. In der Vorschlagsfamilie ist die bedingte einseitige Wahrscheinlichkeit des Profils 111 bei drei Kanten 9/28. Die gemeinsame perfekte Paarung hat dabei die bedingte Masse t. Die Annahmevorschrift steht in N616 ausdrücklich als Zusatzannahme.
* **N619–630.** Die Zählerregel ist bereits vollständig ausgezählt. In `info.json` stehen 704 erreichbare Zustände inklusive Stopp und 360 448 Abfragen. Die 3 552 Annahmen zerfallen in 1 998 Einzel-, 1 332 Doppel- und 222 Dreierangebote. Es sind ungewichtete Fallzahlen. N801 prüft zusätzlich die energetischen Diagnosen gegen diese Referenz. Nach `ordnung.py` ist ein zweiter unvergleichbarer Kontakt an denselben Eltern ebenso frei stationär wie an zwei unbenutzten Zweigen, bei gehaltenen alten Zeiten.
* **N639–648.** `dynamik.py` prüft die drei vorgegebenen Folgen mit keinem, einem und zwei gemeinsamen Zweigen. Gerundet ergeben sich dV = −624,323531808 je Kontakt, α = −629,986692825 und β = 1,696125862. Die Schaltenergien am Ausgang sind 1 257,581133925, 1 255,885008063 und 1 254,188882201. Für alle drei Fälle gilt α + 4β < 0. Je elf Prüfpunkte pro Rampe ergänzen die analytische Durchgangsbedingung N645. Die Kennlinien sind der jeweiligen Folge angepasst. Bleibt die Gegenkraft auf die disjunkte Folge eingestellt, ändert der Fehlanschluss 12 beziehungsweise 24 Reaktionen.
* **N679–688 und N698.** In `speicher.py` unterscheiden fünf benannte r-Reaktionen alle 704 Zählerzustände. Vier feste Abfragen erreichen 482 verschiedene Ausgaben. Der Zuwachs je Einsatz ist am r etwa 37,603669331. Diese Rekonstruktion aus Nachfolgerbeiträgen liefert noch keine rechtzeitige Nachricht. Die deterministische Wahlprüfung umfasst 66 092 Klassen mit 775 sofort blockierten Klassen einschliesslich des leeren Starts. N698 beendet den autonomen Versuch vor der Simulation.
* **N709–714 und N719–728.** Bei frischen gleichverteilten gemeinsamen Paarungen ergeben 12 der 216 Rundentripel die vollständige Belegung J. `wirkung.py` bestätigt für symmetrische Zweige rund 9,159202391 je Kontakt, eine Sattelstelle in Zeit und Gewicht und 1 296 Umbenennungstests. Eine autonome Wahl wurde dort nicht hergeleitet.
* **N749–778.** N750 bestätigt gleiche Enddaten der zwei Einteilungen. N760 prüft die 210 Vergangenheiten je Ordnung. Bei je 64 Vorfahren eines Kontakts gehört kein früherer Kontakt zu seiner Vergangenheit. N772 ergibt 2 592 zulässige unter 362 880 Einzelreihenfolgen bei den dort gewählten Bedingungen. N753, N763 und N773 bleiben STOP. Die jeweiligen gesperrten Folgeschritte bleiben NOT_RUN.
* **N779–798.** Für die fixierte Vorbereitung I und Endränder aus N783 stehen 1/18 für X6 und 4/45 für klassisches sequentielles Wachstum. Unter der Auswahl allein am endlichen Ergebnis aus N793 stehen 1/18 und rund 12,1639 %. N797 ergibt totale Variation null gegenüber drei frischen unabhängigen gleichverteilten Paarungen. Diese Endverteilungen belegen keine physikalische Durchsetzung der Annahmeregel.

## Reproduktion ab der Repository-Wurzel mit Bash

```bash
set -euo pipefail
base=d17671c759d31d4f32640ee73908f8ce943aa566
for d in research/rax_cqg/dust_collapse/x6_scale_n{579_n618,619_n658,659_n698,699_n738,749_n758,759_n768,769_n778,779_n788,789_n798}_v1_0; do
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
    ulimit -v 2097152
    timeout 600 python3 -IBS verify.py
  )
done
```
