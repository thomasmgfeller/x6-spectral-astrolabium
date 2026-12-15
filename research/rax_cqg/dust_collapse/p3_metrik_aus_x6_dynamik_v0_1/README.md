# CST-DUST · Emergenz der Metrik aus der X6-Dynamik

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_metrik_aus_x6_dynamik_v0_1/) · [Herleitung und 100 Feldtests](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_metrik_aus_x6_dynamik_v0_1/X6_Metrik.html) · [Lean-Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_metrik_aus_x6_dynamik_v0_1/lean/X6_Lean_Metrik.html) · [Vollständiges Prüfarchiv](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_metrik_aus_x6_dynamik_v0_1/X6_Lean_Metrik_Pruefpaket.zip)

**15. Dezember 2026.** Die stationäre Uhrengleichung liefert bei fester Ordnung die Norm Γ(t,t) = −1. Wir untersuchen, ob die aus der gemischten Variation gewonnene Form drei orthonormale Raumrichtungen zulässt. Für alle endlichen Abstände in der Vergangenheit eines Zielereignisses samt Ziel wird derselbe Tensor verwendet. Die Felder dürfen von Ziel zu Ziel wechseln.

| Auswertestellen | Ergebnis in beiden Zeitreihen H und G |
| --- | --- |
| 4, 5, 6, 11, 12, 13, 14, 16, 18, 19 und 21 in N25 und N26 | Jede zulässige Raumkomponente hat ein Moment unter 0,926. Erforderlich ist 1. |
| 23 in N25 und N26 sowie 24 in N26 | Eine Achse kann alle 59 bekannten Kausalvergleiche einhalten. Zwei Achsen verlangen mindestens 20,14 in der Hilfssumme. Neun Vergleiche erlauben weniger als 19,38. |

Der [gemeinsame Hauptsatz](lean/X6/Schluss.lean) schliesst den normierten 3+1-Ansatz an sämtlichen 25 Stellen aus. Die [lokale Gegenprobe](lean/X6/Kontrolle.lean) zeigt an den drei späten Stellen sowohl die Existenz einer einzelnen Achse als auch den Ausschluss dreier Achsen am selben Zustand. Unter den zusätzlichen Uhrengleichungen an 4, 5 und 6 kann eine Achse [die vollständige Ordnung nicht abbilden](lean/X6/Treue.lean).

Vier ausgewählte Felder liefern in 92 von 100 Fällen die zweidimensionale Lorentzsignatur. Kein Fall erfüllt zusätzlich die Kegelbedingung. Der [Schichttest](lean/X6/Minoren.lean) schliesst eine gemeinsame negative Uhrnorm an sechs Stellen bei vierdimensionaler Lorentzsignatur an 16 aus. Die [Bernoulli-Ausdünnung](lean/X6/Mittel.lean) liefert eine untere Schranke von 15/17 für die maximale Abweichung der beiden quadratischen Uhrnormen vom Sollwert.

## Beweisumfang und Nachrechnung

Lean 4.24.0 mit Mathlib v4.24.0 prüft 223 Sätze einschliesslich Hilfslemmata. Jeder Satz verwendet höchstens die Standardaxiome propext, Classical.choice und Quot.sound. Die beiden Ordnungen, die Kopplungen und die Zeitbereiche sind Eingaben. Die Herleitung der Zeitintervalle aus der Vorstudie und die gemeinsame Existenz der vollständigen stationären Lösungen werden in Python nachgerechnet. Der Lean-Schichttest verwendet den zugelassenen frühen Zweig bei 18. Der Python-Schichttest umfasst beide Wurzeln.

- [Mathematische Herleitung](Nachweis.md) und [unverändertes Rechenarchiv](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_metrik_aus_x6_dynamik_v0_1/lean/X6_Metrik_Pruefpaket.zip)
- [Anleitung und Versionen](lean/README.md), [19 Lean-Module](lean/X6/), [Prüflauf](lean/Prueflauf.txt) und [Axiome aller 223 Sätze](lean/Axiome.txt)
- [Prüfsummen der Veröffentlichung](SHA256SUMS) und [Prüfsummen des entpackten Lean-Pakets](lean/SHA256SUMS)

Bei installiertem Elan, Git und Python 3.12 oder 3.13 im Verzeichnis `lean/` starten. Für den ersten Abruf der Abhängigkeiten ist eine Internetverbindung nötig.

```sh
lake update
lake exe cache get
lake env python3 -I -B -S verify.py --full
```

Das vollständige Prüfarchiv enthält auch die ursprüngliche Herleitung und deren Daten. Der damalige Hinweis auf die noch ausstehende Formalisierung ist in diesem eingebetteten Original erhalten. Die beiden Lesefassungen auf GitHub verweisen auf den nachfolgenden Lean-Nachweis. SHA-256 des vollständigen Archivs ist `39b7f3d6d8c95c5a326aee888bc3df2dc885e4d52ff7f24c8f06497f10887b8f`.

Die stationären Zustände stammen aus [#527](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/527). [#528](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/528) betrifft die Signaturprüfung. [#531](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/531) untersucht die Poisson-Auslese bei vorgegebener Geometrie. Offen bleiben eine ortsabhängige Metrik, die kausale Antwort auf Störungen, der Kontinuumsgrenzwert und die unabhängige Replikation. **P3 bleibt auf HOLD.**
