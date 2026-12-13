# Getrennte Gegenrechnung: Produkt, Faktorintervalle und Vollvergleich

Stand: 9. Dezember 2026, Europe/Zurich. **Ausführung und vollständiger
Vergleich PASS. Alle 32 stationären Rangversuche bleiben OPEN.**

Dieser Audit bewertet die unten aufgeführten tatsächlichen Erstläufe und
den anschliessenden beschreibenden Rückblick auf ihre gespeicherten
Ergebnisse. Vollständige Replays des endgültigen Pakets und einer frisch
entpackten ZIP werden durch gesonderte tatsächliche Auslieferungsbelege
nachgewiesen; sie werden hier nicht vorweggenommen.

## 1. Quellen und eigenständiger Rechenweg

Der [veröffentlichte Anschlussvertrag](../quellen/vorstudie/Anschlussvertrag.md)
und sämtliche **252 Quelldateien** bleiben unverändert. Die Gegenrechnung
prüft ihre vollständige Mitgliedschaft und alle 251 alten Manifesteinträge.
Der gesamte alte Manifesthash ist zusätzlich fest im Code gebunden:
`f3d5503342a20fd9d961d5ac8090b3b065d48ced05fef3b87ca22aa197cbed4a`.
Die beiden ursprünglichen Zeugen, ihr vollständiges Register, das
Eingabenregister und die alten expandierten Intervalle haben weitere feste
Quellhashes. Grundlage ist PR #469, Merge
`199cfd6da49e71d0f7cda11a4b8ad1e5b3cda8cf`.

[fraction_core.py](fraction_core.py), [produkt_pruefen.py](produkt_pruefen.py)
und [intervalle_pruefen.py](intervalle_pruefen.py) wurden vor den echten
Faktorisierungen festgelegt. Sie importieren weder SymPy noch die
Hauptimplementierung. Die dünn besetzten Polynome, ihre Multiplikation und
die Intervalloperationen wurden getrennt implementiert. Gemeinsam sind die
unveränderten Rohdaten, die Standardbibliotheksklasse `Fraction` und das
vorher abgestimmte Austauschformat. Der Vergleichscode wurde anhand dieses
Formats vorbereitet, ohne die inzwischen unveränderten Rechenkerne
anzupassen. Dies ist interne Implementationsunabhängigkeit, keine externe
Replikation und keine Beweisassistenz.

Die rein synthetischen Kontrollen vor den wissenschaftlichen Läufen
prüften unter anderem Auslöschung beim Polynomprodukt, negative rationale
Inhaltsnormierung, gerade Potenzen nullhaltiger Intervalle, negative
Intervalle und exakte rationale Summen. Es wurden dadurch keine zusätzlichen
wissenschaftlichen Zeugen oder Zustandsboxen ausgewählt.

## 2. Vollständige exakte Produktidentitäten

Der [unabhängige Produktbeleg](Produktregister.json) rekonstruiert alle
Normalisierungsschritte: Nenner-KGV, positiven Inhalts-GGT, Vorzeichen des
lexikographisch führenden Koeffizienten und die rationale Gesamtkonstante
einschliesslich sämtlicher Vielfachheiten. Gleiche Faktoren werden
zusammengefasst und nach der festgelegten numerischen Koeffizientenfolge
geordnet. Der vollständige Exponentenvektor bestimmt die Termreihenfolge.

| Befund | N25 | N26 |
| --- | ---: | ---: |
| Primitive Faktoren | 6 | 6 |
| Vielfachheiten | jeweils 1 | jeweils 1 |
| Termzahlen der geordneten Faktoren | 2, 2, 2, 2, 2, 1 | 2, 2, 2, 2, 2, 1 |
| Vollständig verglichene ursprüngliche Zeugenkoeffizienten | 32 | 32 |
| Maximum eigener expliziter Produktzwischenstände | 32 Monome | 32 Monome |
| Produktidentität | PASS | PASS |

Die eigene Fraction-Multiplikation rekonstruiert beide ursprünglichen
Zeugen exakt. **Alle 64 Koeffizientenzellen stimmen überein.** Kein Faktor
und kein Vorzeichen wurde gestrichen. Der Prüfer führt keine eigene
Faktorisierung durch und beansprucht keine allgemeine unabhängige
algorithmische Irreduzibilitätsprüfung. Der Produktbeweis und die
Normalisierung sind vollständig unabhängig vom Faktorisierungsalgorithmus
geprüft. Die sechs tatsächlich ausgegebenen Faktoren sind jeweils linear.

