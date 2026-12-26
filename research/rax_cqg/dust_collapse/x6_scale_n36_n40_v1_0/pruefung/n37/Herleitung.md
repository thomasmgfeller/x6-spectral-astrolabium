# N37 · Eine Randfunktion aus vier Uhren

## Was sich ändert

Für N32 und N35 war die neueste Zeit bereits frei stationär. Wir untersuchen eine andere Randbedingung. Beim Anfügen einer Spalte wird jeweils nur der älteste der vier aktiven Zeitwerte im Variationsproblem frei, die vier ausgehenden Zeiten gelten als Randwerte. Alle realisierten Uhren bleiben beim Fortschreiben gespeichert. Die neuen Gewichte variieren frei. Die Kette, die Entscheidung weiterzubauen und die Anfangsrandfunktion sind Eingaben. Wir verwenden nur den unmarkierten Staubterm. Der konstante Zuwachs des geometrischen Terms hat auf diesem festen Graphen keine Feldableitungen. Keine Übertragung der A7-Steller oder der sechs korrigierten Kopplungen.

## Variation und Anfangswertproblem

Seien t=(t₀,t₁,t₂,t₃) aufsteigend, p=∇S(t) die Ableitungen der eingehenden Randfunktion. Die erste Funktion kann lokal affin mit den angegebenen Steigungen gewählt werden. Sie vertritt die ganze anfängliche Präparation, ohne vier zusätzliche Staubspalten mit unbekannter Vorgeschichte. Anfangszeitwerte und Steigungen werden einmal gesetzt. Nachher werden keine Lasten vorgeschrieben. Die zu extremierende Funktion am Schritt ist

    S(t) − w F/2,   F = 19 + Σ cᵢ(y−tᵢ)²,   c = (−8,16,−9,1).

Für die ausgehenden Randargumente u=(t₁,t₂,t₃,y) variiere t₀ und w. Die beiden Bedingungen sind p₀−8w(y−t₀)=0 und F=0. Die gemischte zweite Ableitung ist −8(y−t₀), die reine nach w null. Die Hesse-Determinante ist strikt negativ. Es handelt sich um Stationarität, kein Minimum. Beim Vorwärtslösen kennen wir t₀ und bestimmen stattdessen y und w. Mit B=Σ cᵢ tᵢ und Σ cᵢ=0 folgt

    y = (19 + Σ cᵢ tᵢ²)/(2B),        w = p₀/[8(y−t₀)].
    q = (p₁+16w(y−t₁), p₂−9w(y−t₂), p₃+w(y−t₃), Bw).

q ist die Ableitung des stationären Werts nach u. Bei B=0 fehlt entweder eine Lösung oder die eindeutige neue Zeit. Wir stoppen auch bei y≤t₃ oder w ausserhalb (0,1). Da q₃=Bw ≠ 0 ist, würde eine sofort freie Endzeit den regulären Schritt ausschliessen. Die Konstruktion löst das zweite N35-Hindernis ausdrücklich durch eine andere Randbedingung. Sie hebt es im alten Problem nicht auf.

## Dynamik und Bilanz

Sei φ(t)=u. Es gilt ∂y/∂tᵢ=−cᵢ(y−tᵢ)/B, insbesondere ∂y/∂t₀≠0. Daher ist φ lokal invertierbar. Auf der Lösung ist F=0, also S_neu=S∘φ⁻¹ bis auf eine Konstante. Explizit gilt q·du=p·dt und damit durch äussere Ableitung Erhalt der kanonischen Zweiform. Das Programm prüft den linearisierten Übergang auf allen acht Basisrichtungen und ihren Paarungen an zehn Zuständen. p sind Ableitungen, keine weiteren frei variierten Felder. Die Fortsetzung eines einzelnen Laufs benötigt nur vier Zeiten und vier Steigungen, nicht den Verlauf der Funktion abseits dieser Daten. Exakte reelle Eingaben besitzen damit keine garantierte endliche Bitlänge.

Die beiden Enden jeder Kante liefern zusammen null Reaktion und das negative gewichtete Abstandsquadrat als Moment. Daher

    Σq=Σp,         u·q−t·p=19w.

Bei t=(0,1,2,3), p=(32,−16,2,1)/8 erhält man y=4, w=1/8 und q=p. Jede offene Ableitung wird weitergereicht, bis sie beim Austritt verschwindet. Drei Ausschlusskontrollen prüfen fehlende Steigung, entartete Zeiten und falsche Reihenfolge.

## Was der Rand leisten müsste

Die Impulssumme gehört zur gemeinsamen Zeitverschiebung der Spalten. In S1-Einheiten trägt sie den Faktor S★/(19 T★). Bei Änderung des Ursprungs ist die Momentdifferenz wegen der Summenbilanz invariant. Das Moment ist keine gemessene Energie. Bei einer tatsächlichen Beendigung mit frei variierten Endzeiten müsste ein weiteres System die vier entgegengesetzten Ableitungen erzeugen. Die Variation dieses Anschlusses müsste −q·du liefern. Ein blosses Vorzeichenwechseln liefert weder einen physikalischen Träger noch eine positive Speicherenergie. Die gerichtete Variation braucht keine späteren Randdaten, aber die Erzeugung der Anfangssteigungen, die Versorgung eines Geräts und die Wahl der Geometrie bleiben offen. Kausalität ist hier die Abhängigkeit von einer geordneten Vergangenheit. Sie ist keine Herleitung eines physikalischen Energieflusses.
