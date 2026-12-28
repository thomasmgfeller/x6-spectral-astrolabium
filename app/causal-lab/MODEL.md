# Brücken prüfen und gezielt ändern

Der Prüfer beantwortet eine einzige Modellfrage. Bleibt der Betrag jeder normierten Ortsreaktion strikt unter 25 000, wenn die angegebenen Brückenbedingungen gelten? Das ist eine Testvorgabe ohne zugewiesene technische Einheit. Ein positiver Befund gilt nur innerhalb der folgenden Modellfamilie.

## NS1 und NS4 · Vertrag und X6-Basis

Vier benannte, disjunkte Sechserstämme A, B, C und D besitzen genau drei direkte Brücken in einem einfachen, zusammenhängenden, ungerichteten Kontaktgraphen. Damit ist der Graph ein Baum. Die Kontaktkanten stellen die gemeinsamen maximalen Orte der [N262-Konstruktion](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5aa68804ffb68f243b9aef52310cbaea475e38b9/research/rax_cqg/dust_collapse/x6_scale_n259_n298_v1_0/pruefung/grad/Herleitung.md) dar. Die einzelnen Ereignisse der vollständigen Ordnung bleiben gerichtet. Es gelten vier feste Anfangsgewichte je Stamm, die ursprünglichen Elternlisten, q = 1,7 und r = 1,8, alle Brücken bei 4,80 sowie die erlaubte Wiederverwendung von Meldungen. Weitere Kontakte, Kapazitäten, Messfehler oder Fristen sind hier ausgeschlossen.

Der **Zustand** ist ein sechsstelliger Text in der Reihenfolge AB AC AD BC BD CD. Eine 1 bestätigt eine Brücke, eine 0 schliesst sie aus und ein Fragezeichen lässt sie offen. Im Code sind die Indizes 0 bis 5. Mehrdeutige Texte bedürfen einer Klärung vor der Modellrechnung. Formatfehler lösen einen Fehler aus. Inhaltliche Konflikte sind ein eigenes Ergebnis.

[model.js](model.js) verwendet den bewiesenen Gradsatz N263 und die auf neun Nachkommastellen gerundeten Spitzen aus N264. In dieser Familie reicht ein Maximalgrad von höchstens zwei zur positiven Entscheidung aus und ist dafür notwendig. Die gerundeten Anzeigen entscheiden keine Grenzfälle. Ein eigenständiger Python-Lauf prüft die Zuordnung anhand aller Ortsreaktionen nach.

| Form | Bäume mit Namen | Maximalgrad | Spitze in Modellwerten |
|---|---:|---:|---:|
| Pfad | 12 | 2 | 22 324,012998342 |
| Stern | 4 | 3 | 30 449,403203952 |

Alle 16 Bäume besitzen dieselbe Gesamtwirkung. Sie allein könnte die Lastgrenze nicht entscheiden. Umgekehrt liefert eine reine Gradprüfung nach Übernahme von N263 dieselben Urteile wie die volle Rechnung. Damit ist auf diesen Fällen kein zusätzlicher Genauigkeitsgewinn durch eine laufende X6-Vollrechnung zu erwarten.

## NS3 und NS5 · Konflikt oder Gegenbeispiel

`X6Model.solve(state)` filtert die 16 Bäume nach allen bekannten Angaben. `paths` und `stars` enthalten die verbleibenden Bäume als vollständige Texte. Sie dienen als nachprüfbare Zeugen.

| Ergebnis | Bedingung | Eingaben |
|---|---|---:|
| `pass` | Nur Pfade möglich | 288 |
| `fail` | Nur Sterne möglich | 72 |
| `open` | Ein Pfad und ein Stern sind jeweils möglich | 163 |
| `conflict` | Kein passender Baum | 206 |

Bei einem Konflikt benennt `conflict` eine Teilmenge der Indizes mit der kleinsten Anzahl widersprüchlicher Angaben. Es kann andere gleich kleine Mengen geben. Kein Eintrag wird geändert. Bei 84 Eingaben ist die Lastfrage trotz mehrerer möglicher Bäume entschieden. Diese Zahlen zählen alle 3⁶ Eingaben, darunter verschiedene Beschreibungen derselben Kandidatenmenge. Sie sind keine Eintrittswahrscheinlichkeiten.

## NS6 · Welche Frage entscheidet am schnellsten?

Jede zulässige Rückfrage klärt eine einzelne Brücke fehlerfrei zu gleichen Kosten. Für eine nichtleere Kandidatenmenge W mit einheitlichem Urteil ist die nötige Tiefe null. Andernfalls gilt für alle Kanten i, deren beide Antworten möglich sind,

```text
D(W) = 1 + min_i max(D(W mit i = 0), D(W mit i = 1)).
```

Jede gültige Strategie muss beide Antwortzweige abdecken. Der erste Schritt einer optimalen Strategie minimiert daher deren grössere Resttiefe. Jede Verzweigung verkleinert W strikt. Die Rekursion liefert durch Induktion das Optimum. `depth` nennt die garantierte Höchstzahl verbleibender Fragen und `next` alle optimalen ersten Kanten. Bei Konflikten bleibt `next` leer und die zurückgegebene Null ist kein gültiges Lasturteil.

| Nötige Fragen im ungünstigsten Fall | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Widerspruchsfreie Eingaben | 360 | 120 | 30 | 12 | 1 |

