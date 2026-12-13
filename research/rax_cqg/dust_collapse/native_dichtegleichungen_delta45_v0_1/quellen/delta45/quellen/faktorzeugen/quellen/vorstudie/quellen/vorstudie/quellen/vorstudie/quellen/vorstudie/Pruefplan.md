# Interner Prüfplan: mathematische Randantwort

Stand: 8. Dezember 2026, Europe/Zurich. Der Plan wird vor der neuen numerischen Auswertung gehasht. Dies ist eine interne Festlegung, keine externe oder blinde Präregistrierung.

## Verbindliche Quelle

Ausgangspunkt ist der veröffentlichte Anschlussvertrag aus PR #465 des öffentlichen Repositories `thomasmgfeller/x6-spectral-astrolabium`, Merge-Commit `c33e9d85711ee13654dcc49cbf4957b2d3f1df43`, Git-Baum `8a50a92810f5cb9b7549c51f228af13403a19f2d`.

Die vorherige Studie mit 102 Dateien liegt unverändert unter `quellen/vorstudie/`. Ihr `Anschlussvertrag.md` und ihre vollständigen Quellen, Zertifikate und Ergebnisregister sind verbindlich. Die veröffentlichten Quellen und das vorherige Paket werden nicht geändert.

## Endlicher Vertrag

1. Ausschließlich die 32 vorhandenen stationären `archived_pairs`-Fälle: N25/N26, heavy/light, m=20,...,27, W=2^(-m). Die ursprünglichen Zentren, rationalen Vorkonditionierer, ursprünglichen Radien und gehaltenen Parameterboxen bleiben erhalten.
2. Die vorherigen fünf Bildschnitte je Fall werden nur reproduziert. Keine neue Verengung, kein sechster Schnitt, keine Wurzelsuche, keine neuen Terminalwerte oder Parameterpunkte.
3. Vollständige formale Hessianblöcke der ursprünglichen skalierten Wirkung Q. Freier Vektor mit 28/30 Komponenten; 18 getrennte Randargumente in der veröffentlichten Reihenfolge. Die vier Nullgewichte bleiben feste Stratumdaten; ihre Uhren bleiben frei. Terminaluhr tau und y7 bleiben getrennte Argumentplätze.
4. Explizite Herleitung der Beziehung zwischen ursprünglichen Residuen, ihrem Jacobian J und H_zz, einschließlich Reihenfolge, Zeilenpermutation, Vorzeichen und Faktoren. Herleitung von dz*/db und R=(H_bb-H_bz H_zz^(-1) H_zb)/38. Keine ersatzweise Identifizierung J=H_zz.
5. Exakte Strukturkontrollen: Symmetrie von R, gemeinsamer Uhrverschiebungs-Nullvektor mit neun Einsen in allen gehaltenen Uhrplätzen einschließlich tau, exakt verschwindende zehn späten/terminalen Ableitungen jedes der vier frühen Gewichtskovektoren. Die Nativeinheiten werden durch eine feste positive Skala beschrieben, ohne numerische Skalenwahl.
6. Numerische Zielgröße ausschließlich der 4x10-Block mit Zeilen p_y0,...,p_y3 und Spalten (y7,y8,y9,y10,w7,w8,w9,w10,tau,W): genau 1.280 Komponentenintervalle. Interne Matrixoperationen zur Einschließung dieses Blocks sind zulässig; keine zusätzlichen Randantwort-Fälle werden ausgewertet.
7. Feste Inverseneinschließung mit E=I-AJ, D=diag(ursprüngliche Radien) und genau neun Neumann-Termen M^0,...,M^8 für M=D^(-1)ED. Die Restnorm ist q^9/(1-q), wobei q die ursprüngliche bereits zertifizierte radiusgewichtete Kontraktionsschranke ist. Die neue Auswertung von J und den Hessianblöcken benutzt die bereits vorliegenden Boxen nach fünf Schnitten. Die Multiplikationsfolge J^(-1)=D[Summe M^k+Rest]D^(-1)A bleibt erhalten. Die Normschranke darf direkt auf die benötigten rechten Seiten angewendet werden; alle verwendeten Normungleichungen sind vor der numerischen Ergebnisaussage zu begründen. Keine nachträgliche Erhöhung der Termzahl oder Verbesserung des Vorkonditionierers.
8. Ein fester 4x4-Minor je Fall: frühe Uhrzeilen und späte Uhrspalten y7,y8,y9,y10. Genau 32 Determinanten; Auswertung mit rationaler Intervallarithmetik und festem Leibniz-Ausdruck über alle 24 Permutationen. Keine alternative Minorwahl oder adaptive Unterteilung nach Sichtung der Ergebnisse.
9. Streng nullfreies Determinantenintervall ergibt UNIFORM_RANK_FOUR. Ein nullhaltiges Intervall bleibt OPEN. Ein Rangdefekt darf ausschließlich aus einer gesonderten exakten Identität folgen. Offene Fälle werden mit denselben Daten vollständig berichtet.
10. Exakte rationale Endpunkte bleiben die wissenschaftlichen Primärdaten. Etwaige kurze Dezimalangaben sind ausdrücklich nach außen gerundete Darstellungen. Keine Gleitkommazahl wird als Intervallbeweis verwendet.

