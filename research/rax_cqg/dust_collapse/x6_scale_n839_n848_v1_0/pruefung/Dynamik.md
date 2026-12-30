# N846–847 · Auswahl, Weitergabe und mechanische Bilanz

Nach [N843](N843.md) · [Rechnung](dynamik.py) · [Daten](dynamik.json) · Grössen wie in [N841](Algebra.md)

## N846 · Gibt es eine eindeutige Wahl aus der vorhandenen Ordnung?

Die Vorgabe der beiden C-Enden bleibt erhalten. Schon bei Kenntnis der ganzen vorbereiteten Ordnung müsste eine deterministische, umbenennungsverträgliche Auswahl auf jeder Eingabe eine Dreiermenge liefern, die unter den Symmetrien dieser Eingabe erhalten bleibt. Sonst gäbe es auf derselben Eingabe zwei verschiedene vorgeschriebene Ausgaben. Wir prüfen eine notwendige Bedingung, ohne dem lokalen Leser solche Kenntnisse zu geben.

In der Matrix 3I sind die drei Kopien innerhalb jeder der Zellen AA, BB und CC beliebig vertauschbar. CC scheidet wegen der Zusatzanschlüsse aus. Die einzigen invarianten anwendbaren Dreiermengen sind alle AA oder alle BB. Beide haben zwei gemeinsame Eltern und keine stationäre Lösung. Dagegen wäre etwa die Wahl zweier AA und eines BB lösbar. Sie bricht die Kopiensymmetrie.

[dynamik.py](dynamik.py) zählt für alle 55 Matrizen die Dreiermengen unter schrittweise stärkeren Anforderungen. Für die Kopienprüfung darf jede Zelle nur vollständig oder gar nicht verwendet werden. Dann prüft das Programm alle acht Kombinationen der Vertauschungen A/B auf jeder Seite und des Stammtausches, jeweils nur soweit diese die Matrix erhalten.

| Bedingung an die Dreiermenge | Matrizen mit mindestens einer solchen Menge |
|---|---:|
| anwendbar, invariant unter Kopientausch | 53 |
| zusätzlich stationär lösbar | 39 |
| zusätzlich invariant unter den Zweigvertauschungen | 36 |
| zusätzlich invariant unter den Symmetrien mit Stammtausch | 28 |

Die Spalten in selection.matrices folgen dieser Reihenfolge. Lösbarkeit ist hier ein nachträgliches Prüfkriterium. Selbst ein globaler deterministischer Selektor kann ohne zusätzliche Markierung nicht überall erfolgreich sein. Damit scheitert auch eine solche rein kausale Auswahl auf dem gesamten Bereich. Ob mehrere Kandidaten parallel betrieben werden könnten oder eine physikalische Symmetriebrechung eine Auswahl ermöglicht, bleibt offen. Bereits die gemeinsame Auswertung mehrerer Z würde neue Rückwirkungen erzeugen.

**Weitergabe.** X hat zwei unmittelbare Eltern, Z fünf. Bei einem Anschluss hinter Z wären die alten C-Enden schon mittelbare Vorgänger. Eine zusätzliche Kante könnte sie nicht wieder zu direkten Eltern machen. Die unveränderte Vorschrift lässt sich also nicht einfach wiederholen. Wird ein einziger neuer maximaler Ort W direkt hinter einem zuvor stationären Z ergänzt, so gilt bei unveränderten bisherigen Werten

    ΔRZ = mW(tW−tZ) > 0.

Schon diese Erweiterung erzwingt eine Nachregelung oder eine Haltekraft. Die zusätzlichen Änderungen an jedem früheren i betragen mW cᵢW(tW−tᵢ). Der Befund betrifft den einzelnen Anbau und schliesst andere Protokolle nicht aus.

## N847 · Was würde ein vorbereiteter Empfänger nach der Freigabe tun?

