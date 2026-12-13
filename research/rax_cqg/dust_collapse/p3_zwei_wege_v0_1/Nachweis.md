# Zwei Übertragungswege und eine gemeinsame Quelle

CST-DUST · Etappe 2.6 · 12. Dezember 2026. Alle Angaben beziehen sich auf die stationären N25- und N26-Modelle des Archivs aus Etappe 2.5. Zeiten stehen in Modelleinheiten.

## 1. Informationsmenge und Fragestellung

Für tᵢ = yᵢ − y₀ mit t₁ = 1 definiere die Grenzen L und B, die Aussage W über 21 und die frühe Konjunktion E.

    L = (17 t₃ + 15 t₇)/32
    B = (15 t₃ + 17 t₇)/32
    W = [L ≤ t₂₁ ≤ B]
    E = W ∧ [t₁₉ < L]

V verlangt zusätzlich, dass kein zu 21 unvergleichbares Ereignis im Fenster liegt und alle später geprüften Ereignisse mit 23 ≤ j < N−1 über B liegen. Der isolierte Leser prüft W. Eine Nachricht mit der erst an 19 entstehenden Anzeige kann auf dem zweiten Weg nicht bestätigt werden. Auf den 1 894 auswertbaren Archivzeilen und den 64 getrennt konstruierten Varianten stimmen die Referenzwerte von W, E und V in jeder Zeile überein. Das ist eine endliche Beobachtung. Insbesondere ist t₁₉ < L in 392 Hauptzeilen verletzt, die bereits an W scheitern.

Die 288 Archivpaare entsprechen 576 der 1 894 Messreihen. Pro Paar sind alle Eingabedaten gleich, die Feldboxen sind verschieden. Zwei verschiedene Anzeigen an 21 trennen die Lösungen. In den 32 Gegenpaaren aus Paare.json stimmen dagegen Ordnung, Kopplung, Endgewicht und alle Uhren und Gewichte der abgeschlossenen Vergangenheit von 21 überein. Die lokale Gleichheit folgt aus dem gemeinsamen Anker und der Konstruktion von 2.5. Die Zweigzentren stimmen auf diesen Koordinaten auch exakt überein. W ist je Paar entgegengesetzt. Das sind andere Paare als die archivierten plus/minus-Referenzen.

Die 186 fehlenden Feldlösungen behalten ihren Status. Die 396 zusätzlichen Schnitte aus 2.5 wurden für die neue Wertung nicht herangezogen. Die Daten sind abhängig und waren vorab bekannt. Der Versuch liefert keine Häufigkeit für reale Ausfälle.

## 2. Wer weiss wann was?

- Bei der Präparation werden im ersten Szenario die beiden Sollzeiten a und b festgelegt. Der Versuch setzt voraus, dass der Einsteller sie bereits bei 1 kennt und dass die Randrealisierung die angegebenen Abstände einhält. Ein kausaler Mechanismus für diese Realisierung ist offen.
- An 0 entsteht z₀. Die Eichmarke gelangt über 0 → 1 zu 1, wo z₁ entsteht. Bei 1 werden die beiden Eingänge der getrennten Wege beschrieben. Die Marke z₀, der Ursprung 1 und die Quelle der Sollwerte gehören zum gemeinsamen Vertrauensbereich.
- Ereignis 2 reicht im Hauptversuch weiter. Im Spätversuch wählt es die Vorgabe erstmals. Dann darf 22 nur die früh vorhandene Eichung tragen. Die Uhr 2 dient hier nicht als zusätzliche Freigabe.
- An 15 und 16 liegt je ein weitergereichtes Paket. An 19 ist die lokale Anzeige verfügbar. Die Regel für W reicht nur das Paket weiter. Über 22 gelangt die zweite Meldung direkt zu 21. Weder 3 noch 7 liegen in der Vergangenheit von 21.
- Ereignis 21 bekommt zwei getrennte Eingänge und die eigene Anzeige z₂₁. Weder Fallnummer, Vorzeichen der Verschiebung als gesondertes Etikett, Modellgrösse, Lösungszweig noch Referenzurteil werden übermittelt. Die Sollwerte selbst tragen Information über die Präparation. Die lokale Eingabe wird vor der Auswertung in einem eigenen Python-Prozess ohne Studienmodule gelesen.
- Erst extern treffen Berichte von 7 und T = N−1 zusammen. Der Vergleich verwendet wie in 2.4.5 die gemeinsamen Marken 3 und 19. Für die Wiederholung werden zwei eigene affine Zähler mit den Raten 2²⁷ + 103 und 2²⁸ − 37 sowie den Nullpunkten −303 und 1089 benutzt. Die Zuweisung zu einer Historie erfolgt ausserhalb. Keine nachträgliche Korrektur wird als frühe Entscheidung gewertet.

