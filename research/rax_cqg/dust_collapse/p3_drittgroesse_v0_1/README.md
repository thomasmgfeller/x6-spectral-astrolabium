# CST-DUST · Die dritte Messgrösse an 8, 9 und 10

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_drittgroesse_v0_1/) · [Interaktiver Prüfbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_drittgroesse_v0_1/pruefung/X6_Drittgroesse.html) · [Herleitung](pruefung/Nachweis.md) · [Prüfpaket herunterladen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_drittgroesse_v0_1/X6_Drittgroesse_Pruefpaket.zip)

**15. Dezember 2026.** Die [Vorstudie zum Nettostrom an 7](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/538) zeigte, dass sich die Takt-Gewicht-Abweichung in den beiden Referenzen mit den bisherigen zwei Kraftspalten allein nicht darstellen lässt. Wir messen die Ableitung der Gewichtskraft bei Verschiebung der Uhr am selben Ereignis.

    hᵢ = ∂gᵢ/∂tᵢ = s Σₗ≺ᵢ Cₗᵢ(tᵢ−tₗ)

Die Formel benötigt die Abstände zu den Vorgängern, die Kopplungen und den Massstab s = w₇. Die drei Zielgewichte werden für h nicht eingesetzt. Mit festgehaltenen Vorgängern ist h auf einem festgelegten Vorzeichenzweig durch g und die Vorgeschichte bestimmt.

## Was die neue Messung unterscheidet

| Ergebnis im endlichen Modell | N25 | N26 |
|---|---:|---:|
| Determinante der Spalten f, g, h | −0,077039586 | −0,067720621 |
| Ausgangswert w₉−w₈ | +0,000716369 | +0,000818354 |
| Zeitlaständerung ΔF₈ bei Gleichstand | −0,085233056 | −0,097366854 |
| w₉−w₈ bei ΔF₈ = −0,09 | −0,000040065 | +0,000061917 |

Beide Messmatrizen haben Rang drei. Für die gemeinsame lineare Darstellung d = αf + βg + γh bleibt in mindestens einer der sechs Referenzzeilen ein absoluter Fehler über 0,07689. Die aus der Wirkung abgeleitete Matrix H = ∂g/∂p berücksichtigt auch die Kopplung verschiedener Ereignisse. Bei festem H gilt für die normierten Gewichte Δy = (Hᵀ)⁻¹ ΔF.

**Reichweite.** Bei den Lastversuchen sind die Vorgänger festgehalten. Die Ausgangslasten stammen aus den jeweiligen Referenzen. Eine selbständige Quelle für die absoluten Lasten bei freier Rückwirkung ist weiterhin offen. P3 bleibt auf HOLD.

## Prüfung

Lean 4.24.0 und Mathlib prüfen 57 Sätze. Python prüft die Graphen, Intervalle und separaten Newton-Lösungen mit rationaler Arithmetik. Von 52 Ausgangszuständen erfüllen 40 die ursprüngliche Stellgrenze. Die übrigen zwölf dienen nur der mathematischen Kontrolle. Die Serie von 28 Laständerungen und die zwei nach der Schwellenbestimmung gewählten Zusatzfälle verwenden die beiden Referenzen.

- [Puls](pruefung/X6Drei/Puls.lean) · [Unabhängigkeit](pruefung/X6Drei/Rang.lean) · [Antwort](pruefung/X6Drei/Antwort.lean) · [Last](pruefung/X6Drei/Last.lean) · [Zahlenprüfung](pruefung/X6Drei/Zahlen.lean)
- [Messwerte](pruefung/Impulse.json) · [Prognosen](pruefung/Prognosen.json) · [Kontrollwerte](pruefung/Pruefung.json) · [Zusatzprobe](pruefung/trennprobe.py)
- [Anleitung](pruefung/README.md) · [Prüflauf](pruefung/Prueflauf.txt) · [Axiome](pruefung/Axiome.txt) · [Prüfsummen der Veröffentlichung](SHA256SUMS) · [Prüfsummen im Paket](pruefung/SHA256SUMS)

Im Ordner `pruefung/` oder nach dem Entpacken in `X6_Drittgroesse/` mit Elan, Git und Python 3.12 ausführen.

```sh
lake update
lake exe cache get
lake env python3 -I -B -S verify.py --full --jobs 3
python3 -I -B -S trennprobe.py
```

SHA-256 des Archivs `3404bbd54faa14b80626db8a8e8da6d10a86c2eb33428dba39776f629ab59762`
