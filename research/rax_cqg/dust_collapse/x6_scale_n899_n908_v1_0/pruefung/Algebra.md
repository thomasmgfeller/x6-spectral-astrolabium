# N900–N901 · Zwei Impulse am selben Ort vergleichen

[Prüfplan](Pruefplan.md) · [Mechanik aus N891](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/dc34f617db8a864d9abd87ef29c45b16b04c6611/research/rax_cqg/dust_collapse/x6_scale_n889_n898_v1_0/pruefung/Algebra.md) · [Gegenbeweis N893](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/dc34f617db8a864d9abd87ef29c45b16b04c6611/research/rax_cqg/dust_collapse/x6_scale_n889_n898_v1_0/pruefung/N893.md)

## N900 · Messgrösse und Polarität

Die beiden Empfänger W und Y haben jeweils Trägheit eins. Ihre mechanischen Impulse sind deshalb in den gewählten Einheiten w′ und y′. An jedem Empfänger i vergleicht der Leser den Signalarm S mit dem benachbarten beweglichen Arm + in gleich orientierten Koordinaten. Die dritte Gruppe − liefert den mechanischen Gegenzug. Ihre Anzeige geht in keine Entscheidung ein.

    Dᵢ(t) = pᵢ,S(t) − pᵢ,+(t)
    Lᵢ = Dᵢ(t) − ∫[t,t+δ] pᵢ,+′(s) ds + e_S − e_+ + b_S − b_+ + r

L ist die tatsächlich ausgewertete Differenz. Beide Abgriffe liegen im geschlossenen Fenster [0,005, 0,010], |δ| ≤ 3·10⁻⁷. Das gerichtete Integral gilt auch für negativen Versatz. Eine gespeicherte Startanzeige entfällt. Die b stehen für mögliche Zwischenspeicher der aktuellen Messwerte, die e für Messfehler, r für den gesamten verbleibenden Rechenfehler in rohen Impulseinheiten.

Gleiche additive Messfehler fallen heraus. Gleich verschobene Abgriffzeiten bleiben durch den ganzen Fensterbeweis gedeckt. Für gleiche Vorgabe z = Z−T und gleiche lokale Anfangsdaten liefert die Eindeutigkeit der Ausgangsgleichungen dieselben Impulse für jeden Unterbau. Bei identischen Vergleichsstarts und ruhender, zentrierter Mitte folgt durch Vertauschung von + und − mit Umkehrung der Mitte die exakte Lösung d = d′ = 0. Startet auch S lokal identisch bei konstantem z = 0,50, so gilt Dᵢ = 0. Ein gemeinsamer Startfehler darf diese Symmetrie erhalten. Bereits ein Fehler des Mittelkörpers kann sie aufheben. Unabhängige Präparationsfehler gehen vollständig in die Dynamik ein.

### Woher das Vorzeichen kommt

Am Nennstart sei z gegenüber dem konstanten Eingang um βt² + O(t³) verschoben. Bei freier Bewegung steht hier die halbe anfängliche Z-Beschleunigung für β. Nur der Term −m_W B in w″ hängt direkt von z ab. Mit den lokalen Grössen aus N891 gilt

    m_W = 137/2 + Σᵢ(w−uᵢ)² − 8(w−z)²
    B   = Σᵢ(w−uᵢ) − 8(w−z)
    κ   = 16(w−z)B + 8m_W = 547,5776   am Start.

Dabei sind w−z = 0,05 und w−uᵢ = 0,02. Die Ableitung von w″ nach z ist −κ. Durch Integration beginnt D_W mit −κβ t³/3. Die Abweichung der W-Lage und der Gegenkörpergeschwindigkeit beginnt frühestens mit Grad vier. Die Y-Kraft reagiert bereits auf die W-Geschwindigkeit mit dem Faktor −160·10. Die übrigen Beiträge zur Beschleunigungsdifferenz an Y sind von Ordnung O(t⁴) oder höher. Folglich gilt am symmetrischen Nennstart

    D_W = −κβ t³/3 + O(t⁴)
    D_Y = 1600 κβ t⁴/12 + O(t⁵).

