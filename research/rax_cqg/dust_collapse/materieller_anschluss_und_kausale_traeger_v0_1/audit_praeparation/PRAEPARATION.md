# Gemeinsame materielle Präparation und kanonische Speicherressourcen

**8. Dezember 2026. Ergebnis: algebraischer Audit PASS; gemeinsame materielle Anfangspräparation und native Herleitung der Gerätepräparation nicht nachgewiesen.** Geprüft wurde der veröffentlichte Stand nach PR #460, Commit `1531a7aaf33afd6f3e1cb3c944e71942fa0bf4f3`. Der Audit verändert keine alte Studie, keine Quelle und keinen Präparationsparameter zum Zweck einer besseren Auslese.

Zwei neue Aussagen sind exakt verfügbar. Erstens sind in jeder der 32 archivierten Fortsetzungen acht alte Uhrintervalle und sieben alte Gewichtsintervalle vom N23-Hintergrund desselben Massenzweigs getrennt. Der gemeinsame geometrische Sender v21 besitzt damit keine gemeinsame archivierte materielle Uhr-/Gewichtspräparation. Zweitens benötigt der übernommene kanonische Referenzzustand die ausdrücklich hinzugefügten unabhängigen Speicher. Er folgt nicht aus den sieben festen skalaren Präfixwerten. Die jetzt ausdrücklich übernommene volle N19-Gaußpräparation ist mathematisch konsistent, aber eine zusätzliche Modellannahme.

## 1. Daten und Vergleichsvertrag

Der Originalsnapshot enthält 34 stationäre Zustände: je einen N23-Zustand für light und heavy sowie je acht N25- und acht N26-Fortsetzungen pro Massenzweig. Jeder Fortsetzungszustand wird ausschließlich mit dem N23-Zustand **derselben** Familie verglichen. Ein Gleichheitsanspruch zwischen light und heavy wird nicht gestellt.

Alle 23 alten Ereignisse werden anhand ihrer ursprünglichen Ordnungszuordnung verglichen. Die Einschränkung der N25-/N26-Ordnungen auf diese Ereignisse stimmt exakt mit N23 überein; N23 ist in beiden Fortsetzungen ein Anfangsideal. Dies ist eine Aussage über die Ordnung. Eine Gleichheit ihrer materiellen Feldbelegungen folgt daraus nicht.

Die archivierten Uhren heißen y. Unter der bereits festgelegten gemeinsamen Normierungsbrücke

\[
T=\sqrt{\frac{2}{19a}}\,y,\qquad a>0,
\]

bleibt jede Intervalltrennung erhalten. Der Faktor darf dabei nicht nachträglich endtypabhängig geändert werden.

Die Ausschlüsse gelten in dieser **festgehaltenen Archiv-Normierung und Randkalibrierung**. Sie sind keine universelle Aussage nach beliebigen endtypspezifischen Eich-, Einheiten- oder Uhrenumparametrisierungen. Solche Änderungen und ihre Verträglichkeit mit der Wirkung wurden nicht untersucht; ein zusätzlicher Eich-Fit wird nicht vorgenommen.

Der Prüfer unterscheidet vier Fälle: identischer Punktwert, identische nichtpunktförmige Einschließung, überlappende verschiedene Einschließungen und disjunkte Einschließungen. **Nur im ersten Fall ist die Gleichheit des eingeschlossenen Einzelwerts bereits durch die Intervallinformation erzwungen.** Identische Einschließungen können verschiedene exakte Werte enthalten. Überlappung beweist weder eine gemeinsame Lösung noch die gemeinsame Erfüllbarkeit der übrigen Gleichungen.

## 2. 480 exakte Trennungszertifikate

In sämtlichen 32 Vergleichen ergeben sich dieselben disjunkten Ortsmengen:

| Größe | Vom N23-Zustand derselben Familie getrennte alte Orte |
| --- | --- |
| Rohuhr y und damit die gemeinsam normierte Uhr T | v15,v16,v17,v18,v19,v20,v21,v22 |
| Staubgewicht w | v4,v5,v6,v16,v18,v19,v21 |

Damit sind **1 472 rationale Intervallvergleiche** ausgeführt und **480 positive Trennungslücken** zertifiziert. Für jeden Ausschluss enthält das Ergebnisregister beide unveränderten Originalintervalle, ihre Reihenfolge und die exakte rationale Lücke. Beispielsweise wird bei einer höheren Fortsetzungseinschließung die strikte Aussage