Wir übernehmen **als Zusatzannahme** die Hilfsmechanik aus [N590](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/163f4f9b6eaf5778fae228417d87b303484eaa43/research/rax_cqg/dust_collapse/x6_scale_n579_n618_v1_0/pruefung/Herleitung.md#L91-L97) mit t″ = R in der Hilfszeit λ und Einheitsträgheit. Hier bleiben die 198 Stammuhren durch ideale Stützen fest. Die acht festen Gewichte bleiben 1/8, alle anderen folgen jederzeit der Gewichtsvariation. Die neun X und Z sind frei. Der Mechanik liegt bereits die fertig verbundene 208er-Ordnung zugrunde.

Als Anfangszustand wählen wir nach N843 alle X bei T und Z bei T+D₀ mit D₀ = −b/a. Alle Geschwindigkeiten verschwinden. Das ist die einzige Einstellung mit RZ = 0 bei den alten Kontaktuhren und positivem Gewicht. Sie hängt selbst vom Profil ab. Ihre Herstellung ist ungeklärt. Die 16 Fälle mit m₀ = c−b²/a < 0 besitzen diesen Start nicht.

Die sechs ungelesenen X bleiben bei T. Wegen identischer Differentialgleichungen und Anfangsdaten für die drei gelesenen X bleibt ihre gemeinsame Uhr T+h. Schreibe tZ = T+D. Die Eindeutigkeit folgt aus dem polynomialen Feld. Damit gilt

    mX = M + 16h²
    mZ = m₀ − 6D₀h + 3(1−3/a)h² + a(D−D₀−3h/a)²
    h″ = −16mX h + mZ(D−h)
    D″ = −mZ(b+aD−3h).

Für **jeden** Stammort u gilt die letzte Formel für ΔRᵤ aus [Algebra.md](Algebra.md) mit den zeitabhängigen Werten h, D, mX, mZ. Die Haltekraft ist −Rᵤ einschliesslich der ursprünglichen Last. Jede Wechselwirkung tritt mit zwei entgegengesetzten Vorzeichen auf. Also ist die Summe der Haltekräfte 3h″+D″ und ihr integrierter Impuls ab Start 3h′+D′. Ihre Leistung ist bei festen Stammuhren null, selbst wenn die Lasten gross sind.

### Energie und Einschluss der gesamten Hilfsbahn

Bei fester Ordnung ist die normierte Energie K − L²S/4096 konstant, denn die Reaktionen sind der Gradient von L²S/4096. Die Gewichtsvariation liefert keinen zusätzlichen Leistungsterm. Mit Sⱼ = 16−1024(mⱼ/L)² für freie Gewichte und den unveränderten übrigen Spalten folgt

    K = (3h′²+D′²)/2
    0 = K + 3(mX²−M²)/4 + (mZ²−m₀²)/4.

Folglich ist |mZ| ≤ m₀. Negatives h würde mZ > m₀ ergeben. Für h ≥ 0 gilt

    24 M h² ≤ (m₀²−mZ²)/4 ≤ 3 m₀ D₀ h
    h ≤ m₀ D₀/(8 M) < H
    a(D−D₀−3h/a)² ≤ 6 D₀ H < a ρ²
    0 < m₀−6D₀ H ≤ mZ ≤ m₀ < L.

Die Rechnung prüft die folgenden rationalen Grenzen und setzt den eingeschlossenen Bereich in allen 280 Ordnungen in die einzelnen Reaktionen ein. Für die Kraft von Z wird die letzte Massenschranke verwendet, um Rundungs- und Abhängigkeitsverluste zu begrenzen.

| gemeinsame Eltern | Fälle | H | ρ | D nach aussen gerundet | obere Lastgrenze |
|---|---:|---:|---:|---:|---:|
| 0 | 232 | 1/25 | 1/12 | [0,1985 / 0,3723] | 22 325 |
| 1 | 48 | 7/100 | 1/5 | [0,7361 / 1,1572] | 22 325 |

Damit bleiben D > h, alle Deckungsrelationen strikt geordnet und alle Gewichte innerlich zulässig. Die 118 frühen Reaktionen, 36 Ziele und beide p bleiben geschützt. Das Feld bleibt mit beschränkten Geschwindigkeiten in einem kompakten Teil des zulässigen Bereichs. Die Hilfsbahn lässt sich daher für alle λ ≥ 0 fortsetzen. In diesen Einschlüssen trennen die Schwellen aus N844 die beiden Profile schon ab Start ohne Messfehler. Das folgt aus der speziellen Vorbereitung und liefert kein Verfahren zur selbständigen Erzeugung des Signals.

### Bilanz ab der 207er-Referenz

ΔS vergleicht die Wirkung jeweils mit dem alten ruhenden 207er-System. Beim Anbau ändert sich nur die Z-Spalte, im gemeinsamen Gleichgewicht zusätzlich die drei gewählten X. Die Anfangsreaktion jedes dieser X ist m₀D₀. Alle Zahlen sind an beiden Intervallgrenzen gleich gerundet.

| Grösse | 0 gemeinsame Eltern | 1 gemeinsamer Elternort |
|---|---:|---:|
| tZ beim Start | 2,952570188 | 3,606854021 |
| R eines gewählten X beim Start | 9,722428484 | 23,110650328 |
| Summe aller Haltekräfte beim Start | 29,167285452 | 69,331950985 |
| ΔS beim Start | 11,636315620 | 13,764771436 |
| ΔS im gemeinsamen Gleichgewicht | 11,639205121 | 13,781243188 |
| formale Änderung von −L²S/4096 beim Anbau | −793,172304193 | −938,255357890 |
| erforderliche Energieabgabe bis zur Ruhe | 0,196958557 | 1,122772714 |

Die letzte Zeile ist L²(S_Gleichgewicht−S_Start)/4096. Falls die Bahn die Gleichgewichtskoordinaten erreicht, müsste dort genau diese positive kinetische Energie vorliegen. Ein ruhendes Erreichen oder asymptotisches Einlaufen in den ganzen Ruhezustand ist ohne Energieabgabe ausgeschlossen. Eine bestimmte Schwingung oder Wiederkehr folgt daraus nicht.

Die formale Änderung beim Anbau vergleicht verschiedene Ordnungen. Schon eine additive Konstante je Ort würde sie verändern, ohne die Bewegung auf fester Ordnung zu ändern. Ein physikalisches Gesetz für die Erzeugung von Z, die Auswahl und Herstellung der Eingänge, die Versorgung der Halterungen, die Abfuhr der Energie und das Zurücksetzen fehlt. Nur die Bilanz der definierten Hilfsmechanik ist geschlossen. Die physikalische Realisierbarkeit bleibt offen. P3 HOLD.