Daraus ergibt sich die Anschlussorientierung ρ_W = −1, ρ_Y = +1 für ein positives Eingangssignal. Sie kann bei der Konstruktion aus der Richtung der lokalen Kraftübertragung festgelegt werden. Der Leser gibt bei überschrittener Schwelle das Vorzeichen von ρᵢ Lᵢ aus. Im freien Versuch bedeutet +1 Ja, −1 Nein. Die Zuordnung der freien Fälle zum Eingangssignal ist gesondert zu prüfen. Die Entwicklung erklärt die Polarität am Anfang. Bei Startfehlern kann schon Dᵢ(0) von null verschieden sein. Für den Ausschluss späterer Vorzeichenwechsel im Messfenster sind durchgehende vorzeichenbehaftete Einschlüsse erforderlich.

### Robuste Entscheidung

Setze η = 10⁻⁵, ε = 0,005 und θᵢ gleich der nominellen positiven Rohschwelle. Die realisierte Schwelle liegt in [(1−ε)θᵢ, (1+ε)θᵢ]. Dies umfasst die Normierung und deren Einstellung und Speicherung. Gleichheit mit der tatsächlichen Betragsgrenze zählt als neutral. Die unabhängigen additiven Grenzen ergeben

    E = 2η + 2·10⁻⁸ + 10⁻⁸ = 0,00002003.

Sei h die wahre Differenz zu den beiden tatsächlichen Messzeiten, also L ohne die additiven Fehler. Bei festem h füllen die erlaubten Fehler das Intervall [h−E, h+E]. Bei frei kombinierbaren Grenzwerten sind deshalb die folgenden Bedingungen jeweils notwendig und hinreichend für die richtige Anzeige bei allen Lesefehlern.

    Neutralität                  |h| + E ≤ (1−ε)θᵢ
    Gewünschte Richtung s = ±1   s ρᵢ h − E > (1+ε)θᵢ

Für die zusätzlich verlangte Reserve müssen die jeweiligen Abstände strikt grösser als m = 10⁻⁶ sein. Ein Vorzeichenwechsel von s ρᵢ h durch null widerlegt die Richtungsgarantie bereits bei fehlerfreier Anzeige. Eine Intervallhülle, die null enthält, beweist einen solchen Wechsel für sich allein nicht.

Für die Rechnung genügen eine obere Schranke Nᵢ für |Dᵢ| bei Null, eine untere Schranke Sᵢ für s ρᵢ Dᵢ über alle Nichtnullversuche sowie Aᵢ ≥ sup |pᵢ,+′|. Der Zeitbeitrag ist durch die **absolute** Vergleichskraft mal 3·10⁻⁷ beschränkt. Mit Uᵢ = E + 3·10⁻⁷ Aᵢ folgt der hinreichende offene Bereich

    (Nᵢ + Uᵢ + m)/(1−ε) < θᵢ < (Sᵢ − Uᵢ − m)/(1+ε).

Die getrennten Extrema dürfen aus verschiedenen Versuchen stammen. Scheitert diese hinreichende Prüfung, braucht es für eine Widerlegung einen zulässigen Zeugen. Für eine gemeinsame normierte Schwelle teilt man beide Intervallenden durch die lokale Skala gᵢ und prüft denselben Wert an beiden Orten. Um die Amplituden +100 und +50 bei gleichem Signalabgriff zusätzlich in der rohen orientierten Anzeige zu ordnen, genügt ein mechanischer Abstand über 2Uᵢ. Die dreistufige Entscheidung gibt für beide denselben positiven Zustand aus. Zeitgleiche Ordnung zweier Anzeigen sichert keine Amplitudencodierung bei unbekannten, unabhängig gewählten Zeiten.

## N901 · Eine konstruktive Skala aus den lokalen Trägheiten

Am jeweiligen Abgriff werden nur die beiden gegenwärtigen Impulse benötigt. Die Skala wird bei der Konstruktion aus den örtlichen Wandlerdaten festgelegt. Ihr Zweck ist, die direkte Empfindlichkeit der Impulse auf gleich grosse kinetische Störungen zu berücksichtigen. Insbesondere kann der Y-Impuls schon über eine kurze Zeit stark auf den Geschwindigkeitsfehler an W reagieren.

Die lokalen Geschwindigkeiten sind v = (w′, y′, c, Ω) mit Trägheitsmatrix M = diag(1, 1, 1000, 1). Für eine Geschwindigkeitsstörung ξ ist ξᵀMξ das Doppelte der kinetischen Energie der Störung allein. Dies gilt auch bei laufendem Rotor, dessen tatsächliche Energieänderung zusätzlich den linearen Kreuzterm enthält. Für die Zeile l eines linearen Impulsfunktionals ist

    max über ξᵀMξ ≤ 1 von |l ξ|² = l M⁻¹ lᵀ.