\[
\sup I_{N23}<\inf I_{\rm Fortsetzung},\qquad
\inf I_{\rm Fortsetzung}-\sup I_{N23}>0
\]

gespeichert. Es werden keine gerundeten Mittelpunkte als Gleichheits- oder Ausschlussbeweis verwendet.

**Der gemeinsame alte Sender v21 ist in beiden Größen betroffen.** Derselbe Ortsname und derselbe äußere skalare Stellbefehl sind deshalb noch keine identische materielle Senderpräparation. Auch früher liegende Gewichte v4,v5,v6 unterscheiden sich schon. Eine Auslese dieser vorhandenen Unterschiede wäre keine erst durch den späteren Skalarpuls erzeugte Information.

Die unterschiedlichen Daten sind stationär nachgelöste Zustände. Der Audit interpretiert sie nicht als physisch rückwärts laufenden Prozess. Er zeigt, dass sie als Beleg für eine unveränderte gemeinsame retardierte Vorgeschichte nicht genügen.

## 3. Das größte noch nicht ausgeschlossene Anfangsideal

Für eine Ortsmenge K sei

\[
I(K)=\{x\in K:\downarrow x\subseteq K\}.
\]

Bei transitiver Ordnung ist dies das eindeutig größte Anfangsideal, das vollständig in K liegt. Hier ist K die Menge alter Orte, an denen die Uhren- **und** Gewichtsintervalle aller 17 Zustände derselben Familie eine gemeinsame komponentenweise Überlappung besitzen.

In beiden Familien gilt exakt

\[
K=\{v0,v1,v2,v3,v7,v8,v9,v10,v11,v12,v13,v14\},
\qquad I(K)=\{v0,v1,v2,v3\}.
\]

Dasselbe Viererideal ergibt sich bereits für jeden der 32 einzelnen Vergleiche. Das Register enthält für jedes ausgeschlossene alte Ereignis einen eigenen disjunkten Ort oder einen disjunkten Vorgänger als Maximalitätszeugen. Die weiteren überlappenden Orte können somit kein größeres gemeinsames Anfangsideal bilden.

| Aussage | heavy | light |
| --- | --- | --- |
| Größtes Anfangsideal, das durch die Intervallinformation nicht ausgeschlossen wird | v0,v1,v2,v3 | v0,v1,v2,v3 |
| Orte mit identischen Punktintervallen für beide Größen y und w | v2 | v0,v1,v2 |
| Größtes Ideal, dessen gemeinsame Werte allein durch solche Punktintervalle feststehen | leer | v0,v1,v2 |
| Existenz einer gemeinsamen exakten gekoppelten Anfangslösung | nicht bewiesen | nicht bewiesen |

Das leere Punktintervall-Ideal in heavy bedeutet **nicht**, dass eine gemeinsame Anfangspräparation unmöglich wäre. Die Uhren an früheren Punkten sind dort durch nichtpunktförmige Intervalle eingeschlossen. Der Snapshot allein entscheidet ihre exakte Gleichheit nicht. Das Viererideal ist eine notwendige Kompatibilitätsgrenze, kein neuer Existenzsatz.

Identische gespeicherte Uhrintervalle treten innerhalb einer Familie an v0,v1,v2,v3 und v7,v8,v9,v10 auf. Die letzteren vier Orte sind zukünftige Kragendaten, keine zusätzlich gewonnenen Anfangsdaten. Bei den Gewichten kommen die exakt leeren Orte v15,v17,v20,v22 hinzu; deren Uhren unterscheiden sich trotzdem.

Die abstrakten vorgeschalteten Punkte p0,…,p6 des skalaren Quellenversuchs sind davon zu unterscheiden. Für sie wurden sieben **Skalarwerte** null festgelegt. Der Originalsnapshot bezeichnet ihre frühen materiellen Felder ausdrücklich als nicht spezifiziert. Es gibt darin keine daraus abgeleitete T-/w-Präparation und keine sieben präparierten kanonischen Speicherpaare.

### Tatsächlich gehaltene Zeitanker

In allen 17 Zuständen einer Familie ist y(v2) ein exakt identischer Punktwert: −3 für heavy und −3073/1024 für light. Schon die Erhaltung dieses vergangenen Zeitankers schließt eine nichttriviale globale Verschiebung y↦y+b aus. Zusätzlich gilt in beiden Familien exakt y(v7)=2. Werden beide unterschiedlichen Werte erhalten, hat die globale affine Abbildung y↦αy+b eindeutig α=1 und b=0. v7 ist hierbei ein **zukünftiger Randanker**, kein zusätzliches Anfangsdatum. Light besitzt außerdem bereits die beiden vergangenen exakten Anker y(v0)=−5 und y(v1)=−4.

