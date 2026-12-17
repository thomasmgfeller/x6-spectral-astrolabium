# CST-DUST · Endkraft und Randbewegung

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_endkraft_v0_1/) · [Interaktiver Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_endkraft_v0_1/pruefung/X6_Endkraft.html) · [Prüfpaket herunterladen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_endkraft_v0_1/X6_Endkraft_Pruefpaket.zip) · [Reproduktion](pruefung/README.md)

**17. Dezember 2026 · Anschluss an [#551](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/551) · P3 HOLD**

Kann eine einzige Funktion B(U₁₀) die in der Impulsregel benötigte Endkraft liefern? Für jede der acht Präparationen werden drei Einzellasten an 8, 9 und 10 so gewählt, dass sie dieselbe Auslenkung des Endfelds erzeugen. Die dazu erforderlichen Kräfte liegen bei 0 < |ΔU₁₀| ≤ 10⁻⁶ in getrennten Bereichen. Im Beispiel N25 mit W = 2042 und ΔU₁₀ = +10⁻⁶ ergeben sich folgende gerundete Modellwerte.

| Lastort | L in 10⁻⁶ | ΔB in 10⁻⁶ |
|---|---:|---:|
| 8 | −0,408496 | +141,188 |
| 9 | −0,128557 | +211,192 |
| 10 | −0,565861 | +420,397 |

Eine gemeinsame eindeutige Kraftfunktion des Endfelds allein scheidet für die Impulsregel aus. Ebenso genügt die Endzeit allein bei 0 < |Δt₁₀| ≤ 5 · 10⁻⁷ nicht. Der Ausschluss gilt für die untersuchten Gleichungen und lässt Abhängigkeiten von Nachbarfeldern oder der Vorgeschichte zu.

## Was die Wirkung festlegt

Die frühere Wirkung gibt die Quelle B = Hβ vor. Bleibt sie bei einem Eingriff unverändert und wird die Vergangenheit festgehalten, hat die direkte Zeitantwort das Vorzeichen der Last. Die Impulsregel hält stattdessen die Zeitbilanz des unmittelbar vorherigen Ereignisses aufrecht. Sie verlangt eine Änderung der Endkraft. Bei beiden Regeln summieren sich die notwendigen Reaktionen der festen Zeitzeilen zu −L.

Die 96 Einzelstörungen aus #551 wurden ohne Anpassung an die späteren Zeitantworten nachgerechnet. Die bekannten Vorzeichen der Vorstudie und der synthetische Ursprung der Präparationen sind im Nachweis dokumentiert. Die Gegenprobe umfasst 24 freie stationäre Gleichgewichte. Bei allen 16 Eingriffen mit L ≠ 0 ändern sich frühere Zustandswerte an 7 und 16. Die lokale kausale Herkunft der Haltekräfte bleibt offen. **P3 bleibt auf HOLD.**

## Prüfung und Daten

Im Ordner [pruefung](pruefung/) oder im entpackten Ordner X6_Endkraft mit CPython 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -I -B -S verify.py --with-base --jobs 4
~~~

Der Lauf wiederholt auch #551, #550 und #549. Im Studienordner prüft <code>sha256sum -c SHA256SUMS</code> die äussere Liste.

- [Herleitung](pruefung/Nachweis.md) · [Versuchsplan](pruefung/Plan.json) · [Rechenkern](pruefung/kern/kraft.py) · [Analytische Schranken](pruefung/kontrast.py) · [Gesamtsystem](pruefung/gesamt.py) · [Abgleich](pruefung/abgleich.py)
- [Endantwort](pruefung/daten/Endantwort.json) · [Gleichgewichte](pruefung/daten/Gesamt.json) · [Haltekräfte](pruefung/daten/Abgleich.json) · [Methodenstand](pruefung/Methodenstand.sha256) · [Vorvergleich](pruefung/Vorvergleich.sha256)
- [Prüfprogramm](pruefung/verify.py) · [Prüflauf](pruefung/Prueflauf.txt) · [Prüfsummen](SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)

SHA-256 des Archivs <code>6461ec15964ba457668016bbfa6fa568561b13e0d30528b11d9f2a49a7863cd1</code>
