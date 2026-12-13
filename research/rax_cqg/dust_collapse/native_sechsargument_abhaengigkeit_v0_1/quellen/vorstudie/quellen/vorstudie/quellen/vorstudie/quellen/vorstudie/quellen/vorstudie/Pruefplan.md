# Prüfplan: reduzierte native Verklebung der Archivfälle

Stand: 8. Dezember 2026, Europe/Zurich. Ausgangsstand ist der veröffentlichte
Commit `5edbfaad828886c1a181a6f34ce89f82b4d56d83` des Repositorys
`thomasmgfeller/x6-spectral-astrolabium` (PR #463).

## 1. Auftrag, Zeitpunkt und bekannte Ausgangsbefunde

Dieser interne Arbeitsplan setzt den unverändert kopierten vorherigen
Anschlussvertrag um. Er entsteht nach dessen Lektüre und ersten parallelen
Quellensichtungen; eine blinde oder externe Präregistrierung wird nicht
behauptet. Bereits bekannt sind die eindeutige bedingte Lösung des neuen
Blocks, die invertierbare innere Hesse-Matrix, die sechs abweichenden alten
Paargewichte sowie die 32 zulässigen ganzen alten Uhrboxen. Eine erste
Quellensichtung deutet auf ältere uniforme Intervallzertifikate hin; deren
konkrete Daten, Kernelzuordnung und Quantoren sind Gegenstand dieses Laufs.

Die unabhängigen Rollen sind: vollständige symbolische Reduktion, rationale
Auswertung aller Variantenfälle und Herkunft/Parameter/Zertifikatsprüfung.
Gemeinsam vereinbart sind Quellen und Koordinatenkonvention; die neuen
Implementierungen importieren einander nicht. Root integriert und vergleicht
die Ergebnisse einschließlich ihrer Geltungsbereiche.

## 2. Eingefrorene Daten und Varianten

- Alle 32 N25-/N26-Archivfälle (light/heavy, m=20,...,27), jeweils unter
  `pure_BD` und `archived_pairs`: insgesamt 64 benannte Fälle.
- Keine neuen Terminalzahlen: `tau_y=2`, `W=2^(-m)`.
- Alte freie Variablen: 15 Uhren und elf Gewichte gemäß Originalmaske.
  Alte feste Nullgewichte bleiben Stratumdaten; freie zugehörige Uhren
  bleiben frei. Gehaltene Werte erhalten keine zusätzlichen Nullgleichungen.
- Die ursprüngliche vollständige Ordnung und die bereits bewiesene offene
  Zulässigkeitsdomäne bleiben erhalten. Die beiden neuen inneren N26-Ereignisse
  bleiben unvergleichbar.
- Snapshot-SHA-256:
  `d81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f`.
  Alle zusätzlich benötigten früheren Zertifikate und Erzeuger werden anhand
  der im Snapshot tatsächlich verwendeten Fälle bis zu ihren gepinnten
  Repository-Bytes zurückverfolgt; Quellen werden vollständig ausgewiesen.

## 3. Gleichungs- und Skalierungskonvention

Für `T=s*y`, `s²=2/(19a)` verwenden wir die einheitlich skalierte Wirkung
`Q=-38*S(s*y,w)=19*sum(w)+sum(kappa_ij*w_j*(y_j-y_i)^2)`.
Die 26 reduzierten Gleichungen sind ihr Gradient in der festen Reihenfolge

```text
y4,y5,y6,y11,y12,y13,y14,y15,y16,y17,y18,y19,y20,y21,y22,
w4,w5,w6,w11,w12,w13,w14,w16,w18,w19,w21.
```

Die vollständige 26×26-Jacobi-Matrix ist damit eine symmetrische Hesse-Matrix.
Die Rückrechnung in native Koordinaten und etwaige anders skalierte Zeilen
der ursprünglichen Zertifizierer müssen ausdrücklich angegeben werden.

## 4. Endliche Prüfungen und zulässige Schlussfolgerungen

1. Aus beiden vollständigen alten Kernvarianten und beiden Erweiterungen
   sämtliche 26 reduzierten Gleichungen und alle Jacobi-Einträge ableiten.
   Die vollständige innere Elimination und das Schur-Komplement anhand
   des tatsächlich invertierbaren neuen Blocks nachweisen.
2. Jede der 64 ursprünglichen Variantenboxen mit exakter rationaler
   Intervallarithmetik auswerten; Quadratwurzeln nach außen einschließen.
   Alle Residuenkomponenten und Jacobi-Einträge protokollieren. Jede
   Null ausschließende Komponente ist als exaktes Gegenzeugnis zu erhalten.
   Null enthaltende Residuen werden ausschließlich als nicht ausschließend
   bezeichnet.
3. Alle gehaltenen alten und neuen Größen klassifizieren: exakt vorgegeben,
   ausdrücklich vorgegebenes Parameterintervall oder Einschließung eines
   früheren Ergebnisses. Ein rechnerischer Mittelpunkt ist keine zusätzliche
   exakte physikalische Randpräparation.
4. Vorhandene Einschließungs-/Kontraktionszertifikate anhand der tatsächlichen
   Eingaben, der vollständigen Kerneldefinition, Variablenmasken, Zentren,
   Inversen und Intervallgrenzen nachprüfen. Ihre mathematische Quantifikation
   über gehaltene Parameter ist gesondert von deren physikalischer Bedeutung
   zu behandeln.
5. Existenz aus einem gültigen vollständigen Zertifikat darf durch die
   bewiesene Elimination projiziert werden. Eindeutigkeit darf nur auf dem
   dazugehörigen kompatiblen reduzierten Bereich übertragen werden: die
   rekonstruierten neuen Variablen müssen im ursprünglichen vollständigen
   Zertifikatsbereich liegen. Bloße Koordinatenüberlappung beweist keine
   solche Inklusion für eine ganze alte Projektionsbox.

Die Gleichungs- und Zertifikatsbilanz beendet diesen Lauf. Es gibt keine
neue Nullstellensuche, keine Intervallunterteilung, keine Erweiterung von
Boxen, keine Auswahl günstiger Terminalwerte und keine Erfolgsauswahl
zwischen den beiden alten Kernvarianten.

## 5. Offene physikalische Fragen

Der physikalisch gemeinte alte Kernel, gemeinsame Anfangspräparation,
Materietransfer, physikalische Bedeutung der Randkovektoren und retardierte
Anfangswertdynamik bleiben gesonderte offene Fragen. Der bereits bewiesene
Ausschluss eines identischen vollständigen alten Zustands für beide
Anschlüsse unter gleichem Kernel und gleicher Skala bleibt erhalten.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.**
