# Zeitreferenz und lokale Information · Nachweis zu Etappe 2.4.4

## 1. Gegenstand

Es gilt das stationäre endliche Modell der [Etappe 2.4.3](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/1da5def0450230dcd12f4b500a6f3471e66bded3/research/rax_cqg/dust_collapse/p3_zweigauswahl_v0_1/). Für eine strikte Ordnung E, T=N−1, Uhren y und Gewichte w wird die Stationarität von

    Q/2 = ½ Σ_j w_j (19 + Σ_(i≺j) c_ij (y_j−y_i)²)

in den freien Koordinaten X verlangt. c(22,21)=1+λ. Alle übrigen Koeffizienten kommen aus dem modifizierten Archivkern. Fest gehalten sind die Uhren und Gewichte an 0,1,2,3,7,8,9,10,T sowie die vier Nullgewichte 15,17,20,22. Ein Vergleich verschiedener Randbelegungen kann diese fest gehaltenen Daten zwischen Lösungen ändern. Die Ordnung bleibt dieselbe. Das Modell setzt yT=y7. Diese Bindung ist stärker als blosse Gleichzeitigkeit zweier gemessener Anzeigen.

Da y7>y3, sind die Schwellen des normierten Fensters in Rohzeit

    L = (17 y3 + 15 y7)/32
    B = (15 y3 + 17 y7)/32.

Die drei zeitlichen Bedingungen sind y21≥L, y21≤B und y19<L. Für den vollständigen Trägertest darf kein zu 21 unvergleichbares Ereignis in [L,B] liegen. Zudem muss yj>B für 23≤j<T gelten. Der maschinelle Leser meldet bei jeder Überlappung eines Differenzintervalls mit null vorsichtshalber offen. Eine sicher verletzte Bedingung genügt für das Urteil ausserhalb. Im neuen Datensatz liegen alle exakten Feldintervalle strikt auf einer Seite der jeweiligen Grenze.

## 2. Rückblickender Satz zur lokalen Nichtbestimmbarkeit

**Behauptung.** An jedem der 32 archivierten oberen Fensterschnitte existieren bei fester Ordnung und festem λ beliebig nahe stationäre Varianten mit identischen Uhren und Gewichten im abgeschlossenen Vergangenheitsbereich von 21 und entgegengesetzter Fensterentscheidung. Zugelassen sind Änderungen von y3, w7 bis w10, y8, wT und der gemeinsamen Uhr y7=yT. Die Behauptung betrifft diese Randfamilie.

**Begründung.** Die lokale Menge U ist {0,1,2,15,16,17,19,20,21,22}. Von den 28 bzw. 30 freien Koordinaten liegen zehn in U. Wir halten sie alle fest. Die drei Dichtebedingungen zu 16,19,21 hängen nur noch von festgehaltenen Angaben ab und sind am Ausgangspunkt erfüllt. Alle Uhrbilanzen bleiben als Gleichungen erhalten, auch jene an lokalen Orten. Die verbleibenden Zeilen R sind die freien Zeilen ohne die drei genannten Gewichtszeilen.

Zu den ausserhalb von U liegenden freien Koordinaten treten in dieser Reihenfolge w7,w8,w9,w10,y8,wT,η hinzu, wobei η beide Uhren y7 und yT bezeichnet. Das ergibt 25 bzw. 27 Unbekannte C. Der Parameter ist t=y3. Setze F=(∇Q/2) auf R, A=∂F/∂C und b=∂F/∂t. Die η-Spalte ist die Summe der beiden Uhrspalten. Für e als letzten Einheitsvektor sei

    D = det A
    D* = det [[A, b], [17 eᵀ, 15]].

lokal.py berechnet die Hesse-Matrix aus den Beiträgen der einzelnen Kanten auf den archivierten Würfeln vom Radius 10⁻³⁶ einschliesslich λ. Intervallarithmetik rundet nach aussen auf das Gitter 10⁻⁸⁰. Die Zeilenvertauschungen gehen in das Vorzeichen der Determinante ein. Bei allen 32 Schnitten sind D und D* strikt positiv. Der Satz über implizite Funktionen liefert eine lokale Kurve mit C′=−A⁻¹b. Nach der Schur-Komplement-Formel folgt

    B′(t) = (15 − 17 eᵀ A⁻¹ b)/32 = D*/(32 D).

