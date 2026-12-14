# Autonomie 4 · Anfangsgesetz und drei Reaktionen

**CST-DUST · N25 und N26 · 14. Dezember 2026 · P3 bleibt auf HOLD**

[Interaktiver Prüfbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_autonomie_anfangsgesetz_v0_1/X6_Autonomie_Schritt_4.html) · [Mathematischer Nachweis](Nachweis.md) · [Prüfpaket](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_autonomie_anfangsgesetz_v0_1/X6_Autonomie_Schritt_4_Pruefpaket.zip) · [SHA-256](SHA256SUMS) · [Staubkollaps](../README.md)

## Können die beiden frühen Zeitabstände dieselbe Kopplung haben?

In diesem Versuch steht das Stellwort W vor dem Start fest. Die geprüfte Zusatzwirkung gewichtet die Quadrate der beiden frühen Zeitabstände gleich. Bei Einheitskopplung erfüllt sie die notwendige Schranke aus [Schritt 3](../p3_autonomie_startregel_v0_1/README.md). Zwei weitere Bilanzen stellen widersprüchliche Anforderungen an die gemeinsame Kopplung. Damit scheitert die untersuchte quadratische Wirkung für jeden reellen Wert.

Für die beiden speziellen Impulsvorgaben aus Schritt 3 müssen alle drei Reaktionen gleichzeitig von den internen Reaktionen des Anfangs abweichen. Die 456 Gitterzeilen ergeben zusammen mit den beiden Ordnungen 912 Kombinationen. Jede der beiden Zeitwurzeln bei 18 wurde berücksichtigt.

| Ereignis | Notwendige Änderung in Modelleinheiten |
|---|---|
| 0 | Abnahme um mehr als 4,71 |
| 1 | Zunahme um mehr als 8,60 |
| 2 | Abnahme um mehr als 2,06 |

Diese Einzelgrenzen gelten für die beiden genannten Impulsvorgaben. Im erweiterten Impulsbereich mit Beträgen bis 10⁻⁷, K ≥ 2²¹ und 0 ≤ W ≤ 4096 ist eine Korrektur an nur einem Platz ebenfalls ausgeschlossen. Der Nachweis enthält die übrigen Modellvoraussetzungen und die zusätzlichen Grenzen bei verschwindender Summe. Eine autonome Fortsetzung bleibt offen.

## Reproduktion

Im ausgecheckten Studienordner mit CPython 3.12 oder 3.13 ausführen. Die Grundprüfung benötigt nur die Standardbibliothek. Die optionale Gegenprobe und der Anzeigetest verwenden Node.js 24.

```sh
sha256sum -c SHA256SUMS
python3 -B verify.py --quick
python3 -B verify.py
python3 -B verify.py --full --node
```

Der Schnelltest kontrolliert die drei Prüfsummen und vergleicht Bericht und Nachweis mit den Kopien im ZIP. Der Standardlauf erzeugt die Starttabelle und drei Ergebnisdateien erneut und vergleicht sie byteweise. Der Volltest rechnet zusätzlich die Zeitintervalle und alle fünf Ergebnisdateien von Schritt 3 nach. Die Option `--node` vergleicht die zwölf Paare abgerundeter Schranken über eine separate ganzzahlige Rechnung und prüft 141 Reglerstellungen. Beide Rechenwege verwenden dieselben Zeitintervalle. Die Kontrolle ist intern.

Das Originalpaket enthält alle Eingaben, die unveränderte Vorstudie, Quellcode, genaue Brüche und Lizenzhinweise. Nach dem Entpacken funktionieren die Reproduktionsbefehle ohne `--quick` auch im Ordner `X6_Autonomie_Schritt_4`. Es wird keine Netzwerkverbindung benötigt.