## Getrennte Rollen und Reproduktion

Die Theorie leitet Hessianblöcke und Normrelationen aus dem vollständigen Rohsnapshot ab. Die numerische Hauptrolle darf die gepinnte ursprüngliche Intervall- und Residuenimplementierung verwenden. Der unabhängige Prüfer lädt die unveränderten Daten und implementiert die neue Antwortrechnung getrennt; er importiert weder die neue numerische Implementierung noch ihre wissenschaftlichen Zwischenresultate als Rechenbasis. Die vorhandene separate rationale Intervall-/Polynomimplementierung der unabhängigen Vorprüfung darf lesend wiederverwendet werden, ihre Wiederverwendung wird deklariert.

Vor dem abschließenden PASS werden alle 1.280 Komponentenintervalle und 32 Determinanten zwischen den getrennten Implementierungen verglichen, außerdem die Originalnormen, Boxen, Argumentreihenfolgen und Faktoren. Unterschiedliche, jeweils gültige Einschließungen sind kein automatisches FAIL, müssen aber begründet werden; ein behaupteter identischer Algorithmus verlangt identische Endpunkte. Gezielte negative Kontrollen prüfen mindestens den Faktor 1/38, die Residuen-Hessian-Zuordnung, die Position des Vorkonditionierers und die beibehaltene Uhrverschiebungsrichtung. Sie sind Implementationskontrollen, keine zusätzlichen wissenschaftlichen Parameterfälle.

Ein vollständiges neues Paket enthält Herleitung, Code, Register, Quellenherkunft, Prüfsummen, lesenden Gesamtlauf und Bericht. Ein frisches Entpacken und ein gewöhnlicher lesender Gesamtlauf prüfen die Auslieferung; der Laufbeleg wird außerhalb des versiegelten Pakets gespeichert.

## Grenzen und Status

Die Ableitungen betreffen die formale lokale offene Fortsetzung des stationären Wirkungsproblems. Einelementige gehaltene Parameterintervalle werden nicht zu zulässigen Variationsbereichen erweitert. Ein Rangbefund begründet keine physikalische Präparation, keine sechsdimensionale physikalische Lösungsfamilie, keine Retardierung und keine physikalische Rückwärtswirkung.

Die sechs Änderungen von `archived_pairs` bleiben Modellannahmen. Die ursprünglichen reinen BD-Ausschlüsse bleiben erhalten. P3 bleibt HOLD; acht Pilotradien und 60 P3-Prüfpunkte bleiben NOT_RUN. Physikalischer Randimpuls, Materietransfer und retardierte Dynamik bleiben NOT_DERIVED. Gemeinsame vollständige physikalische Anfangspräparation bleibt NOT_PROVED.