Diese Anker sind vorhandene Daten, keine nachträgliche Kalibrierung. Einfache globale Verschiebungen beziehungsweise affine Änderungen, die diese gehaltenen Werte bewahren sollen, beseitigen daher die dokumentierten Unterschiede nicht. Allgemeinere branchspezifische Eichänderungen werden damit nicht universell ausgeschlossen. Auch w(v0)=1/8 ist in sämtlichen Zuständen exakt gehalten; eine einheitliche multiplikative Gewichtsänderung, die gerade diesen Wert bewahrt, hat zwingend Faktor 1.

## 4. Was PR #460 über die Gerätepräparation tatsächlich festlegte

Die dort verwendete zusätzliche Gatefamilie ist linear und kanonisch. Für den Feldtransport gilt \(F=(I-L)^{-1}\); der Impulsblock ist \(F^{-\mathsf T}\). Diese vollständige Phasenraumkarte bestimmt noch keinen Anfangszustand.

Der damalige kanonische Prüfvertrag legt numerisch die unabhängigen **Positionsvarianzen** fest: 1/2 für jedes Feldgedächtnis sowie 1 für Sender und Zeiger. Daraus folgt die Q-Kovarianz. Die P-Varianzen und QP-Kreuzkovarianzen sind in diesem konkreten Vertrag nicht numerisch festgelegt. Sie werden ihm im vorliegenden Audit nicht rückwirkend hinzugefügt.

Mit n Feldspeichern und zwei Sonden gilt für die dortige aktive Karte Q

\[
\Sigma_{QQ}=Q\,\operatorname{diag}(\underbrace{1/2,\ldots,1/2}_{n},1,1)Q^{\mathsf T}.
\]

Aus den gepinnten tatsächlichen Matrizen wurde erneut exakt berechnet:

| PR460-Geometrie mit r* | Feldpaare n | Gesamtzahl kanonischer Paare | Voller Q-Kovarianzrang | Determinante der Q-Kovarianz |
| --- | ---: | ---: | ---: | --- |
| N23 | 27 | 29 | 29 | 2⁻²⁷ |
| N25 | 29 | 31 | 31 | 2⁻²⁹ |
| N26 | 30 | 32 | 32 | 2⁻³⁰ |

Die beiden alten Anschlussvarianten ergeben dieselben Ressourcenränge. Der aktive Sender v21 ist dabei derselbe wie in PR460. Die aus dem vollständigen Kovarianzblock entnommene Zeigervarianz stimmt in allen sechs Fällen exakt mit dem alten Register überein. Es wird kein neuer Quellort ausgewählt.

Für zunächst beliebige Anfangsblöcke gilt allgemein

\[
\Sigma'_{QQ}=Q\Sigma_{QQ}Q^{\mathsf T},\quad
\Sigma'_{PP}=P\Sigma_{PP}P^{\mathsf T},\quad
\Sigma'_{QP}=Q\Sigma_{QP}P^{\mathsf T}.
\]

Die letzten beiden Ausdrücke dürfen erst numerisch ausgewertet werden, wenn ihre Anfangsblöcke ausdrücklich spezifiziert sind.

## 5. Neue ausdrückliche Übernahme der vollständigen N19-Präparation

Für die jetzige begrenzte Kontrollaufgabe auf **vorhandenen** Ordnungen ohne r* wurde vor ihrer Rechnung ausdrücklich die bereits im N19-Original definierte vollständige Präparation übernommen. Die unveränderte Funktion `magnitude(var, mode)` liefert

| Freiheitsgrad | Q-Varianz | P-Varianz |
| --- | ---: | ---: |
| Jeder zusätzliche Feldspeicher | 1/2 | 1/2 |
| Sender A | 1 | 1/4 |
| Zeiger D | 1 | 1/4 |

Der N19-Originaltext nennt dazu unabhängige reine Produkt-Gaußzustände in Einheiten ℏ=1. Die neue Aufgabe setzt sämtliche Anfangskreuzkovarianzen ausdrücklich auf null. Diese Festlegung ist eine zusätzliche mathematische Modellpräparation; sie wird weder aus positiven Staubgewichten abgeleitet noch als nachträgliche Vervollständigung des alten PR460-Vertrags ausgegeben.

