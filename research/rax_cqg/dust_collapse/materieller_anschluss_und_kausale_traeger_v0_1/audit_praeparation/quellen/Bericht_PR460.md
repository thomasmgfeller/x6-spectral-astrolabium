# CST-DUST · Gemeinsame Wirkung und materieller Empfänger

**8. Dezember 2026. Der Anschluss an PR #459 ist ausgeführt.** An einem einheitlich bestimmten späteren geometrischen Empfangspunkt entstehen jetzt unterschiedliche kausale Antworten: Derselbe äußere Einheitspuls am gemeinsamen alten Ort v21 liefert dort die exakten skalaren Antworten **−1, +1 und +8** für N23, N25 und N26. Das bereits vorhandene kanonische Zusatzgerät reproduziert diese Transferkoeffizienten und speichert einen Zeigerrecord einschließlich sämtlicher Impulsrückwirkungen.

Die physikalischen Grenzen sind ebenfalls konkret geklärt. Die vorhandene gemeinsame Wirkung besitzt auf fester Ordnung **keine direkte Staub-Skalar-Kopplung**. Ein neuer positiv besetzter nativer Staubempfänger kann bei vollständig unveränderter alter stationärer Geschichte die alten freien Uhrgleichungen nicht erhalten. Unter der übernommenen Gaußpräparation des Zusatzgeräts sind die Zeigerfluktuationen zudem sehr groß: Standardabweichungen um **740 000** bei Mittelwertänderungen vom Betrag 1 oder 8. Ein verlässliches physisches Auslesen des Endtyps wurde damit nicht gezeigt.

## 1. Geprüfter Bestand und Aufgabenabgrenzung

Ausgangspunkt ist der veröffentlichte Commit `6989647968c1ba7aa244e3f6a40b1adf58f6e8c6` nach PR #459. Der neue Lauf untersucht den dort genannten Anschlussvertrag: vorhandene gemeinsame Wirkung, vollständige freie Gleichungen, materielle Sender-/Detektorterme und die kausale Lage einer späteren Auslese.

Es wurden drei bestehende Modellbestandteile getrennt rekonstruiert: der native Staub-Skalar-Wirkungskandidat, das materielle Uhr-/Speichergerät und der ausdrücklich hinzugefügte kanonische Feld-/Sondenapparat. Danach wurden der spätere geometrische Empfänger und die Übertragung der vorhandenen kanonischen Gatefamilie ausgeführt. Es wurde kein unbenannter Staub-Skalar-Wechselwirkungsterm ergänzt.

| Bestandteil | Jetzt nachgewiesen | Noch nicht daraus abgeleitet |
| --- | --- | --- |
| Native gemeinsame Wirkung | Null der direkten Skalar-Staub-Mischableitungen bei fester Ordnung | Eine durch Staubdichte erzeugte direkte Skalarquelle |
| Materielles Uhr-/Speichergerät | Vollständige Gerätevariation und unveränderte Records bei unabhängigen Skalarquellen | Skalar-zu-Materie-Transfer |
| Später geometrischer Punkt r* | Retardierte Erreichbarkeit und neue exakte Antworten | Positive materielle Besetzung und eigene physische Uhr |
| Kanonischer Zusatzapparat | Vollständige Sender-/Zeigerkarten mit gespeicherten Records | Herleitung seiner Speicher und Präparation aus dem nativen Staub |
| Positive native Einzelgeburt bei festgehaltener Vergangenheit | Exakter Ausschluss unter dem benannten Vertrag | Ein allgemeiner Ausschluss größerer gemeinsam gelöster Geschichten |

Die schon archivierten stationären Staubpräparationen werden weiterhin nicht als nachgewiesene gemeinsame retardierte Vorgeschichte ausgegeben. Der gemeinsame Senderort und die identische äußere Quellvorschrift sind eine Aussage über die geprüften Ordnungen und das Zusatzgerät.

## 2. Was die vorhandene gemeinsame Wirkung enthält

Der archivierte Kandidat `CST-DUST-KG-MIN-v0.1` lautet in seiner eigenen Normierung:

