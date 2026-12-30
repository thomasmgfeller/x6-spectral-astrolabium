# N924 · Zwei mechanische Sperren am Empfänger

[Beschluss N923](N923.md) · [Rechnung](verriegelung.py) · [Grenzen](verriegelung.json)

**Teilnachweis.** Ein federbelasteter Schieber kann die beiden Kontaktenden mechanisch verknüpfen, falls die tatsächlichen Enden als hinreichend genau gekoppelte Nockenlagen vorliegen. Mit zwei unabhängig wiederholten Marken des bisherigen Fehlerbudgets scheitert der hier geprüfte Entwurf. Der mechanische Anschluss an die beiden Kontakte und eine belastete Ausgangsklinke bleiben offen.

## Aufbau und Zusatzannahmen

Der Versuch betrifft die beiden neuen Kontakte an B. Die frühere Freigabe an A bleibt wie in N923. Alle Grössen stehen in Modelleinheiten. Eine Feder mit Steifigkeit k = 0,0002 zieht einen Schieber der Masse m = 10⁻²² zur Ruhelage L = (20 ± 1)·10⁻⁶. Ein Dämpfer b = 3·10⁻¹³ wirkt gegen das Gehäuse. Anfangs gelten |x| ≤ 10⁻⁶ und |x′| ≤ 10⁻⁵. Das freigegebene Niveau beginnt bei X = (7 ± 1)·10⁻⁶. Zwei einseitige elastische Anschläge mit K = 0,015 sperren den Schieber. Jeder allein muss ausreichen.

Sei θ der Winkel des ersten Signalrotors. Für jede Seite i benötigen wir eine **materielle Kante** bei dem Winkel αᵢ, an dem der reale Übertragungskontakt einschliesslich seines eigenen Nachlaufs endet. Als bedingtes Modell liegt auf der gleichen Welle je eine Nocke mit Ruheanschlag aᵢ = (2 ± 1)·10⁻⁶. Ihre Rampe steigt mit cᵢ zwischen 109 und 111. Ihre Vorderkante liegt um dᵢ = (3 ± 2)·10⁻⁸ rad hinter der materiellen Kante. Die Toleranzen sind unabhängig. Mit [z]₊ = max(0,z) lautet die Geometrie

    sᵢ = aᵢ + cᵢ [θ − αᵢ − dᵢ]₊
    pᵢ = [x − sᵢ]₊
    m x″ = k(L − x) − b x′ − K(p₁+p₂).

Ein Anschlag gleitet bei wachsender Nockenhöhe zurück. Die Kräfte folgen allein aus den Lagen. Es gibt am Schieber keinen Befehl beim zweiten Ende und keine Uhr. Die Modellierung setzt starre Nocken in der bisherigen Rotorträgheit voraus. Sie verlangt die mechanische Bindung an die tatsächliche Endkante, auch wenn sich diese durch den individuellen Schaltfehler verschiebt. Eine nachträglich aus der gemessenen Endzeit berechnete Lage wäre unzulässig. N923 liefert eine solche materielle Kante bisher nicht. Auch die sehr kleine Schiebermasse, die grossen Geschwindigkeiten und die genaue Geometrie sind technische Zusatzannahmen.

## Sperrung und Gegenwirkung

Die Schieberenergie samt Federn beträgt

    E = (m x′² + k(x−L)² + K(p₁²+p₂²))/2
    E′ = −b x′² − K Σ pᵢ sᵢ′ ≤ 0.

Anfangs ist kein Anschlag komprimiert. Daher gilt E ≤ 4,8401·10⁻¹⁴ und durch Einzelabschätzung |x−L| < 22,1·10⁻⁶, |x′| < 32 000 sowie pᵢ < 2,541·10⁻⁶. Solange auch nur eine Rampe noch nicht begonnen hat, gilt x ≤ 5,541·10⁻⁶ < X. Das gilt beliebig lange bis H bei einem blockierten Eingang, in beiden Ankunftsreihenfolgen und bei gleichzeitigen Enden. Die Anschläge tragen endliche Kräfte. Der Wechsel der Nockensteigung erzeugt einen Momentsprung ohne Impulssprung.