Der neue Ressourcenaudit betrachtet die vollständige transportierte Feldspeicher-Kovarianz mit zwei unabhängigen Sonden **vor** deren Sender-/Detektorkopplung. Er wählt dafür keinen neuen Empfänger. Das Entfernen des maximalen geometrischen Testpunkts r* lässt den alten Feldtransportblock unverändert. Dieser Block wurde gegen den direkt aus den gepinnten Ordnungen assemblierten Operator geprüft.

Für diesen Grundzustand lauten die vollständigen Blöcke

\[
\Sigma_{QQ}=\operatorname{diag}\left(\tfrac12FF^{\mathsf T},1,1\right),\qquad
\Sigma_{PP}=\operatorname{diag}\left(\tfrac12F^{-\mathsf T}F^{-1},\tfrac14,\tfrac14\right),\qquad
\Sigma_{QP}=0.
\]

Alle **10 580 QQ- und PP-Koeffizienten** der sechs vorhandenen Ordnungen sind im Ergebnisregister exakt gespeichert. Sie werden als ganzzahlige Matrizen für das Vierfache der jeweiligen Kovarianz angegeben; Rundungen sind nicht nötig. Geprüft sind beide Produkte \(\Sigma_{QQ}\Sigma_{PP}=\Sigma_{PP}\Sigma_{QQ}=I/4\), die exakten Determinanten und damit

\[
\Sigma\Omega\Sigma=\frac{\Omega}{4}.
\]

| Vorhandene Ordnung ohne r* | Feldpaare | Gesamtpaare m | Phasenraumdimension und Kovarianzrang | Determinante der vollen Kovarianz |
| --- | ---: | ---: | ---: | --- |
| N23 | 26 | 28 | 56 | 4⁻²⁸ |
| N25 | 28 | 30 | 60 | 4⁻³⁰ |
| N26 | 29 | 31 | 62 | 4⁻³¹ |

Alle symplektischen Eigenwerte sind exakt 1/2. Die positiv definite Kovarianz beschreibt innerhalb des ausdrücklich zusätzlichen kanonischen Modells einen zulässigen reinen Gaußzustand. Nachfolgende deklarierte lineare symplektische Gates erhalten den vollen Rang und die symplektischen Eigenwerte. Sie können dennoch die Kovarianz und Reinheit einzelner ausgelesener Teilsysteme verändern. Eine Aussage über die physische Herkunft dieses Zustands oder über zuverlässige Endtypklassifikation folgt aus der globalen Reinheit nicht.

## 6. Ressourcenbilanz und Grenze des Rangarguments

Die drei Eingaben sind verschieden:

| Anfangsangabe | Verfügbare Struktur |
| --- | --- |
| Sieben feste Skalarwerte | Sieben deterministische Zahlen; Zufallskovarianz null; keine vorgegebenen konjugierten Impulse |
| Hypothetisch sieben kanonische Paare | Vierzehn reelle Phasenraumkoordinaten; lineare Ausgangskovarianz höchstens Rang 14 |
| Dieselben sieben Paare plus zwei unabhängig bereitgestellte Sondenpaare | Achtzehn reelle Eingangskoordinaten; lineare Ausgangskovarianz höchstens Rang 18 |
| Tatsächlich verwendetes neues Zusatzgerät | 28,30 beziehungsweise 31 kanonische Paare mit den oben vollständig präparierten Kovarianzen |

Für eine lineare Abbildung z↦Mz gilt

\[
\operatorname{rank}\operatorname{Cov}(Mz)
\le \operatorname{rank}\operatorname{Cov}(z)
\le \dim z.
\]

Schon der volle Q-Kovarianzrang 28,30 beziehungsweise 31 überschreitet daher die großzügige Eingangsgrenze 18. Die vollständige nichtentartete kanonische Phasenraumstruktur besitzt Rang 56,60 beziehungsweise 62. Soll sie geschlossen aus hypothetischen sieben Anfangspaaren und zwei Sondenpaaren realisiert werden, wären innerhalb dieser kanonischen Beschreibung zusätzlich 19,21 beziehungsweise 22 Paare erforderlich. Die tatsächlichen sieben festen Skalarwerte stellen diese hypothetischen sieben Paare noch gar nicht bereit.

Dies ist ein Befund über die deklarierte lineare/Gauß-Abbildung und ihren kanonischen Phasenraum. Es ist **kein** universeller Informations-No-Go, kein Ausschluss nichtlinearer Modelle und keine Aussage über beliebige Hilbertraumkodierungen.

