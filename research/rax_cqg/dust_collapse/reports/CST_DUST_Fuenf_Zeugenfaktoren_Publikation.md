# Fünf Faktoren der Rangzeugen für N25 und N26

10. Dezember 2026 · CST-DUST · Endliches Modell `archived_pairs`

**Der gewählte Minor verschwindet genau dann, wenn y₅ = y₆ gilt.** Für jede der 32 unveränderten Archivboxen lässt sich sein Vorzeichen auf eine einzige Koordinatendifferenz zurückführen. Welche Werte dieser Differenz die stationären Gleichungen zulassen, bleibt offen.

[Bericht zu den 32 Fällen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/native_zeugenfaktoren_v0_1/CST_DUST_Fuenf_Zeugenfaktoren.html) · [Studie](../native_zeugenfaktoren_v0_1/README.md) · [Beweis](../native_zeugenfaktoren_v0_1/theorie/Ergebnis.md) · [Ergebnisse](../native_zeugenfaktoren_v0_1/Ergebnisse.json) · [Original-ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/packages/CST_DUST_Fuenf_Zeugenfaktoren_Reproduktion.zip) · [Validierung](CST_DUST_Fuenf_Zeugenfaktoren_Validierung.json)

## Was die Faktorisierung zeigt

[PR #475](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/475) legt den [Auftrag](../native_gewichtsdifferenz_v0_1/Anschlussvertrag.md) fest. Die [C-Rangstudie](../native_gewichtsdifferenz_v0_1/quellen/c_rang/README.md) bestimmt je einen 6×6-Minor der nach der Differentiation durch `y4=y5` eingeschränkten Matrix. Für die beiden 48-Term-Polynome ergibt sich

```text
D_N = γ_N Q (y5−y6) (y10−y14) (y12−y13) W
γ_25 = −41472      γ_26 = −131072
Q = 9 y8 y9 − 32 y7 y9 + 23 y7 y8 + 23 y11 y9 − 32 y11 y8 + 9 y11 y7
```

Auf jeder Box sind γ_N und Q negativ. Die beiden Differenzen y10−y14 und y12−y13 sowie W sind positiv. Damit multipliziert ein strikt positiver Faktor die Differenz y5−y6. Die [Produktintervalle](../native_zeugenfaktoren_v0_1/Arbeit/Vergleich_interval.json) liegen in allen 32 Fällen strikt innerhalb der früheren Einschliessungen und enthalten jeweils null im Inneren. Das Verhältnis der alten zur neuen Intervallbreite liegt zwischen rund 1 092 und 4 350.

| Bedingung am stationären Punkt | Folgerung |
| --- | --- |
| y₅ ≠ y₆ | Der gewählte Minor ist von null verschieden. Da C sechs Spalten hat, ist der Rang sechs. |
| y₅ = y₆ | Der gewählte Minor ist null. Andere Minoren könnten weiterhin Rang sechs belegen. |

Auf den kartesischen Boxen nimmt die Differenz beide Vorzeichen an. Die stationären Punkte bilden eine durch die Gleichungen eingeschränkte Teilmenge. Daher bleiben alle 32 genauen stationären C-Ränge offen. Der [nächste Prüfauftrag](../native_zeugenfaktoren_v0_1/Anschlussvertrag.md) untersucht die ursprüngliche Gleichungsdifferenz `density_w5 − density_w6` und trägt den Status `NEXT_CONTRACT_NOT_RUN`. P3 bleibt auf `HOLD`. Alle acht Pilotradien und 60 Prüfpunkte stehen auf `NOT_RUN`.

## Herkunft und Nachprüfung

Die Studie beruht auf [dfcd2b57](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/dfcd2b57a24c84988b57c99839eb8de4f42dab60). Von den 639 entpackten Dateien entsprechen 572 der Vorgängerstudie und eine ihrem gesonderten Validierungsbeleg. Alle 573 stimmen byteweise mit dieser Revision überein. Der Wert `publication_at_assembly` in der Validierung dokumentiert den Zeitpunkt der Paketerstellung vor der Veröffentlichung.

Die beiden Rechenwege verwenden dieselben versiegelten Faktorvorschläge. Der [symbolische Vergleich](../native_zeugenfaktoren_v0_1/Arbeit/Vergleich_symbol.json) erfasst 276 Koeffizienten einschliesslich aller 96 Endkoeffizienten. Der Intervallvergleich umfasst 160 Faktorbewertungen pro Rechenweg und 3 200 Intervallfelder mit 6 400 Endpunkten ohne Abweichung. Die beiden protokollierten Abschlussläufe am Original und an der ZIP-Entpackung sowie die erneute Prüfung für diese Veröffentlichung stimmen in allen 14 Schritten überein. Die Prüfung wiederholt die Rückexpansionen und Intervallrechnungen. Sie übernimmt die versiegelten Faktorvorschläge und die Nachweise der Vorgängerstudien. Eine externe Replikation steht aus.

### Originalarchiv

Der [Direktdownload](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/packages/CST_DUST_Fuenf_Zeugenfaktoren_Reproduktion.zip) liefert das vollständige Original-ZIP mit 14 084 924 Bytes. Im Git-Repository liegen die unveränderten Bytes als [Teil 1](../packages/CST_DUST_Fuenf_Zeugenfaktoren_Reproduktion.zip.001) und [Teil 2](../packages/CST_DUST_Fuenf_Zeugenfaktoren_Reproduktion.zip.002). GitHub Pages setzt sie in dieser Reihenfolge zusammen und prüft vor der Auslieferung die unten angegebene SHA-256-Summe. Wer das Repository lokal nutzt, kann die Datei im Ordner `packages` selbst herstellen.

```bash
z=CST_DUST_Fuenf_Zeugenfaktoren_Reproduktion.zip
cat "$z.001" "$z.002" > "$z"
sha256sum "$z"
```

### Reproduktion mit Python 3.12

Im entpackten Ordner `native_zeugenfaktoren_v0_1` oder im gleichnamigen Verzeichnis des Repositorys genügen die Standardbibliothek und die folgenden Befehle. Die Prüfung setzt aktivierte Python-Assertions voraus.

```bash
python3 -B alles_pruefen.py
python3 -B auswertung.py
python3 -B bericht.py
```

Die erste Ausgabe enthält `status=PASS` und `count=14` als JSON-Felder. Die beiden weiteren Befehle prüfen die gespeicherte Ergebnistabelle und den HTML-Bericht. Das [interne Manifest](../native_zeugenfaktoren_v0_1/SHA256SUMS) bindet alle übrigen 638 Dateien. Die Tabelle enthält die SHA-256-Prüfsummen der übernommenen Originale und der Prüfprotokolle.

| Gegenstand | SHA-256 |
| --- | --- |
| [HTML-Original](../native_zeugenfaktoren_v0_1/CST_DUST_Fuenf_Zeugenfaktoren.html) | `11e4cbf4334cba40f30b4b314768f65cf2a9806b466cf2bc240fd457e71f9763` |
| ZIP | `eedbf1e1818c48a805ec0b060c713ee71b8d81d20167927c7a43e12702044032` |
| Validierung | `bed75f2b5a8e8713dd7e5b107dd4cd9c81a2574d3e54c1c440fc936e687ab4cd` |
| SHA256SUMS | `7c7e42ec8723408600a14a5282da43fa7e9b772e528fb61e8a058758074a5947` |
| Standardausgabe von `alles_pruefen.py` | `bd8ec021298aba4b256e46d627ba1c218b0a13aa94d23eb5ec72ee3252a415c7` |