Alle eingeschlossenen Ableitungen liegen zwischen 0,13356 und 0,46873. Am Ausgangspunkt gilt y21=B. Da y21 fest bleibt, wechselt das Vorzeichen von B−y21. Die übrigen Fensterbedingungen, die Positivität ausserhalb des Nullsektors, die Ordnung und die Gerätebedingungen haben strikte Reserven. Sie bleiben in einer hinreichend kleinen Umgebung bestehen. Die fest vorgegebenen Nullgewichte bleiben unverändert. Damit ist die Behauptung gezeigt.

Der Satz gibt keine einheitliche endliche Schrittweite an. Insbesondere ist das Ergebnis für unabhängig festgehaltenes wT oder vorgeschriebenes η nicht bewiesen. Zusätzliche Aufzeichnungen und weitere Gleichungen könnten die zugelassene Familie einschränken.

### Zweiter Rechenweg

kontrolle.py prüft zunächst die Kontraktion für den jeweiligen archivierten Schnitt einschliesslich der zusätzlichen Gleichung y21=B. Danach berechnet das Programm A und b unabhängig von der Intervall-Hesse-Matrix. Es benutzt die ursprünglichen Kanten und ganzzahlig skalierte zentrale Differenzen. Bei festem λ sind die Gleichungen höchstens quadratisch, daher sind die Differenzen exakt. Eine gerundete Inverse M dient nur als Vorschlag.

Für Würfelradius h ist der Fehler je Kantenbeitrag zu einem Matrixeintrag kleiner als 500 h. Tatsächlich kommen nur Terme ±c w, ±c Δy oder null vor, mit |c|<200, |Δy|<20, |w|≤1 und Änderungen von höchstens h für c und w sowie 2h für Δy. Bei der gemeinsamen Uhr ist die Differenz der beiden Richtungsindikatoren ebenfalls höchstens eins im Betrag. Eine gemeinsame obere Schranke für die Zeilensummen der Abweichungen von A und b ist daher δ=500 h mal Kantenzahl mal (Spaltenzahl von A plus eins). Mit der Maximumsnorm und der zugehörigen Zeilensummennorm gilt

    r = ‖I−MA‖ + ‖M‖ δ < 1,04 × 10⁻¹¹
    q = −Mb
    ‖C′−q‖ ≤ (‖M‖ δ + r ‖q‖)/(1−r).

Die erste Ungleichung garantiert Invertierbarkeit auf dem ganzen Würfel. Die zweite folgt durch Einsetzen in die Gleichung für C′. Beide Rechnungen liefern überlappende, strikt positive Intervalle für B′. Sie teilen sich die Eingangsdaten und die Beschreibung der Modellgleichungen.

## 3. Was im Transferversuch kausal verfügbar ist

Die Ordnungen N25 und N26 haben genau die drei gemeinsamen Vorgänger 0,1,2 von 3,7,21. Weder 3 noch 7 liegt in der kausalen Vergangenheit von 21. Jeder Weg über unmittelbare Ordnungsbeziehungen von einem der drei Vorgänger nach 21 führt über 15 oder 22 mit Gewicht null. Von 2 gibt es genau den Weg 2 → 15 → 16 → 19 → 21. Er benötigt eine zusätzlich angenommene Weitergabe an 15. Die Zeitpläne werden bei 2 vorgegeben. Die verteilten Vorgaben gelangen im Modell auch nach 3, über 19 nach 7 und über 3,4,23 zum Endort. Die frühesten beiden Anzeigen kalibrieren den Takt. Eine dritte frühe Marke prüft die Vereinbarkeit der Kalibrierung mit einem bekannten Sollwert.

Die angenommene Weitergabezeit pro Kante beträgt höchstens 2⁻¹⁰ Rohzeiteinheiten. Die kleinste zertifizierte Zeitdifferenz auf den für die frühe Meldung und Verteilung geprüften Kanten übersteigt 0,05852. Im Protokoll wird die Einhaltung aus den vollständigen Feldboxen festgestellt. Die Ankunfts- und Kalibriermerkmale sind bei allen Hauptversuchen wahr. Damit kodieren diese Merkmale hier keine Klassen. Eine physische Weitergabe, eine unabhängige Messung der Verzögerung und eine Erhaltungsgleichung für den Speicher sind offen.