Auf der steigenden Flanke erhält die Welle das **positive** Reaktionsmoment K pᵢ cᵢ. Seine Leistung entspricht der aus der betreffenden Feder abgeführten Leistung. Die Integralrechnung von N923 gestattet nur nichtpositive Zusatzmomente am Rotor. Deshalb gehört je Nocke eine ständig wirkende Reibungsbremse mit Moment 4,3·10⁻⁶ zum Entwurf. Das Nockenmoment bleibt unter 4,231·10⁻⁶. Zusammen mit den neun bisherigen Folgern bleiben alle Zusatzmomente am ersten Rotor im Intervall [−1,971403·10⁻⁵, 0]. Damit tragen die bisherigen Geschwindigkeitsgrenzen 9,94 bis 10,001 auch diese Rechnung. Bremse und Dämpfer erzeugen bis H zusammen weniger als 8,601·10⁻⁷ zusätzliche Wärme. Die Speicher dürfen je mit bis zu 10⁻⁶ beginnen und bleiben unter 1. Die Leistungsbilanz betrifft den Schieber, die ideal starren Nocken und beide Bremsen. Die Erzeugung der materiellen Endkanten ist darin offen.

## Wie spät steht die hohe Lage sicher an?

Ab dem späteren **tatsächlichen** Ende haben beide Rampen spätestens nach 5·10⁻⁸/9,94 begonnen. In weiteren höchstens 42,1·10⁻⁶/(109·9,94) liegen beide Anschläge jenseits jeder erreichbaren Schieberlage bis H. Beide Zeitgrenzen gelten auch bei genau gleichzeitigem Beginn. Für die anschliessende freie Federbewegung sind die charakteristischen Wurzeln −r und −2r mit r = 10⁹. Mit y = x−L und Anfangswerten y₀, v₀ beim vollständigen Freiwerden gilt

    y(t) = (2y₀ + v₀/r) exp(−rt) − (y₀ + v₀/r) exp(−2rt).

Ab 4·10⁻⁹ danach ist exp(−rt) < 1/50. Die positive Reihe für exp(4) bis Grad neun genügt. Damit bleibt |y| unter 1,546·10⁻⁶ und x sicher über X. Die drei Zeiten zusammen betragen höchstens 4,788718·10⁻⁸. Die hohe Lage besteht daher spätestens bei 0,009860682 bis H. Vor dem späteren Ende ist sie ausgeschlossen. Dazwischen ist kein einmaliger, prellfreier Übergang nachgewiesen. Ein belasteter Kraftabgriff am Schieber würde seine Energiebilanz ändern.

## Gegenprobe mit einer unabhängig kopierten Marke

Beide Kontaktenden dürfen gleichzeitig bei nominellen, gleichen Schwellen und Nachläufen auftreten. Bei einer Kopie der Endmarke mit unabhängigem zulässigem Fehler +10⁻⁶ rad auf nur einer Seite, sonst gleichen Phasen und Wegen, bleibt dieser Anschlag mindestens 10⁻⁶/10,001 > 9,99·10⁻⁸ länger stehen. Das überschreitet schon ohne Schieberbewegung die zulässigen 5·10⁻⁸. Der notwendige gemeinsame Bezug auf das tatsächliche Kontaktende ist daher eine wesentliche Zusatzbedingung. Dieser Befund betrifft die Kopie im untersuchten Aufbau. Der Entscheid N923 für die einmalige Übergabe bleibt bestehen.

Für eine vollständige mechanische Freigabe fehlen der gemeinsame Bau von Kontaktende und Nockenflanke mit nachgewiesenem Versatz, die Last dieser Kopplung sowie die sichere Auslösung des Folgewandlers unter Gegenkraft. N924 rechtfertigt keine automatische Ablösung der idealen Schalter.