`S = ℏκ F₄(C) − ½ Σₓ wₓ(Γₓ[T]+1) − ½ Σₓ vₓ(Γₓ[Φ]+μ²Φₓ²)`

`Γₓ[f] = ½ Σᵧ≺ₓ Bₓᵧ(fₓ−fᵧ)²`.

T ist das Staubpotential, w das integrierte Dichtegewicht, Φ ein eigenständiges Skalarfeld. Die geometrischen Volumengewichte v sind im Kandidaten ℓ⁴ und werden nicht mit w gleichgesetzt. Die direkte Staub-Skalar-Kopplung und die Skalar-Selbstwechselwirkung sind ausdrücklich null. Der physische äußere gravitative Randbeitrag ist noch nicht hergeleitet.

Auf fester Ordnung und bei festen Randpräparationen folgt deshalb:

`∂²S/(∂Φₓ∂Tᵧ) = ∂²S/(∂Φₓ∂wᵧ) = 0`.

Alle **3 962** entsprechenden Ableitungen wurden aus der unveränderten Produktimplementierung exakt nachgerechnet. Der Skalar-Hessian ist symmetrisch. Das in PR #459 verwendete retardierte Gesetz `Aφ=j` ist daher weiterhin eine andere, ausdrücklich deklarierte Modellvorgabe; es ist nicht durch bloße Variation dieser Einfeldwirkung entstanden.

Dieser Befund gilt für festes C. Er schließt geometrisch vermittelte Korrelationen in einer gemeinsamen Historiensumme oder zusätzlich deklarierte Wechselwirkungen nicht aus.

## 3. Das materielle Gerät misst Staubuhren

Die vorhandene materielle Gerätewirkung enthält Verbindungen der Form

`Lᵢⱼ = κ wⱼ(ΔX−gΔY)² + δ wⱼ(ΔY)²`

sowie Speicher- und Zeitstempelterme und festgelegte terminale Lasten. Alle sechs freien Gerätepositionen wurden vor der Elimination variiert. Die drei Dichte- und fünf Uhrinkremente sind vollständig dokumentiert. Dabei bleibt sichtbar, dass die alte Gewichtsvorgabe w7 und die Normierungsuhr Y7 feste Daten waren; bei Freigabe wären ihre zusätzlichen Gleichungen zu erfüllen.

Diese Gerätewirkung enthält kein Skalarfeld Φ. **14 gemischte Geräte-/Materie-Skalar-Ableitungen und alle sechs Ableitungen der Recordlösungen nach der unabhängigen Skalarquelle verschwinden exakt.** Bei derselben materiellen Präparation, denselben Lasten und derselben gewählten materiellen Lösungsfamilie bleiben die Records für Skalarquellen −1, 0 und +1 identisch.

Die ursprünglichen materiellen Sender verwendeten Dichtequellen J_w in der Gewichtsvariation. Die neue Quelle j_φ treibt eine Skalarfeldgleichung. Eine Setzung `J_w=j_φ` oder `J_w=φ` wäre eine neue Kopplungshypothese und ist im jetzigen Versuch nicht vorgenommen worden.

Ein direktes Produkt aus dem vollständigen materiellen Geräteproblem und einem separaten skalaren Antwortfunktional ist formal möglich. Bei der vorhandenen Nullkopplung erzeugt es jedoch keinen Skalar-zu-Materie-Transfer.

## 4. Ein gemeinsamer späterer geometrischer Empfänger

Sei M die Menge der alten Staubereignisse, deren archivierte Gewichtsuntergrenze in allen zugehörigen Zuständen derselben Ordnung strikt positiv ist. Es wird genau ein neuer maximaler Skalar-Testpunkt r* mit der Vergangenheit `P=↓M` hinzugefügt.

Diese Regel ist unter gemeinsamer Umbenennung von Ordnung und Materialmarkierung invariant. P ist das eindeutig kleinste Anfangsideal, das **alle** markierten materiellen Quellen enthält. Für die schwächere Aufgabe, nur einzelne späte Quellen zu erreichen, könnten kleinere Ideale genügen. Die Regel ist kein hergeleitetes Geburtsgesetz.

