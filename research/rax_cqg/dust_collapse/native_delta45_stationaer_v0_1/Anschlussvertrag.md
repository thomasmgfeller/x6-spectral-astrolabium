# Anschlussvertrag: ursprüngliche Dichtegleichungen und δ45

**Status: NEXT_CONTRACT_NOT_RUN.** Stand: 9. Dezember 2026, Europe/Zurich.

Dieser Vertrag beschreibt einen neuen begrenzten Auftrag. Seine Summe,
Differenz, monische Division und Intervallbewertungen sind im jetzigen
Paket nicht ausgeführt. Eine Quellinspektion hat nur Labels, Positionen
und gespeicherte Termstruktur gelesen.

## 1. Ausgangsbefund und einzige Frage

Der ausgeführte flow_y4/flow_y5-Test hat H_N=A_Nδ45+R_N mit δ45=y4−y5
vollständig bewiesen. In allen 32 ursprünglichen Archivboxen ist A positiv.
R ist jeweils ein nichtverschwindendes Achtterm-Polynom mit echt
nullhaltigem expandiertem Intervall. Daher bleiben alle 32 Fälle
UNDECIDED und ihr Rangstatus OPEN.

Die einzige nächste Frage lautet:

> Erzwingen die beiden schon vorhandenen ursprünglichen Zeilen
> density_w4 und density_w5 die Gleichheit oder Ungleichheit y4=y5 an
> denselben zertifizierten stationären Lösungen?

Die Zeilen gehören zum unveränderten F-Block von G=(F,Q_e/38−pbar).
Sie werden nicht als zusätzliche Gleichungen angehängt. Ihr Quellenlabel
besagt nicht w4=w5. Eine Austausch-Symmetrie des ganzen Modells oder
seiner Randdaten wird nicht vorausgesetzt.

## 2. Verbindliche Quellen

Alle folgenden Pfade sind relativ zum jetzigen δ45-Paket:

| Quelle | SHA-256 |
| --- | --- |
| `quellen/faktorzeugen/Anschlussvertrag.md` | `8cfa440aa877caf1815cb5dfdf6264431af2f73d63aab59964d55818762c353d` |
| `quellen/faktorzeugen/quellen/vorstudie/quellen/vorstudie/Gemischte_Karte_Register.json` | `56a6e9828a0e5b208a0e50a25f383bc63f0200091f36675586e9c05410880881` |
| `quellen/faktorzeugen/quellen/vorstudie/Eingabenregister.json` | `7b3c5df7f596e95a16cc545642a8396a288c7615b3fd8a3579705fcb0d29b5a5` |
| `quellen/faktorzeugen/Faktor_Intervallregister.json` | `c6f298a7201ebc7fb5114b319e25096a1394edf09b7b39d7248547c6cc6245f6` |
| `Symbolregister.json` | `07c08ea7675159f63c9631b5ba94d69b2059dd71119e23872aeb764bb8a840cf` |
| `audit_unabhaengig/Symbolregister.json` | `7cd2a31cf305f416e0a4323897267c3c707f1db921b9f8eb710975cbc1827740` |
| `Symbolvergleich.json` | `f4681600e59a1836b3eba7f0bb19d3c8e1cb45f2454574736620cf208f9b32a4` |
| `Intervallregister.json` | `d08e02a53ccc64232d1651d0b5046ec687d0321dcdb016abe2f41eac4b9bffc7` |
| `audit_unabhaengig/Intervallregister.json` | `037454d067897362edb96c3e2b097524f29bb21118372be94218289e954fc958` |
| `Integrationsregister.json` | `1f5bb94bb19bc0c179cd7289f934fa3616c09e8af8e420f3aa8a870a9bfb9b61` |

Vor dem neuen Lauf werden ausserdem das endgültige vollständige Manifest
des jetzigen Pakets und alle gebundenen Originalquellen, Herkunfts- und
Ausführungsnachweise geprüft. Ein späterer Veröffentlichungshinweis darf
keinen dieser Inhalte ersetzen. Modell, Kerneländerungen, Heldaten,
Nullgewichte w15,w17,w20,w22, Residuenfolge und Originalslots bleiben
erhalten. Existenz- und M-Regularitätszertifikate werden getrennt übernommen.

## 3. Zwei feste Originalzeilen je Ordnung