## 3. Ordnung und Kapazität

Die Hasse-Kanten werden aus der transitiven Relation durch Entfernen aller Paare mit Zwischenereignis berechnet. Ihr transitiver Abschluss ergibt die Originalrelation. Die vollständige Wegsuche liefert bei allen 32 Konfigurationen dieselben Wege.

    P = (1, 2, 15, 16, 19, 21)
    Q = (1, 22, 21)

Ab 1 sind die kleinsten inneren Knotenschnitte {2,22}, {15,22}, {16,22} und {19,22}. Ab 2 ist jeder der Knoten 15, 16 und 19 allein ein Schnitt. 2 und 22 sind unvergleichbar. Das Resultat gilt für Transport auf unmittelbaren Beziehungen. Eine zusätzliche Verbindung über beliebige vergleichbare Ereignisse würde das Modell ändern.

Die Gewichtswerte an 15 und 22 sind null. Ein reiner Transport über positive Gewichte hat hier keinen Weg. Je ein zusätzlicher, passiver Eingangsplatz an beiden Nullstellen genügt im angenommenen Transportmodell für die zwei Wege. Ein Zwischenknoten durchläuft leer, belegt mit q, leer. Bei 21 existieren getrennte Eingänge, die einander weder überschreiben noch blockieren dürfen. Nur ein zeitlich zugelassenes Paket je Weg ist zulässig. Mehrfachsendungen müssen als ungültig behandelt werden. Zufällige oder absichtliche Störungen dürfen den Inhalt eines ganzen Eingangs ändern, solange sie nicht zugleich die andere Strecke oder den Empfänger beeinflussen.

Ein belegter Platz speichert zwei vorzeichenbehaftete 32-Bit-Marken und die beiden Breiten in Einheiten 1/64. Für intakte Breiten genügen 18 und 22 Bits. Das ergibt als konkrete Darstellung 104 Nutzbits und einen Belegungszustand pro Platz. Ein lokaler Fehler darf auch eine ungültige Darstellung erzeugen. Die Steuerung benötigt eine gültige Frist und verwirft unzulässige Meldungen. Die Aussage über den minimalen Bedarf betrifft die Zahl der Wege und die Unterscheidbarkeit von Nachrichten. Sie ist kein Beweis für eine minimale physische Schaltung.

Für jede der zwei bei 1 eingesetzten Nachrichten gilt einzeln die Bilanz

    belegt + unterwegs + verbraucht + verloren = 1.

Ein Abgang leert den Platz. Eine rechtzeitige Ankunft belegt den nächsten. Verlust oder Überschreitung der Frist verbucht die Nachricht genau einmal. Eine ungültige, aber physisch angekommene Meldung wird gelesen und zurückgewiesen. Bei regulärem Ende sind beide Plätze leer, beide Nachrichten gelesen. Die Erzeugung der zwei Kopien ist explizit vorausgesetzt. Die Bilanz zählt Meldungen und begründet keine Erhaltung von Energie, Staubladung oder Masse.

## 4. Zeitvertrag und Auslesung

Die digitalen Eichwerte werden durch zwei parallele Sollbreiten ergänzt.

    A = 2048 + 2²¹ (a − 19/6)
    D = 32768 + 2²⁶ (b − 7)

Für die Hauptzeilen stammen a,b aus den in 2.5 benutzten Vorgaben. Für die neuen Gegenpaare wird a aus der vorbereiteten Stellung des gemeinsamen Ankers um ±1/4096 verschoben und b = 7 gehalten. Insbesondere wird keine später berechnete Uhr 7 als Sollstellung rückübertragen. Die zusätzliche Annahme über die Realisierungsfehler lautet

    |t₃ − a| ≤ e₃ = 2⁻¹⁸
    |t₇ − b| ≤ e₇ = 2⁻¹³.

Die engere alte Schranke 2⁻¹⁸ für die Uhr 7 wäre in 16 der 64 neuen Zustände verletzt. Die grösste zertifizierte Abweichung liegt unter 0,000094098. Die grössere Schranke wurde nach Einsicht in diese Grössenordnung gewählt und auf beide Familien angewendet. Die Lösung des stationären Systems wird dadurch nicht geändert. Die Kopplung an eine frühe Vorgabe ist eine rückblickend geprüfte Modellannahme.

Erzeugung und jede Kopie verändern die Breite um höchstens 2/64. Die Rechnung benutzt entgegengesetzte Randwerte für die beiden Pulse und Wege. Die gesamten Abweichungen betragen höchstens 12/64 für P und 6/64 für Q. Sie liegen unter 1/2. Rundung liefert das eindeutige Sollwort. Der Leser prüft die Restfehler, die beiden Eichmarken und beide dekodierten Breiten. Er verlangt vollständige Gleichheit nach der Dekodierung.