Der Zähler folgt zᵢ=g(yᵢ−y₀)+o+εᵢ mit g>0, |εᵢ|≤2 und y₁−y₀=1. Die Schranke schliesst Rundung und Unsicherheit des berechneten Feldes ein. Für d=z₁−z₀>4 liegt der normierte Wert zwischen Minimum und Maximum der vier Quotienten (zᵢ−z₀±4)/(d±4). Der Leser kombiniert die beiden Sollintervalle a±2⁻¹⁸ und b±2⁻¹⁸ mit denselben positiven Koeffizienten wie L und B. Ein früher Prüfimpuls schliesst eine spätere Drift nicht aus. Der gemeinsame affine Takt ist eine Annahme. Bei der späteren Variante werden die tatsächlich simulierten Marken 3 und T anstelle der Sollintervalle verwendet.

Der gesonderte Vorzeichentest benutzt die acht Anzeigen 2,15,16,17,19,20,21,22 in dieser Reihenfolge und die bekannte Kopplung. Die Koeffizienten sind

    (8, −16, 9, 9, −1, 9, λ−17, −λ−1).

Ihre Summe ist null. Der Vergleich meldet das umgekehrte Vorzeichen der gewichteten Summe, falls deren Betrag das Doppelte der Summe der Koeffizientenbeträge übersteigt. Die Referenz wird aus der Endspalte −wT Σ_i c_iT (yT−yi) gebildet. Alle 160 Vorzeichen stimmen überein, je 80 pro Richtung. Das ist ein endlicher Befund. Die simulierten Ausfälle betreffen die Zeitreferenz, während die acht Anzeigen und λ für den Vorzeichentest weiter verfügbar bleiben.

## 4. Stichprobe und Ergebnis

Je Basiskonfiguration werden zwei neue Lösungen zu denselben gestörten Randwerten gesucht. Hinzu kommt ein grenznaher Anker mit rational gerundeter Kopplung. Bei den beiden Varianten um diesen Anker wird y3 um ±2⁻¹² verschoben. Die vier gehaltenen Gewichte w7 bis w10 werden zusammen mit weiteren freien Grössen neu gelöst. Die lokalen Uhren sind exakt gemeinsam, die lokalen Gewichte dürfen bei diesem Versuch variieren. Das ist eine andere Konstruktion als der Satz in Abschnitt 2. Die regulären Fälle verwenden eine vorab gezogene Kopplung, die Grenzfälle eine gezielt berechnete. Der Leser benutzt λ nur für das Vorzeichen.

Die 96 regulären Lösungen einschliesslich der 32 Anker haben Nachweisradius 10⁻⁴². Die 64 Varianten haben Radius 10⁻²¹ für die neu gelösten Grössen und teilen die exakten lokalen Uhrparameter ihrer Anker. Beide Nachweise prüfen eine strikte Selbstabbildung und Kontraktion. Die Gleichungen werden zusätzlich aus den archivierten Kanten gegengeprüft. Kein geplanter Zustand fiel aus. Die Vorsortierung, die Sollwerte und die Ausleseregel sind in der Prüfkette festgehalten. Der Generator kennt die Zielgeometrie und prüft die Varianten bereits bei der Erzeugung. Der getrennte Leser erhält keine Zuordnung.

| Bedingung | Erfüllt | Verletzt | Richtig gemeldet | Falsch | Offen |
|---|---:|---:|---:|---:|---:|
| Untere Grenze | 160 | 0 | 160 | 0 | 0 |
| Obere Grenze | 85 | 75 | 128 | 0 | 32 |
| Vorläufer 19 | 130 | 30 | 160 | 0 | 0 |
| Drei Zeitbedingungen gemeinsam | 85 | 75 | 128 | 0 | 32 |

Die 32 Anker haben einen Abstand zur oberen Grenze zwischen 1,89 × 10⁻¹⁵ und 3,71 × 10⁻¹³. Die Feldrechnung ordnet 21 innen und 11 aussen ein. Der Leser enthält sich bei allen 32. Es gab keine reale Verletzung der unteren Grenze in dieser Stichprobe. Zwölf synthetische Kontrollen betreffen beide Schwellen, je zwei Verstärkungen und drei Lagen. Getestet wurden für jede Grenze beide Seiten und Gleichheit. Diese künstlichen Anzeigen lösen kein Feldproblem.