Das folgt durch Cauchy–Schwarz für l M⁻¹ᐟ² und M¹ᐟ² ξ, mit Gleichheit in Richtung M⁻¹ lᵀ für l ≠ 0. Die Gewichtung berücksichtigt die höhere Trägheit des Gegenkörpers. Ein Wechsel der Geschwindigkeitskoordinaten mit entsprechend transformierter Trägheit und Zeile lässt das Ergebnis invariant.

Variiert man nur die Startgeschwindigkeiten bei unveränderten Anfangslagen, so ist die Empfindlichkeit des Impulses bis zum ersten Zeitgrad

    lᵢ(τ) = eᵢ + τ ∂ᵥFᵢ(v₀).

Hier bezeichnet eᵢ die Impulszeile bei Einheitsträgheit. Die Potentialkräfte hängen nur von den Lagen ab. Daher treten bei der ersten Zeitableitung allein die Wandlerkräfte F_W = −(w′−c) und F_Y = −160(w′−c)Ω auf. Mit v₀ = (0,0,0,10) ergeben sich

    l_W = (1−τ, 0, τ, 0)
    l_Y = (−1600τ, 1, 1600τ, 0).

Die Null in der letzten Spalte folgt aus w′−c = 0 am Nennstart. Rotorfehler sind in der vollen Bewegung weiterhin wirksam. Für H = 0,010 verwenden beide Anschlüsse als Skala den quadratischen Mittelwert der jeweiligen maximalen Empfindlichkeit über den gesamten Konstruktionszeitraum ab Start. In den gewählten Einheiten ist die Anfangsempfindlichkeit eins. Die dimensionslose relative Skala ist damit

    gᵢ² = (1/H) ∫[0,H] lᵢ(τ) M⁻¹ lᵢ(τ)ᵀ dτ
    g_W² = 1 − H + 1,001 H²/3          = 29701001/30000000
    g_Y² = 1 + 1,001 (1600H)²/3        = 32407/375.

Bei Verwendung beider Arme in der kinetischen Norm verdoppeln sich bei getrennter gleicher lokaler Trägheit die quadrierten Empfindlichkeiten der Differenz und ihr jeweiliger Anfangswert. Nach Division durch den Anfangswert erhält man dieselben relativen Skalen. Der Zeitmittelwert nimmt das Maximum für jede Zeit separat. Er beschreibt keine einzelne Störung, die alle Maxima gleichzeitig realisiert. Die Wahl des Mittelwerts und der ersten beiden Zeitglieder ist eine Konstruktionsannahme. Die Funktion l ist weder eine exakte Übertragungsfunktion über das Fenster noch eine Fehlerschranke für die rechteckige Präparationsbox. Die Nachweise benutzen die vollständige Bewegung.

### Gleicher Leser an W und Y

    |Lᵢ|/gᵢ ≤ 14η     → 0
    |Lᵢ|/gᵢ > 14η     → sign(ρᵢ Lᵢ)

Äquivalent lässt sich direkt mit θᵢ = 14η gᵢ vergleichen. Weder eine Quadratwurzel zur Laufzeit noch ein Zeitstempel ist erforderlich. Der gemeinsame Faktor 14 ist vorab in Kenntnis der früheren Grössenordnungen gewählt. Die Mechanik bestimmt ihn nicht eindeutig. Die beiden früher vorgeschlagenen Einzelgrenzen 0,000500 und 0,001320 sind separate Kontrollen. Durch Quadrieren der positiven Grenzen ergeben sich folgende nach aussen gerundete Intervalle in **Millionsteln des Impulses**.

| Ort | θᵢ nominal | Bereich einschliesslich ±0,5 % |
|---|---:|---:|
| W | [139,300588 / 139,300589] | [138,604085 / 139,997092] |
| Y | [1301,462971 / 1301,462972] | [1294,955656 / 1307,970287] |

Diese Übertragbarkeit bezieht sich auf die identische lokale Berechnung am Eingang und Ausgang des vorhandenen Wandlers. Der Leser kennt die mechanische Orientierung, den festen Skalenwert und das Messbudget. Er liest weder Z noch Rotorstand, Zeit, Profil oder Klasse. Eine Gültigkeit für andere Wandler, Lasten, Zeiträume oder längere Ketten folgt daraus nicht.

### Was aus den früheren Gegenbeispielen wird

In [zeuge.py](zeuge.py) werden dieselben Präparationen mit beiden Messgrössen [erneut eingeschlossen](zeuge.json). Alle folgenden Impulsangaben sind in Millionsteln und schliessen die additiven Messfehler und den Versatz ein.