Außerdem ist dieselbe lokale Varianzvorschrift auf den drei Endtypen zunächst eine **Familie von Zuständen auf unterschiedlich großen zusätzlichen Phasenräumen**. Damit ist noch kein gemeinsamer Anfangszustand über alle Fortsetzungen konstruiert. Dafür wären eine erklärte Einbettung, unabhängig bereitgestellte Ancillas oder eine kausale Regel zur Bereitstellung neuer Speicher nötig. Der vorliegende Audit fügt keine solche Regel hinzu.

## 7. Was positive Materialität nicht festlegt

Der gepinnte native Vertrag `CST-DUST-KG-MIN-v0.1` enthält T, w und Φ. Er bezeichnet die direkte Staub-Skalar-Kopplung als null und erklärt ausdrücklich, dass seine Erweiterung auf w=0 beziehungsweise w>0 keine Stratum-Wellenfunktionen und kein physikalisches Quantenmaß auswählt.

Ein positiver Gewichtsrecord kann deshalb innerhalb der bisherigen Ausleseregel einen materiellen Ort markieren. Aus der Ungleichung w>0 folgen allein jedoch weder die hier verwendeten Gerätepositionen und Impulse, deren symplektische Form Ω, ihre Kommutatoren, die Gerätewellenfunktion noch die gespeicherte Recorddynamik. Ω gehört in diesem Versuch zur ausdrücklich hinzugefügten Definition des kanonischen Apparats.

Die vorhandenen zusätzlichen Hamilton-Gates und materiellen Gerätewirkungen bleiben nutzbare mathematische Modelle. Ihre Verbindung zu derselben quellenunabhängigen nativen Anfangspräparation ist ein gesonderter Nachweis. Der vorliegende Audit ersetzt ihn nicht durch eine erfolgreiche Klassifikation oder durch neue präparationsabhängige Parameter.

## 8. Reproduktion und Status

Im Verzeichnis `audit_praeparation` genügt Python ab 3.10 mit der Standardbibliothek:

```sh
python3 -B pruefen.py --check
```

Der Prüfer kontrolliert neun gepinnte Originaldateien anhand von Git-Blob-SHA-1, SHA-256 und Größe. Danach berechnet er sämtliche Intervallzertifikate, die beiden Arten maximaler Ideale sowie die alten Q- und neuen vollständigen Kovarianzregister. Der Vergleich ist deterministisch und verändert im Modus `--check` keine Datei. Die alten Vollsuiten werden nicht wiederholt.

**Status:** Daten-/Ressourcenaudit PASS; gemeinsame materielle Anfangspräparation NOT_ESTABLISHED; native Herleitung der Gerätepräparation NOT_DERIVED; Endtypklassifikation NOT_ESTABLISHED; P3 HOLD; acht Pilotradien und 60 P3-Prüfpunkte NOT_RUN.

## Gepinnte Quellen

- [PR460-Studie im geprüften Commit](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/1531a7aaf33afd6f3e1cb3c944e71942fa0bf4f3/research/rax_cqg/dust_collapse/gemeinsame_wirkung_und_materieller_empfaenger_v0_1).
- [Originaler Stationaritätssnapshot](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1531a7aaf33afd6f3e1cb3c944e71942fa0bf4f3/research/rax_cqg/dust_collapse/gemeinsame_wirkung_und_materieller_empfaenger_v0_1/audit_geometrie/eingaben/Stationaritaetsdaten.json.gz).
- [Alter kanonischer Prüfvertrag](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1531a7aaf33afd6f3e1cb3c944e71942fa0bf4f3/research/rax_cqg/dust_collapse/gemeinsame_wirkung_und_materieller_empfaenger_v0_1/Kanonischer_Pruefvertrag.md).
- [N19-Originalcode mit den Q- und P-Varianzen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1531a7aaf33afd6f3e1cb3c944e71942fa0bf4f3/research/rax_cqg/dust_collapse/gemeinsame_wirkung_und_materieller_empfaenger_v0_1/archiv_detektor/n19_sender_detektor_und_gespeicherte_pulsantwort_v0_1/feldkraft.py).
- [N19-Originaltext zur reinen Produkt-Gaußpräparation](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1531a7aaf33afd6f3e1cb3c944e71942fa0bf4f3/research/rax_cqg/dust_collapse/gemeinsame_wirkung_und_materieller_empfaenger_v0_1/archiv_detektor/n19_sender_detektor_und_gespeicherte_pulsantwort_v0_1/README.md).

`Herkunft.json` enthält die vollständigen konkreten Pfade und Hashes aller neun lokalen Quellkopien.