| Ordnung | D4-Label / G-Index | D5-Label / G-Index |
| --- | --- | --- |
| N25 | density_w4 / 0 | density_w5 / 1 |
| N26 | density_w4 / 0 | density_w5 / 1 |

Die Indizes sind nullbasiert und gegen beide gespeicherten Labelregister
zu prüfen. Alle rationalen Koeffizienten, Vorzeichen und Normierungen der
G-Zeilen bleiben erhalten. Die Quelleninspektion fand neun Terme je Zeile;
dies ist im neuen Eingabegate erneut zu prüfen. Abweichungen ergeben
NOT_CERTIFIED, ohne Ersatzzeile oder alternative Auswahl.

Die volle aktive Quellvariablenmenge wird lexikographisch geordnet:
46 Variablen in N25 und 48 in N26. Alle Monome speichern vollständige
Exponentenvektoren. Quellzeilen und abgeleitete Polynome müssen pbar-frei
sein. Es werden keine pbar-Intervalle ergänzt.

Festgelegt sind allein Sρ_N=D4_N+D5_N und Hρ_N=D4_N−D5_N.
Auf jeder ursprünglichen stationären Lösung gelten Sρ_N=Hρ_N=0.
Umgekehrt gewinnen D4_N=(Sρ_N+Hρ_N)/2 und D5_N=(Sρ_N−Hρ_N)/2 die beiden
Originalzeilen genau zurück. Sρ bleibt Herkunftsbeleg und wird nicht auf
Boxen bewertet.

## 4. Eine vorbestimmte monische Division je Ordnung

N25 und danach N26 werden verarbeitet. Hρ wird als Polynom in y4 über
dem Ring aller übrigen aktiven Variablen durch y4−y5 dividiert:

    Hρ_N = K_N (y4−y5) + E_N,
    E_N unabhängig von y4,
    E_N = Hρ_N|_{y4=y5}.

K und E sind neue Ergebnisnamen dieses Auftrags; sie ersetzen weder A/R
noch bestehende Matrixnamen. E≡0 oder Nullfreiheit von K werden nicht
vorausgesetzt. Die Substitution definiert nur den algebraischen Rest.

Die Hauptkonstruktion benutzt die feste expandierte Monomregel: Ein
Term c·m·y4^e mit y4-freiem m trägt c·m·y5^e zu E bei. Für e>0 trägt er
c·m·Summe(k=0,…,e−1) y4^(e−1−k)y5^k zu K bei; für e=0 ist der
K-Beitrag null. Gleiche Monome werden mit exakten rationalen Koeffizienten
addiert. Alternative Darstellungen, Faktoren, Zeilen oder
Eliminationsvariablen werden nicht gesucht.

Eine getrennte Implementierung verwendet eigene monische Langdivision.
Sie prüft jede Koeffizientenzelle von Summe, Differenz, beiden
Rückidentitäten, Hρ=Kδ45+E und Restsubstitution sowie die y4-Freiheit von E.
Volle D4/D5/Sρ/Hρ/K/E-Termlisten und Identitätszellen werden gespeichert.
Ein Nullpolynom ist eine explizite leere Termliste mit bestandener Prüfung.

Vor dem ersten Lauf werden Plan, Quellliste, Codes, kanonische
Serialisierung und Umgebung versiegelt. Je Implementierung sind genau
zwei wissenschaftliche Konstruktionen vorgesehen. Je Ordnung gelten
240 Sekunden und 200000 Monome in jedem expliziten Ergebnis-Dictionary,
beobachtet nach jedem Monombeitrag. Abbruch oder verletzte Identität
ergeben NOT_CERTIFIED, ohne Ersatzalgorithmus.

Durch δ45, K, E, den bisherigen A-Quotienten oder einen anderen variablen
Ausdruck wird nicht dividiert. Es gibt keine Gröbnerbasis, weitere
Faktorisierung, zusätzliche Elimination oder neue Minorenwahl. Beide
Identitätsregister und ihre Gegenprüfungen werden vor der ersten neuen
Boxbewertung erneut versiegelt.

## 5. Genau dieselben 32 Archivboxen

Fallfolge: N25/N26, jeweils heavy/light, jeweils m=20,…,27. Gelesen wird
nur der ursprüngliche volle final_state, gebunden an den historischen
source_final_state_sha256, Heldaten und Slots. Keine neue Wurzel, kein
Mittelpunkt und kein Parameterpunkt sind vorgesehen.