| Ordnung | Positive alte Materialorte | P innerhalb der alten Skalarordnung | Unmittelbare Vorgänger von r* |
| --- | ---: | --- | --- |
| N23 | 19 | v0,…,v22 | v10,v21 |
| N25 | 21 | v0,…,v24 | v10,v24 |
| N26 | 22 | v0,…,v25 | v10,v25 |

Dass P hier jeweils die gesamte alte Staubordnung enthält, wurde aus den Daten geprüft. Beispielsweise ist v22 leer, liegt aber vor dem positiven Ort v21. Die skalaren Hilfsorte b,c und der bisherige Empfänger r gehören nicht zu P. Ihnen und r* wird kein bisher fehlender Materialrecord zugeschrieben.

Die sieben festen Präfixfelder bleiben null. Kein Präfixpunkt kann zwischen zwei freien Ereignissen liegen; daher verändert seine interne Ordnung den freien Operator nicht. Dieser strukturelle Befund trägt alle 32 früheren Nullpräfixe, ohne dieselbe Matrix 32-mal als unabhängige Stichprobe zu behandeln.

## 5. Neue Antworten auf denselben alten Sender

Die neue Geometrie wird mit demselben normalisierten masselosen Gesetz wie in PR #459 geprüft: `Aφ=j`, Diagonale −1, offene Intervallkoeffizienten `1,−9,16,−8`. Der dimensionsbehaftete Operator wäre `B=aA` mit `a=4/(√6 ℓ²)`.

Ein Einheitspuls am gemeinsamen alten Ort v21, bei identischer sonstiger skalarer Präparation, ergibt die folgenden Quellendifferenzen:

| Ordnung | Δφ(v21) | Δφ(v23) | Δφ(v24) | Δφ(v25) | Δφ(r*) |
| --- | ---: | ---: | ---: | ---: | ---: |
| N23 | −1 | — | — | — | **−1** |
| N25 | −1 | −1 | +8 | — | **+1** |
| N26 | −1 | −1 | −1 | −18 | **+8** |

Die Vorschrift am Sender ist in allen drei Fällen gleich und benötigt keine spätere Endtypinformation. Der Empfänger liegt nun nach der interessierenden Fortsetzung. Die beiden alten Anschlussvarianten r11/r13 liefern jeweils dieselbe neue Antwort.

Auch die einzelnen späten Quellen sind erreichbar:

| Ordnung | Später Quellort | Direkter Koeffizient A(r*,s) | Antwort G(r*,s) | Antwort am alten Empfänger | Rückwärtsantwort |
| --- | --- | ---: | ---: | ---: | ---: |
| N25 | v23 | −9 | +8 | 0 | 0 |
| N25 | v24 | +1 | −1 | 0 | 0 |
| N26 | v23 | −9 | +8 | 0 | 0 |
| N26 | v24 | −9 | +8 | 0 | 0 |
| N26 | v25 | +1 | −1 | 0 | 0 |

Eine zusätzliche künstliche Sammelprobe mit je einer Einheit an jedem späten positiven Ort liefert 0,7,15. Die N23-Sammelquelle ist leer. Diese Probe ist keine aus Staubdichte hergeleitete Quelle. Für den konstruktiven Anschluss ist bereits die gemeinsame einzelne Quelle v21 ausreichend, um verschiedene skalare Mittelwertantworten zu erhalten.

Der alte gemeinsame Zielvertrag wird dadurch nicht erfüllt oder umbenannt: Es wird ein neuer späterer Empfangspunkt mit einem neuen Ausleseobservable geprüft.

## 6. Warum r* nicht einfach zu positivem Staub erklärt werden kann

Beim Anhängen eines maximalen Punktes bleiben alte Intervallgrößen und alte B-Zeilen erhalten. Die vollständige native Staubwirkung erhält dennoch den neuen Term

`ΔS_d = −w_r/2 − (w_r/4) Σᵧ∈P Bᵣᵧ(T_r−Tᵧ)²`.

Für eine alte freie Uhr T_k folgt daraus die zusätzliche Gleichungslast