Die 64 Paarvarianten haben dieselben lokalen Zählerstände innerhalb jedes Paars. Ihr Abstand zur oberen Grenze ist jeweils ungefähr 0,00011444. Bei Vertauschung des Fahrplans entsteht exakt die reguläre Lesereingabe der Gegenvariante. Die 64 Fehlurteile folgen daher zwangsläufig aus dem Erfolg bei korrekter Zuordnung. Sie quantifizieren keine natürliche Fehlerwahrscheinlichkeit. Eine fehlende, zu späte oder als unkalibriert gekennzeichnete Vorgabe führt in je 160 Fällen zur Enthaltung. Eine unerkannte Fehlkalibrierung wurde damit nicht ausgeschlossen.

## 5. Nachträglicher Vergleich auf positiven Wegen

Die folgenden Rechnungen verwenden dieselben Daten. Für den Vergleich am Endort genügen vier Zählerstände. Die Anzeige 3 erreicht T über 4 und 23. Die Anzeigen 19 und 21 erreichen T über 21 bzw. 23. Alle beteiligten Ereignisse haben positives Gewicht. Unter der vorgegebenen Gleichung yT=y7 und einer gemeinsamen affinen Skala innerhalb der Messung reichen die Vorzeichen von

    32 z21 − 17 z3 − 15 zT
    15 z3 + 17 zT − 32 z21
    17 z3 + 15 zT − 32 z19.

Der Offset fällt weg. Die Fehlerschranke beträgt 64 × 2 = 128 Zählschritte. Gemeldet wird erst bei einem Betrag über 128. Eine wahre Rohzeitreserve m mit 32 g m > 256 garantiert eine sichere Entscheidung für alle zulässigen Fehler. Bei g≥2¹⁷ reicht diese hinreichende Schranke für alle 128 regulären und verschobenen Zustände, bei 2¹⁶ für 64. Das ist eine Abschätzung auf den vorliegenden Zuständen. Der spätere Vergleich ergibt 128 richtige, null falsche und 32 offene Meldungen. Bei allen 64 Vertauschungen widerspricht er der frühen Entscheidung. Es gibt keinen Rückweg zu 21. Die Beurteilung des Widerspruchs erfolgt extern.

### Aufteilung des vollständigen Kriteriums

Die zu 21 unvergleichbaren Ereignisse sind genau 3,4,5,6,7,8,9,10,11,12,13,14,18. Ort 3 liegt vor L. Ort 7 liegt nach B, ebenso seine Nachfolger 8,9,10. Die acht übrigen Orte 4,5,6,11,12,13,14,18 können ihre Anzeigen über ausschliesslich positiv gewichtete Zwischenorte an 7 weitergeben. Dort ist die Bedingung prüfbar, dass keiner dieser acht Werte in [L,B] liegt. Am Endort T lassen sich die drei zeitlichen Bedingungen sowie die Nachläufer 23 bis T−1 prüfen. Die kleinste Zeitreserve je benutzter Kante über beide Berichte ist grösser als 0,17603. Die Listen der Kanten stehen in Verteilt.json.

Das vollständige Kriterium ist die logische Konjunktion beider exakten Teilurteile. Bei unsicheren Anzeigen schliesst ein sicheres Veto den Fall aus. Andernfalls müssen beide Teile sicher zustimmen. In der Stichprobe meldet 7 genau 31 Vetos, jeweils wegen 18. Alle 31 Fälle sind am Endort schon ausgeschlossen. 33 weitere Fälle scheitern ausschliesslich am Endort. 64 bestehen beide Teile. 32 bleiben am Endort offen. Deshalb liefert der zweite Bericht in dieser Stichprobe keine zusätzliche entschiedene Klassifikation.

Ort 7 und Ereignis 21 haben in beiden Ordnungen keinen gemeinsamen Nachfolger. Insbesondere können die beiden Endberichte nirgendwo im vorhandenen Netz gemeinsam empfangen werden. Die Aufteilung ist eine überprüfbare externe Auswertung unter der Randbindung. Sie beweist weder die Notwendigkeit beider Berichte für jede denkbare Entscheidungsregel noch die physische Realisierbarkeit einer gemeinsamen Auslese.