Je Fall wird K und danach E genau einmal als vollständig expandierte
Monomsumme bewertet. Rationale Variablenprodukte folgen der gebundenen
Namensfolge, Summen der aufsteigenden vollständigen Exponentenfolge.
Gerade Potenzen nullhaltiger Intervalle erhalten Untergrenze null.
Das Nullpolynom erhält [0,0] mit leerer Spur und zählt als eine Bewertung.

Das ergibt höchstens 64 neue Polynomintervallbewertungen je Implementierung.
Alle Monom-, Potenz-, Produkt- und Summenintervalle werden gespeichert und
nach getrennten Erstversiegelungen vollständig verglichen. K/E-Bereiche
bleiben allgemeine Einschliessungen; ein Zusatzversuch über ihre exakte
Bildmenge ist nicht vorgesehen.

Keine gesonderte Bewertung von Sρ, Hρ, δ45, A, R oder dem alten Minor
ist erlaubt. Archivierte A/R- und Faktorintervalle werden nur gelesen.
Keine Teilbox, Kontraktion, Intervallschnitt, veränderte Nullgewichte oder
Einsetzung y4=y5 in eine Zustandsbox sind erlaubt.

## 6. Unveränderliche Schlussregeln

Sei Σ_c die ursprüngliche stationäre Lösungsmenge im unveränderten
Archivfall c. Auf Σ_c gilt K_Nδ45+E_N=0.

| Geprüfte Voraussetzung | Gültiger Schluss auf Σ_c | Rangstatus |
| --- | --- | --- |
| K-Intervall nullfrei und E-Intervall genau [0,0] | δ45=0; der bisherige feste Minor ist stationär null | OPEN |
| E-Intervall nullfrei ohne Zertifikatswiderspruch | δ45≠0; mit den fünf geerbten nullfreien Faktoren ist der feste Minor ungleich null | Rang C=6; unter geerbter M-Regularität auch Rang D_q u=6 |
| Keine dieser Voraussetzungen | Dieser Test entscheidet δ45 nicht | OPEN |
| Quelle/Siegel/Budget/Identität verletzt oder Existenzwiderspruch | Kein zertifizierter wissenschaftlicher Schluss | NOT_CERTIFIED |

Die Nichtnullregel benötigt keine Division durch K: δ45=0 würde E=0
erzwingen und dem nullfreien Restintervall widersprechen. K≡0 oder
K(B_c)=[0,0] mit nullfreiem E widersprechen stationärer Existenz und dürfen
kein Rangzertifikat ergeben. Ein Delta-Nullschluss darf keinem geerbten
nullfreien Delta-Intervall widersprechen; ein Nichtnullschluss darf keinem
geerbten [0,0]-Delta widersprechen. Alte A/R-Befunde bleiben unveränderte
Konsistenzvoraussetzungen.

Falls δ45=0 bewiesen wird, folgt aus der alten Identität H=Aδ45+R=0 auf
derselben stationären Menge auch R=0. Das ist ein logischer Schluss auf
Σ_c, kein Nullpolynom-Beweis für R und keine neue R-Intervallbewertung.
In diesem Auftrag folgt daraus weder w4=w5 noch eine physikalische
Symmetrie.

Ein Nullminor beweist keinen gesamten Rangabfall. Andere Minoren oder
die vollständige C-Matrix benötigen einen eigenen begrenzten Auftrag.

## 7. Nachweise und physikalische Grenze

Vorgesehen sind vollständige unveränderte Quellen, getrennte exakte
Arithmetiken, Theorieaudit, echte Erstlaufbelege und zwei tatsächlich
beobachtete lesende Replays des finalen neuen Pakets. Diese wiederholen
dieselben Fälle und keine zusätzliche wissenschaftliche Auswahl.
Ergebnisreferenzen und echte Prozessnachweise bleiben getrennt.
Interne Zeitstempel sind keine externe Präregistrierung.

Untersucht wird die vorhandene mathematische Stationaritätsrelation.
Neue Randgleichungen Q_q=0, Materiequellen, Wirkungsterme, physikalische
Anfangsregeln und physikalische oder eichreduzierte Freiheitsgradzählungen
gehören nicht dazu.

**NEXT_CONTRACT_NOT_RUN; P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.
Physikalischer Randimpuls, Materietransfer und retardierte Dynamik
NOT_DERIVED; gemeinsame vollständige physikalische Anfangspräparation
und gemeinsame N25/N26-Bildüberlappung NOT_PROVED.**