`Δq_k = ∂ΔS_d/∂T_k = (w_r/2) Bᵣₖ(T_r−T_k)`.

| Endtyp | Tatsächlich freie alte Uhr | Bᵣₖ/a | Zusatzlast |
| --- | --- | ---: | --- |
| N23 | v21 | +1 | +(a w_r/2)(T_r−T21) |
| N25 | v23 | −9 | −(9a w_r/2)(T_r−T23) |
| N26 | v23 | −9 | −(9a w_r/2)(T_r−T23) |

Bei `a>0`, `w_r>0` und strikter Uhrzunahme ist jeder dieser Ausdrücke ungleich null. War die betreffende alte freie Gleichung zuvor erfüllt, bleibt sie bei unveränderten alten Uhren und Gewichten nicht erfüllt.

**Ausgeschlossen ist damit die positive Einzelgeburt bei vollständig festgehaltener alter stationärer Geschichte und weiterhin geltenden alten freien Gleichungen ohne zusätzliche Kräfte.** Der Satz schließt keine gemeinsame Neuberechnung einer größeren Geschichte, andere Randaufgaben, mehrere neue Ereignisse oder aus einer deklarierten Gerätewirkung abgeleitete Kräfte aus.

Die neue Uhr- und Dichteableitung werden ebenfalls mitgeführt. Ihre positive gemeinsame Lösung wird nicht aus der skalaren Invertierbarkeit gefolgert. Beim leeren Atom `w_r=0` verschwinden die neuen Staubuhrlasten; es entsteht dadurch kein positiver materieller Detektor.

Die Rohuhren y des Archivs haben die Dichtegleichung `D_native=19+Σ c_n(Δy)²`. Die getrennt geprüfte Koordinatenbrücke `T=√(2/(19a)) y` liefert `Γ[T]+1=D_native/19` und `ΔS_d=−w_r D_native/38`. Das ist eine algebraische Normierungsbrücke, keine physische Längen- oder Masseneichung.

## 7. Der bestehende kanonische Zusatzapparat lässt sich übertragen

Der bereits vorhandene N19-Apparat besitzt unabhängige Feldspeicherpaare sowie Sender- und Zeigerpaare. Sein Hamilton-Impuls `H=Lⱼᵢ qᵢ pⱼ` erzeugt

`qⱼ → qⱼ + Lⱼᵢ qᵢ`, zugleich `pᵢ → pᵢ − Lⱼᵢ pⱼ`.

Der direkte Sender benutzt `H_A=−q_A p_s`, die Aufzeichnung `H_D=q_r p_D`. Die Impulsrückwirkungen werden bei jedem Gate mitgeführt. Bei Auswertung entlang der Ordnung gilt exakt

`F=(I−L)⁻¹=−G`, und für den reinen Impulsblock `F⁻ᵀ=−Aᵀ`.

Die Übertragung auf die sechs neuen Geometrien benötigt 27,29 beziehungsweise 30 zusätzliche Feldspeicherpaare, jeweils plus Sender und Zeiger. Die Phasenräume haben Dimension 58,62 beziehungsweise 64. Die vollständige symplektische Bedingung wird geprüft, nicht nur die Positionsantwort.

Alle 16 einzelnen Quellfälle wurden mit aktivem und ausgeschaltetem Sender, abgekoppeltem Empfänger und vertauschten Rollen ausgewertet. Sechs weitere Kontrollen fügen einen echten Nachfolger von r* hinzu und senden erst nach dem gespeicherten Empfang. Die vollständige Zeigerzeile bleibt dabei unverändert. Insgesamt sind 190 symplektische Schaltungen und 92 Vergleiche mit jeweils einer alternativen linearen Erweiterung geprüft; das sind keine 92 unabhängigen Ordnungen.

Die Anfangskoordinaten der zusätzlichen Feldspeicher sind eigenständige Eingaben. Für diese Gatefamilie gilt

`Aq = e_s q_A − q_initial`.