Die eigene Polynommultiplikation begrenzt nach jedem Monompaar die Zahl
expliziter Ergebnis-Dictionary-Einträge; der tatsächliche Peak beträgt 32.
Dieser Befund ist kein globaler Peak-Beweis für temporäre Objekte innerhalb
der SymPy-Faktorisierung. Deren operative Ressourcenüberwachung und ihre
Reichweite sind im gemeinsamen [Prüfplan](../Pruefplan.md) gesondert
festgelegt.

## 3. Tatsächlich ausgeführte getrennte Intervalle

Die Intervallrechnung begann erst nach Prüfung des gemeinsamen
[Faktorsiegels](../Faktorversiegelung.json). Vor ihrer ersten Bewertung
wurden alle **32 vollständigen Zustandshashketten**, **1632 ursprünglichen
Zustandsintervallpaare**, **1504 aktiven Variablenintervallpaare**,
**576 gehaltenen Parameterintervalle** und **128 festen Nullgewichte**
geprüft. Die Zuordnung tau/W zum jeweiligen Terminalplatz und die getrennte
Rolle von y7 stimmen mit den ursprünglichen Daten überein. Es wurden keine
pbar-Intervalle konstruiert.

Das [unabhängige Intervallregister](Faktor_Intervallregister.json) enthält
genau dieselben 32 Fälle in der vorher fixierten Reihenfolge. Es speichert
**192 Faktorbewertungen und 352 Monombewertungen**, dazu sämtliche
Variablenpotenzen, Monomprodukte, Teilsummen, Vielfachheitspotenzen und
Produktzwischenstände. Alle Operationen benutzen exakte rationale Zahlen.
Die alten expandierten Endintervalle bleiben separat unverändert erhalten.

**Alle 32 neuen Zeugenintervalle enthalten null und haben positive Breite.**
Es gibt weder ein nullfreies stationäres Rangzertifikat noch einen exakt
auf der ganzen Box verschwindenden festen Zeugen. Der Gesamtrang bleibt
für alle 32 Fälle `OPEN`. Die Ausführung ist erfolgreich; das angestrebte
stationäre Rang-sechs-Kriterium ist in keinem Fall erfüllt.

## 4. Tatsächliche Erstläufe, Siegel und vollständiger Vergleich

[Erstlaufnachweise.json](Erstlaufnachweise.json) enthält die ursprünglichen
tatsächlichen Ausführungsrecords und die vollständigen zugehörigen
Standardausgabe-/Fehlerlogs. Deren Hashes werden im Nachaudit geprüft.
Die Zeitangaben in dieser Tabelle sind UTC; in der Schweiz gilt an diesem
Tag UTC+1.

| Tatsächlicher Lauf | Start UTC | Ende UTC | Dauer | Ergebnis |
| --- | --- | --- | ---: | --- |
| Unabhängiges Produkt | 10:42:00.535065 | 10:42:00.645986 | 0.110918 s | PASS, Exit 0 |
| Unabhängige Faktorintervalle | 10:43:13.386725 | 10:43:13.622081 | 0.235353 s | PASS, Exit 0 |
| Vollständiger Vergleich | 10:43:41.053508 | 10:43:41.160221 | 0.106708 s | PASS, Exit 0 |

Der externe Rekorder bestätigt bei jedem dieser Erstläufe, dass die 268
vorab gepinnten Quell- und Plandateien in Bytes, Mitgliedschaft und
Änderungszeiten unverändert blieben. Die neuen Ergebnisdateien und ihre
Erstsiegel wurden anschliessend einmalig angelegt.

Der [Vollvergleich](Vergleichsregister.json) bestätigt die interne Zeitfolge
Faktorisierungserstsiegel → unabhängiger Produktlauf/-siegel → gemeinsames
Faktorsiegel → getrennte Intervallläufe/-siegel → Vergleich. Das erste
unabhängige Intervallergebnis wurde versiegelt, bevor Hauptbefunde gelesen
wurden. Die maßgebliche
[Vergleichsplanversiegelung](Vergleichsplanversiegelung.json) datiert auf
10:39:25.509503 UTC und liegt vor allen echten Ergebnisregistern. Der
vorläufige frühere Stand wurde noch vor den wissenschaftlichen Läufen
wegen einer Präzisierung des Hauptplans verworfen; sein Hash bleibt im
maßgeblichen Siegel dokumentiert. Keine interne Versiegelung wird als
externe oder blinde Präregistrierung ausgegeben.