Pro Kante beträgt die vereinbarte Dauer höchstens

    2⁻¹¹ + (50176 + 12/64) · 2⁻²⁷ < 2⁻¹⁰.

Das Budget schliesst parallele Übertragung und Prüfung ein. Es ist keine gemessene Bandbreite. Für jede Feldbox mit Zentrum y und Radien h wurde yⱼ − hⱼ − yᵢ − hᵢ − 2⁻¹⁰ nach unten abgeschätzt. Die kleinste Reserve liegt auf 22 → 21 und beträgt mindestens 0,057545735. Der Eingang an 22 muss bis zu 4,211856047 Zeiteinheiten speichern können, an 15 genügen 1,004855616 als obere Schranke. Lange Haltezeit und kurze Weitergabefrist sind verschiedene Anforderungen. Ein simulierter Zusatz von 8 Einheiten überschreitet an allen 9 790 getesteten inneren Abgängen die nächste Frist. Im Zustandsautomaten entspricht das einem fehlenden Paket.

## 5. Intervallrechnung

Für zᵢ = g tᵢ + o + εᵢ, |εᵢ| ≤ 2 und g ≥ 2²⁷ seien s = z₂₁ − z₀ und d = z₁ − z₀. Für d > 4 enthalten Minimum und Maximum der vier Quotienten (s ± 4)/(d ± 4) die wahre Zeit t₂₁. Die Vorzeichen werden unabhängig kombiniert. Der nominelle Test benutzt g = 2²⁷, o = 0 und Rundung zur nächsten ganzen Zahl. Die Rundungsgrenze wird über die ganze Feldbox geprüft. Die Wahl des Geräts hängt von keinem Lösungszweig ab.

Ersetze t₃,t₇ in L,B durch a,b. Die nominalen Grenzen heissen L₀ und B₀. Ihre Radien sind δL = (17 e₃ + 15 e₇)/32 und δB = (15 e₃ + 17 e₇)/32. Mit dem gemessenen Zeitintervall [l,u] gilt

    innen    falls l ≥ L₀ + δL und u ≤ B₀ − δB
    aussen   falls u < L₀ − δL oder l > B₀ + δB
    offen    sonst.

Die gröbere Kontrollregel verwendet allein die Eichung und die geprüften Bereiche 19/6 ± 1/1024 sowie 7 ± 1/1024. Fehlt selbst eine verlässliche Eichung, wird vorsorglich kein Urteil freigegeben. Es gibt keinen Sensor, der dem Empfänger die Zuverlässigkeit seiner Quelle automatisch mitteilt.

Für eine vom konkreten Zähler unabhängige Gegenprobe sei t das Zentrum und h der Radius der relativen Zeit an 21. Jede der vier Quotientengrenzen weicht von der wahren Zeit um höchstens 8(1 + |t| + h)/(2²⁷ − 8) ab. Im Zähler wie im Nenner tragen Messfehler und Intervallerweiterung höchstens je acht Schritte bei. Einsetzen des um diesen Betrag erweiterten Feldintervalls liefert für die 576 Zustände der ersten Familie eine kleinste Entscheidungsreserve über 0,032966 und für die 64 der zweiten Familie über 0,000045714. Das gilt für darstellbare, nicht überlaufende Eichmarken und fristgerechte Zustellung. Die ganzzahlige Nachrechnung mit Kreuzprodukten bestätigt alle nominellen W-Urteile.

## 6. Schutzsatz und Grenzen

**Satz.** Bei vertrauenswürdigem gemeinsamen Anfang, korrekt gemessener lokaler Uhr, verlässlicher Trennung der Eingänge und höchstens einer fehlerhaften inneren Station kann der vollständige Vergleich kein falsches entschiedenes W liefern, sofern die angegebenen Fehlergrenzen gelten.

**Beweis.** Die inneren Knotenmengen sind disjunkt. Mindestens ein Weg liefert somit das echte Wort. Bei Fehlen oder Widerspruch enthält sich der Leser. Bei Übereinstimmung stimmt das dekodierte Wort mit dem des intakten Weges überein. Die Intervallrechnung schliesst für jedes entschiedene Urteil das Gegenteil aus. Ein Fehler, der das dekodierte Wort unverändert lässt, muss nicht erkennbar sein. Ein Fehler in zwei Wegen, eine gemeinsame Fehlpräparation oder eine Störung der lokalen Uhr ist durch den Satz nicht abgedeckt.