Bei `1??1??` sind AB und BC vorhanden. Nur die Frage nach BD entscheidet in jedem Fall mit einer einzigen Antwort. Ein Ja ergibt einen Stern. Bei Nein bleiben zwei Pfade.

## NS7 und NS8 · Eingriff bei unvollständigem Wissen

`X6Model.intervene(state, removeIndex, addIndex)` nimmt dieselbe vorab festgelegte Änderung an jedem passenden Ausgangsbaum vor. Es muss eine vorhandene Brücke entfallen und eine andere, bisher fehlende hinzukommen. Alle anderen Kanten und die Modellpräparation bleiben gleich. Das Ergebnis muss zusammenhängend sein. Die Beobachtungen beschreiben den Zustand vor dem Eingriff. Die Zustände nach dem Eingriff werden weder als neue Beobachtungen gespeichert noch als reale Handlungen ausgeführt.

Jede Zeile von `rows` bindet den Ausgangsbaum an seinen Folgezustand. Gleiche Kanten (`same`), eine fehlende Ausgangskante (`missing`), eine schon vorhandene Zielkante (`present`) oder der Verlust des Zusammenhangs (`disconnected`) ergeben `after = null`. Schon eine einzige ungültige Zeile sperrt das Gesamturteil mit `invalid`. Bei widersprüchlichen Ausgangsdaten gilt `conflict`. Andernfalls bestimmt die Menge der Folgezustände das Urteil wie oben. Ein universeller Erfolg darf sich auf keine verdeckte Auswahl günstiger Ausgangsbäume stützen.

**Beispiel.** Bei `001?1?` sind AD und BD sicher, AB und AC ausgeschlossen. Die Zustände vor und nach dem Tausch von AD gegen AC sind wie folgt gepaart.

| Vorher | Nachher | Lasturteil | Änderung der Spitze, gerundet |
|---|---|---|---:|
| `001011` | `010011` | Stern → Pfad | −8 125,39 |
| `001110` | `010110` | Pfad → Pfad | 0 |

Nach dem Eingriff hält das Modell die Grenze in beiden Fällen ein. Dass die Spitze zwingend sinkt, widerlegt die zweite Zeile. Das ist eine bedingte kontrafaktische Aussage im vorgegebenen Strukturmodell. Weder der tatsächliche Ausgangsbaum noch eine physische Ursache werden damit identifiziert.

**Vollständiger Test der offenen Fälle.** Bei genau 72 von 163 offenen Eingaben gibt es zwei feste einzelne Tausche, die in allen kompatiblen Bäumen zulässig sind und zur Einhaltung der Grenze führen. Bei den übrigen 91 gibt es keinen. Fasst man identische Mengen möglicher Ausgangsbäume zusammen, bleiben 24 von 91 Mengen mit einem solchen Eingriff. Ein Tausch ist hier die kleinste mögliche Anzahl, da vor dem Eingriff immer mindestens ein Stern möglich ist. Diese Zählung weist weder realen Aufwand noch einen optimalen technischen Umbau nach.

| Mögliche Pfade | Mögliche Sterne | Offene Eingaben | Universell erfolgreiche Tausche je Eingabe |
|---:|---:|---:|---:|
| 1 | 1 | 72 | 2 |
| 2 | 1 | 48 | 0 |
| 4 | 1 | 24 | 0 |
| 2 | 2 | 6 | 0 |
| 6 | 2 | 12 | 0 |
| 12 | 4 | 1 | 0 |

## Reproduktion

Im vollständigen Repository genügen Node.js ab 18 und Python ab 3.10 ohne Zusatzpakete.

```sh
cd app/causal-lab
node test_model.js
python3 -IBS verify_model.py
```

[test_model.js](test_model.js) prüft die JavaScript-Schnittstelle einschliesslich ungültiger Formate und Umkehrbarkeit gültiger Tausche. [verify_model.py](verify_model.py) prüft die SHA-256-Summe des vorhandenen X6-Kerns, erzeugt die 16 Bäume über Prüfer-Wörter und rechnet jeden mit 399 Orten, 72 Zielreaktionen und 236 Vergleichswerten. Beide Schranken der maximalen absoluten Reaktion werden aus den Ortsintervallen gebildet. Der Abstand zur Grenze ist in allen Fällen strikt. Der Python-Prüfer vergleicht alle Kandidatenlisten, prüft die kleinste Konfliktgrösse und sucht das minimale ausreichende Fragebudget unabhängig von der JavaScript-Rekursion.

Die 729 Eingaben mal 36 geordneten Indexpaaren schliessen sechs Anfragen mit gleichen Kanten je Eingabe ein. Der Vergleich umfasst 26 244 Anfragen mit 36 864 zugehörigen Ausgangsfällen, von denen 6 912 den Tausch zulassen. Er ergibt insgesamt 1 596 positive, 408 negative, 264 offene, 16 560 ungültige und 7 416 widersprüchliche Anfragen. Jeder vollständig bekannte Stern besitzt sechs erfolgreiche Einzelschritte. Das ist eine interne Vollprüfung des endlichen Modellraums. Die gemeinsamen X6-Annahmen und die Sprachübersetzung sind dadurch nicht extern validiert. P3 bleibt auf HOLD.