Der vorher festgelegte [Vergleichscode](vergleichen.py) bestätigt ohne
neue Polynomauswertung:

- alle 32 neuen Endintervalle und 640 gemeinsamen Fallfelder;
- alle 192 vollständigen Faktorrecords;
- alle 352 vollständigen Termrecords und 352 Variablenpotenzrecords;
- insgesamt **3680 gespeicherte Intervallfeld-Vorkommen und 7360
  Endpunktvorkommen**, ohne Abweichung.

Die letzten beiden Zähler enthalten wiederholte Werte innerhalb der
vollständigen Traces. Sie bezeichnen keine zusätzlichen wissenschaftlichen
Fälle oder statistisch unabhängigen Daten. Die Zahl der Fälle bleibt 32.

## 5. Nachträglicher beschreibender Befund

[nachpruefen.py](nachpruefen.py) und sein
[Nachauditregister](Nachauditregister.json) sind ausdrücklich ein
**nachträglicher beschreibender Rückblick auf bereits gespeicherte
Endpunkte**. Sie sind kein weiterer vorregistrierter wissenschaftlicher
Versuch und bewerten kein Polynom auf einer neuen oder veränderten Box.

In allen 32 Fällen ist genau der bereits festgelegte Faktor
**f4 = y4 − y5** nullhaltig. Die übrigen fünf Faktoren sind jeweils nullfrei,
insgesamt also 160 nullfreie Faktorintervalle. Alle 32 neuen Endintervalle
sind echte Teilmengen der alten expandierten Endintervalle. Dieser Befund
entsteht aus dem Vergleich der gespeicherten Grenzen; es wird kein
Intervallschnitt zur Verbesserung eines Ergebnisses gebildet.

Das Verhältnis neue Breite / alte Breite liegt zwischen:

- **0.0839539691940557739**, Minimum bei `N25_light_20`;
- **0.328825044983103771**, Maximum bei `N25_heavy_20`.

Diese Dezimalwerte sind beschreibende Näherungen. Die vollständigen exakten
Bruchquotienten und alle 32 Einzelbefunde stehen im Nachauditregister.
Die engeren Intervalle ändern den wissenschaftlichen Status nicht.

Zusätzlich wurden durch Lesen der festen Termlisten und ursprünglichen
Slotzuordnungen die algebraischen Voraussetzungen eines gesonderten
Ganzbox-Reichweitenarguments bestätigt: sechs homogene lineare Faktoren
mit paarweise disjunkten Supports und elf verschiedenen ursprünglichen
Variablenslots je Fall. Die konkrete Aussage über die exakte Reichweite
auf dem kartesischen Produktkasten ist Gegenstand des getrennten
Theorieaudits. Ein dort konstruierbarer Nullpunkt der Ganzbox darf nicht
ohne zusätzlichen Beleg mit einer stationären Lösung identifiziert werden.

## 6. Lesende Reproduktion und Grenzen

Alle Standard-/`--check`-Modi sind lesend. Die erstmaligen Schreibmodi
verweigern vorhandene Ausgaben und ein bereits gesetztes Paketmanifest
vor jeder neuen Berechnung. Die vier ursprünglichen Rechen-/Vergleichscodes
und ihre Erstsiegel wurden nach der ersten wissenschaftlichen Ausführung
nicht verändert. Der Nachaudit ergänzt ausschliesslich lesende
Beschreibungs- und Quellenprüfungen.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.** Es werden weder
stationäre Nullpunkte noch ein Rangabfall der Gesamtmatrix, sechs
physikalische Freiheitsgrade, ein retardierter Materietransfer oder eine
vollständige physikalische Anfangspräparation behauptet.

Zentrale Ergebnisidentitäten:

| Beleg | SHA-256 |
| --- | --- |
| Produktregister | `a277ed0391c74af1008c361623bf9fa5cc7238847b7fa9e2a2b1576ed5d9b5be` |
| Unabhängiges Faktorintervallregister | `c138177b0519ad59c78f8a6162af58a2fe67f1015010bc1dfb3a54cbfa89aee4` |
| Vollvergleich | `9e77faede0d2d7df4b24111001bdb0e7a026ee2d119c406621b5db2d1db328f4` |
| Beschreibender Nachaudit | `750bb44999e6032b4882351b79094586036990af6bd0a92b6514691a3c13e2b4` |