Die Simulation umfasst pro Zustand fünf Stationen und fünf Störungen. Alle 1 958 × 5 × 5 = 48 950 Fälle enden offen. Die fremden Sollpaare wurden zusätzlich für jeden Eingang getrennt nach Dekodierung verglichen. Für jeden Zustand widersprechen alle 280 anderen Sollpaare dem intakten Eingang. Die 548 240 Vergleiche pro Weg sind abhängige Rastervergleiche. Der Satz über beliebige Inhaltsänderungen beruht auf dem Beweis und nicht auf einer Hochrechnung der Versuche.

**Keine sichere Korrektur.** Seien u,v zwei Varianten eines neuen Gegenpaars mit gleicher lokaler Information und entgegengesetztem W. Der Empfang P(u), Q(v) entsteht sowohl im Zustand u bei einem Fehler auf Q als auch im Zustand v bei einem Fehler auf P. Ein Leser, der in beiden Fällen sicher sein soll, muss sich enthalten. Die beiden Reihenfolgen ergeben 64 konkrete Vergleichsfälle. Ein einziges weiteres Paket durch 15 hat denselben gemeinsamen Ausfallpunkt.

**Gemeinsamer Ursprung.** Erhalten beide Wege statt der vorgesehenen Angaben von u bereits die Angaben von v, ist die gesamte Empfängereingabe dieselbe wie bei ungestörtem v. Das Prüfpaket zeigt 64 bytegleiche Kollisionen und 64 falsche Urteile, wenn der fehlerhaften Quelle trotzdem vertraut wird. Simuliert wird eine falsche gemeinsame Meldung bei festgehaltenem Feldzustand. Eine tatsächliche Änderung der präparierten Materie wäre eine andere Feldrechnung. Die 288 Archivpaare haben dagegen dasselbe Sollwort. Ein Tausch dieses Wortes ändert bei ihnen nichts.

**Späte Wahl.** Entsteht die Wahl erst bei 2, kann keine Information über sie zurück nach 1 oder seitlich nach 22 gelangen. In beiden Varianten eines Gegenpaars ist die bis 1 vorliegende Eichung gleich. Ein Ersatz an 15 reproduziert für alle 64 Richtungen den Empfang der anderen Variante. Die gröbere Regel bleibt in diesen Fällen offen. Eine verlässliche Vorfestlegung oder ein zusätzlicher unabhängiger Informationskanal wäre nötig, um die Mehrdeutigkeit zu beheben.

## 7. Nachanalyse zum Informationsbedarf

Für den exakten Gleichheitstest über die 281 beobachteten Sollpaare sind bei festgehaltener Eichung mindestens 281 verschiedene Referenzzeichen erforderlich. Andernfalls hätten zwei erlaubte Wörter dieselbe Referenz und wären bei einem Austausch ununterscheidbar. Neun Bits genügen für einen vereinbarten Index. Dieser Satz betrifft die verlustfreie Unterscheidung aller Sollwörter. Eine kleinere Kodierung für ein eingeschränktes Entscheidungsproblem bleibt möglich.

Ist ausschliesslich der Tausch innerhalb eines der 32 bekannten Gegenpaare erlaubt, genügt als zusätzliche Prüfinformation ein Bit, sofern die Eichung gesichert ist. Die erste Breite unterscheidet sich jeweils um 1024. Das Bit floor(A/1024) modulo 2 wechselt daher für jedes Paar. Ohne eine solche unterscheidende Information kann der Tausch bei gleichen lokalen Daten nicht erkannt werden. Die 64 gerichteten Tausche werden erkannt. Eine Rekonstruktion der richtigen Seite folgt daraus nicht.

Bei beliebiger Ersetzung des langen Sollworts durch ein anderes Rasterwort und Prüfung nur dieses Bits traten auf den 64 neuen Zuständen 2 693 falsche Entscheidungen unter 17 920 Vergleichen auf. Auf den 1 894 Hauptzeilen ergaben sich 38 165 falsche Entscheidungen unter 530 320 Vergleichen. Die beiden Gruppen sind getrennt. Das Resultat verbietet die Verallgemeinerung dieser einen Kurzprüfung.

## 8. Physikalische Grenze

Die 1 894 Hauptzeilen tragen im Archiv für unabhängige Masse, Materialmarken, deren Transport und geometrische Fläche jeweils NA. Die 64 Varianten liefern stationäre Zeiten und Gewichte, aber keine zusätzlichen unabhängigen Beobachtungen dieser vier Grössen. Für sie wird der Status ebenfalls als NA geführt. Die identische Historie ist über Eingabe und Feldbox gebunden. Die zusätzlichen Nachrichten transportieren keine nachgewiesene Materie. P3 bleibt auf HOLD. Die acht Pilotradien sind in den 60 offenen Prüfpunkten enthalten. Kein Radius wurde freigegeben.