Die Gleichheit zur früheren deterministischen Quellenantwort gilt deshalb für die Quellendifferenz bei identischer übriger Präparation beziehungsweise für Mittelwerte bei verschwindenden übrigen Anfangsmittelwerten. Die zufälligen Speicherkoordinaten wurden nicht aus den sieben festen Präfixwerten erzeugt.

## 8. Getrennte Mittelwerte reichen unter dieser Präparation nicht aus

Die Referenzpräparation wird aus dem vorhandenen N19-Gerätemodell übernommen: unabhängige Feldpositionsvarianzen 1/2 sowie Sender- und Zeigervarianz jeweils 1. Der aktive Sender besitzt Mittelwert 1. Die gespeicherte Zeigervarianz lautet daher

`V_D = 1 + ½ Σⱼ Fᵣⱼ² + Gᵣₛ²`.

Für den gemeinsamen Sender v21 ergibt die exakte Rechnung:

| Endtyp | Änderung des Zeigermittelwerts | Exakte aktive Zeigervarianz | Standardabweichung, ungefähr |
| --- | ---: | ---: | ---: |
| N23 | −1 | 1134995520691/2 | 753 324 |
| N25 | +1 | 547174701704 | 739 713 |
| N26 | +8 | 543268700512 | 737 068 |

Die Zahlen −1,+1,+8 sind somit Transferkoeffizienten beziehungsweise Mittelwertantworten, keine rauschfreien Einzelmesswerte. Auch die zusätzlichen späten Einheitsquellen haben unter dieser Präparation sehr kleine Mittelwertänderungen relativ zur Zeigerbreite. Ein aktiver Sender mit Mittelwert null behält seine Varianz; er darf nicht mit einem abgekoppelten Nullarm gleichgesetzt werden.

Diese Varianzen betreffen die deklarierte mathematische Gaußpräparation. Sie sind keine gemessenen Detektordaten und keine allgemeine Unmöglichkeitsgrenze für jede andere Präparation. Eine Änderung oder Korrelation der Speicherzustände müsste jedoch mit deren Herkunft, vollständigem Phasenraum und Ressourcenbedarf begründet werden. Eine zuverlässige Endtypklassifikation ist in diesem Lauf nicht nachgewiesen.

## 9. Exakte Prüfung und Reproduktion

| Prüfteil | Umfang | Ergebnis |
| --- | ---: | --- |
| Gepinnte direkte Quellen und extrahierte Wirkungsmitglieder | 27 + 30 direkte Dateien; 21 ZIP-Mitglieder | Byte-, Git-Blob- und SHA-256-Prüfung PASS |
| Skalar-Staub-Mischableitungen | 3 962 | exakt null |
| Alte Uhrgradienten / exakte zentrale Differenzen | 74 / 80 | vollständige Übereinstimmung |
| Geometrische Empfängerordnungen | 6 | PASS |
| Inversenkoeffizienten / kausal verbotene Nullen | 4 940 / 3 244 | PASS |
| Unverändert erhaltene alte Skalarantworten | 4 602 | PASS |
| Abgleich freier Uhrkoeffizienten zwischen getrennten Audits | 96 | PASS |
| Kanonische Positions- und Impulskoeffizienten | je 4 940 | PASS |
| Kanonische Schaltungen / alternative Reihenfolgevergleiche | 190 / 92 | PASS |
| Rekonstruierte materielle Geräteableitungen / Reduktionen | 176 / 4 | PASS |
| Zusätzliche Geräte-Skalar-Mischableitungen / Record-Quellenableitungen | 14 / 6 | exakt null |

Hauptrechnung und Agentenprüfungen verwenden getrennte Herleitungen: rationale Inversion, ereignisweise Hamilton-Gates und Ableitung der originalen Wirkung. Die beiden Gerätefamilien wurden außerdem gegen ihre unveränderten Originalregister reproduziert. Die verbleibenden physikalischen Lücken sind getrennt von den bestandenen algebraischen Prüfungen ausgewiesen.

Das vollständige Paket enthält Originalquellen, deterministische Ergebnisregister, drei ausführliche Teilberichte, den kanonischen Prüfvertrag und den Anschlussvertrag. Der Wiederholungslauf benötigt Python ab 3.10 und SymPy 1.14.0. Nach Bereitstellung der Abhängigkeit ist kein Netzwerkzugriff erforderlich:

```sh
python3 -B alles_pruefen.py
```

Die lokalen Prüfpläne sind keine extern beglaubigten Zeitstempel. Die Tests sind gezielte algebraische Modellprüfungen; einige Erwartungen waren aus der Quelleninspektion bereits bekannt. Es werden keine empirischen Blindtests oder zusätzlichen statistischen Stichproben behauptet. Kostenpflichtige externe Rechenläufe wurden nicht verwendet.

## 10. Konkreter Anschluss

Der funktionierende kanonische Zusatzapparat bleibt die konstruktive Messroute. Der nächste begrenzte Nachweis muss ihn **an eine vorhandene positive Materialstelle koppeln**, mit einer ausdrücklich begründeten gemeinsamen Wirkung oder einem Generator, allen reziproken Feld-, Uhr-, Gewichts- und Gerätegleichungen und einer quellenunabhängigen materiellen Anfangspräparation. Eine freie Zuordnung von Dichtequelle, Skalarquelle und Gerätekoordinate genügt nicht.

Gleichzeitig muss eine brauchbare Auslese ihre Präparation und Varianz mitführen. Die aktuelle Referenzpräparation liefert trotz verschiedener Mittelwerte keine bereits qualifizierte Messung. Eine neue positive native Einzelgeburt unter unveränderten alten Bedingungen ist durch den jetzigen Lastnachweis ausgeschlossen und wird nicht als nächster Lauf wiederholt.

**P3 bleibt HOLD. Die acht Pilotradien und 60 P3-Prüfpunkte bleiben NOT_RUN.** Ein intrinsischer Arealradius derselben materiellen Oberfläche und eine unabhängig transportierte Staubstrommasse wurden in diesem Anschluss nicht gemessen.

## Primärquellen und Herkunft

- [Geprüfter Repository-Stand nach PR #459](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/6989647968c1ba7aa244e3f6a40b1adf58f6e8c6).
- [Retardierter Quellenversuch und vorheriger Anschlussvertrag](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/6989647968c1ba7aa244e3f6a40b1adf58f6e8c6/research/rax_cqg/dust_collapse/retardierte_quellenantwort_v0_1).
- [Gemeinsamer Wirkungskandidat, unverändertes Quellenarchiv](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6989647968c1ba7aa244e3f6a40b1adf58f6e8c6/research/rax_cqg/dust_collapse/staubball_empfang_und_haltekraefte_v0_1/04_materiewirkung/quellen/CST_DUST_Gemeinsamer_Skalarwirkungsansatz_v0_1_Pruefpaket.zip).
- [Native Kontakt- und Randprüfung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6989647968c1ba7aa244e3f6a40b1adf58f6e8c6/research/rax_cqg/dust_collapse/staubball_empfang_und_haltekraefte_v0_1/04_materiewirkung/pruefen.py).
- [Vorhandene kanonische Sender- und Detektorgeneratoren](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6989647968c1ba7aa244e3f6a40b1adf58f6e8c6/research/rax_cqg/dust_collapse/n19_sender_detektor_und_gespeicherte_pulsantwort_v0_1/sonden.py).
- [Vorhandenes materielles Uhr- und Speichergerät](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/6989647968c1ba7aa244e3f6a40b1adf58f6e8c6/research/rax_cqg/dust_collapse/n19_materielle_leeruhrauslese_und_speicher_v0_1).
- [Stationaritätssnapshot mit ursprünglichen freien Variablen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6989647968c1ba7aa244e3f6a40b1adf58f6e8c6/research/rax_cqg/dust_collapse/fruehe_geburt_und_quellinformation_v0_1/stationaer/Stationaritaetsdaten.json.gz).

Die beiden Herkunftsregister in `archiv_wirkung` und `archiv_detektor` halten sämtliche konkreten Originalpfade, Größen, Git-Blob-SHA-1- und SHA-256-Werte fest. Die Eingaben der Geometrieprüfung sind zusätzlich im ausführbaren Prüfer gepinnt.