* Bei konstantem Z startet im N885-Versuch allein S mit w′ = η und c = −η. Die falsche Y-Anzeige der Lageänderung bei 0,005 bleibt bestehen. Für den Impuls liegt W in [−10,295 / 30,996] und Y in [−187,234 / −133,200]. Beide Anzeigen sind sicher neutral. Selbst bei idealer Nullmechanik können die unabhängigen Lesefehler eine Differenz erzeugen. Auch dann liegen die gesamten Anzeigen betragsmässig unter 28 und damit innerhalb beider Neutralzonen.
* Die frühere Kollision einer gestörten Nulländerung mit einer nominellen Ja-Änderung betraf einen einzelnen Lagewert. Beim damaligen Null-Endpunkt bleibt die Y-Impulsanzeige unter 690, beim Ja-Anfang liegt sie über 2030. Die früher kollidierenden positiven Vorgaben +50 und +100 liefern am linken Rand an Y höchstens 2725 bzw. mindestens 4114. Solche Punktvergleiche ersetzen den Nachweis für alle Fehler und Zeiten nicht.
* Im früheren Beispiel für fehlenden Zuwachs der Lageänderung liegt der Impulsbetrag an W zwischen 988 und 1031 und an Y zwischen 1689 und 1745. Der rohe Impulsbetrag steigt. Nach Division durch die lokale Skala sinkt er sogar bei ungünstig gegeneinander verstellten Skalen, denn 1745/(0,995 g_Y) < 988/(1,005 g_W). Das richtige Vorzeichen und die sichere Neutralzone belegen somit keinen allgemeinen Zuwachs des normierten Kontrasts.

## Kräfte und Grenzen des Modells

Die mechanischen Freiheitsgrade aus N891 bleiben erhalten. Zum Signalgraphen mit 216 Orten gehören die 198 gehaltenen Stammorte. Die geteilten Anschlüsse tragen auf der Eingangsseite freie Schieber der Masse 1000. Jede der drei lokalen Gruppen S, + und − hat drei uᵢ, w, drei Schieber sⱼ der Masse 1000, drei rᵢ, y, einen Gegenkörper der Masse 1000, einen Rotor der Trägheit eins und einen Wärmespeicher Q. Die lokalen Nennlagen sind (0,53 / 0,55 / 0,58 / 0,58 / 0,60) für (u,w,s,r,y), translatorische Geschwindigkeiten und Q starten bei null. Jeder Rotor startet mit Ω = 10 und damit Energie 50. Die Vergleichsgruppen sind mechanische Zusätze ausserhalb des Graphen. Sie wirken auf denselben freien Körper der Masse 1000 mit Eingängen z_± = 0,50 ± d. Mit R = −8m_W(w−z) gilt 1000 d″ = R_+ − R_−. Auch wenn diese Differenz verschwindet, sind beide Einzellasten zu prüfen.

Für a = w′−c und b = y′−c nehmen die Gegenmasse, der Rotor und die Wärme die Rückwirkung auf.

    1000 c′ = −F_W − F_Y
    Ω′ = 160ab
    Q′ = a²
    F_W w′ + F_Y y′ + 1000 c′ c = −a² − 160abΩ = −(Q + Ω²/2)′.

Die gleich grossen entgegengesetzten Anschlussreaktionen sind im Signalarm auf Z und in der Vergleichseinheit auf d wirksam. Die 198 Stammhalter tragen je die negative innere Kraft und übertragen bei Geschwindigkeit null Impuls. Bei Vorgabe von Z kommt die Steuerkraft 2β − R_Z,innen mit ihrer Arbeit hinzu. Im freien Versuch entfällt sie. Der ideale lokale Abgriff fügt keine Kräfte, Massen oder Energiespeicher hinzu. Er erzeugt kein neues mechanisches Ausgangssignal. Eine reale Messung mit Rückwirkung wird durch diese Rechnung nicht nachgewiesen.

Hilfszeitbewegung bei fester Ordnung, geteilte Anschlüsse, Wandler, Vergleichseinheit und idealer Abgriff bleiben Zusatzannahmen. CST-DUST-MC-001, Variante II mit vorgegebenem Λ = 0, P3 HOLD und die früheren Sperren gelten weiter. N893 STOP betrifft die Differenz der **Lageänderungen**. Der Wechsel zum momentanen Impuls lässt diesen Gegenbeweis bestehen.
