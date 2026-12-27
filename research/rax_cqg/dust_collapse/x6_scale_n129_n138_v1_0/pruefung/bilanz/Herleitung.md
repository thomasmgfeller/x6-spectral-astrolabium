# N134–N137 · Was kostet der nächste Schritt?

Diese explorative Ergänzung verbindet die zwei getrennten Versuche aus dem [Plan](../Plan.md). Wir stoppen wie in [A](../energie/Herleitung.md) vor dem ersten nicht gedeckten Befehl. Für den ungekürzten Verlauf berechnet [test.py](test.py) die Befehle durch Faltung mit B, C und H aus [B](../stabil/Herleitung.md) bei q=0. Das ist eine Auswertung des Reglers und kein zusätzlicher Zugriff des Reglers auf den Fremdimpuls. Bei Messrundung ist der Fehler im Schritt j erst für Befehle ab j+7 wirksam. Bei einem reinen Sektor erhält man durch symmetrisches Runden auf beiden Armen dieselbe Rundung wie im Sektor. Die Tabelle zeigt den gleichsinnigen Impuls 1/16384. Die weiteren 35 Fälle stehen im [Protokoll](Lauf.txt).

| Nachkommabits | Ergebnis über 32 Schritte | Paararbeit beider Arme in E₀, gerundet |
|---|---|---:|
| exakt | gedeckt | 0,028634 |
| 20 | erste Deckungslücke bei j=9 | abgebrochen |
| 24 | gedeckt | 0,388819 |
| 28 | gedeckt | 0,030958 |
| 32 | gedeckt | 0,028709 |

24 Bits begrenzen hier die Spitzenkraft ausreichend. Die Restfehler treiben immer wieder neue Befehle an. Sie kosten bis zum Schnitt mehr als das Dreizehnfache des exakten Vergleichs. Eine Laufzeitgarantie folgt daraus nicht. Die Regel verwendet neue freie Paare für jede Ausführung und exakte interne Arithmetik. Für den endlichen Versuch reichen höchstens 32 Paare je Arm. Ob die Geräte und das Netz danach erneut starten können, ist eine andere Frage.

## N134 · Zwei Nachrichtenkanäle

Jede Station sendet bei j den gerundeten Wert x[j] und wartet mit beiden Messwerten bis j+3. Vorgeschichte und Startschicht sind bekannt. Der Regler arbeitet mit gleichen Befehlen an beiden Orten und benötigt in diesem Versuch keine Meldung über das Eintreffen der Fremdlast. Geräteabweichungen und unabhängige Befehlsfehler würden das ändern. Die Fortschreibung der Strecke selbst kann weitere Kanäle für Gesamtlasten erfordern, siehe [N124](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/c562fb9a81a1c1a1270d6000584d4e75caf6feef/research/rax_cqg/dust_collapse/x6_scale_n119_n128_v1_0/pruefung/stabil/Herleitung.md). Die folgende Teilbilanz umfasst nur die Messdaten.

Wir beschränken die Nachrichten auf |x| ≤ 1/16. Bei Überschreitung endet der Versuch vor dem Senden. Das Raster 2⁻ᵇ hat in diesem Intervall einschliesslich beider Grenzen 2^(b−3)+1 Stufen. Eine Nachricht mit fester Wortlänge braucht deshalb r=b−2 Bits. Als konkrete, zusätzliche Trägerkonvention senden wir in jedem Bitplatz eine von zwei orthogonalen Wellen gleicher Energie ε=2⁻²⁰ E₀, auch für eine Null. Drei volle Schichten Laufzeit, verlustfreier Transport, vollständige Absorption im Empfänger. Die Energieskala ist frei gewählt und keine physikalische Untergrenze. Bei Schnitt unmittelbar nach T Sendepaaren, vor Entgegennahme der bei T fälligen Nachrichten, gilt

    externe Sendeenergie = 2 r T ε
    im Kanal = 2 r min(T,3) ε
    aufgenommen = 2 r max(T−3,0) ε.

Bei 20 Nachkommabits und T=32 ergeben sich 1152, 108 und 1044 Bitenergien. Das ist eine separate Kanalprobe über 32 Takte. Der abgebrochene Versuch verbraucht bei j=9 einschliesslich dieser Sendung 360 Bitenergien. Endliche Wandlerwirkungsgrade, Zeitbasis, Synchronisation, Hilfsrechner und Sensorarbeit sind offen. Bei exakten beliebigen reellen Messwerten existiert kein endlicher Festcode ohne Zusatzannahmen. Die frei einstellbare Dauer τ ist weder die physikalisch gemessene Laufzeit noch eine aus X6 gewonnene Eigenzeit.

## N135 · Rest, Stopp und Rückstellung

Beim erfolgreichen exakten Vergleich in der ersten Zeile verbleiben in Netz und Tanks insgesamt 0,47136584… E₀. Die Paarenergie liegt ausserhalb dieser Speicher. Für eine erneute Präparation bei gleichem Anfangsvorrat fehlen ohne Rückgewinnung mindestens 0,02863415… E₀ allein für diese Energiedifferenz. Selbst eine perfekte Rückgewinnung müsste zusätzlich die richtige Verteilung und Phase herstellen. Die unterwegs befindlichen Bits werden beim Stopp entweder mitgezählt oder während dreier weiterer Empfangsschritte absorbiert. Die im Empfänger gespeicherte oder in Wärme übergegangene Energie wird nicht erneut gutgeschrieben.

Ein lokaler Abbruch ist frühestens drei Schichten später auf der anderen Seite bekannt, sofern man hierfür einen weiteren Meldeweg einrichtet. Die Schnitte in A sind Auswertungen. Eine beidseitig sofortige Notabschaltung ist daraus nicht herleitbar. Bei unbekanntem Ende bleibt zudem der Mindestfehler 737953/4096 aus N110 für die dortige sofortige Endlast bei gleicher Vorgeschichte bestehen. Weder die Arbeit der ursprünglichen 28 Zeitstützen und vier Gewichtsreaktionen noch jene des Schalters ist hier bestimmt.

Ein binäres Schieberegister kann umkehrbar weiterlaufen, falls das verdrängte Bit mit ausgegeben wird. Der Test zählt für Längen 1 bis 9 alle Bilder einschliesslich dieses Bits. Beim Zurücksetzen von n beliebigen Bits auf einen festen Wert muss eine injektive Erweiterung mindestens 2ⁿ verschiedene Restzustände unterscheiden, sofern der übrige Eingang gleich ist. Das ist eine Aussage über unterscheidbare Zustände. Die Arbeit der Rückstellung erfordert ein Gerätemodell. Sie wird nicht gleich null gesetzt.

## N136 · Welcher autonome Abschluss ist ausgeschlossen?

Im ungestörten, idealen linearen Sektor ist S die 20-komponentige gemeinsame Historie aus 14 Zeitwerten und sechs Befehlen. Der Prüfer bildet alle Basisvektoren direkt mit der Vorhersageregel ab. Es gilt erneut A¹⁹ ≠ 0 und A²⁰ = 0. Eine symplektische Abbildung müsste für eine nichtsinguläre schiefsymmetrische Matrix Ω die Gleichung AᵀΩA=Ω erfüllen. Der Rang links ist kleiner als 20. Damit scheitert eine reguläre Hamiltonsche Fortschreibung auf diesem Zustand. Ebenso kann keine strikt positive quadratische Energie auf diesem gesamten Register unter A erhalten bleiben. Nach 20 Schritten wäre sie überall null.

Selbst eine glatte lokal umkehrbare Erweiterung F auf einem offenen Zustandsbereich mit freier Projektion π auf alle 20 Koordinaten kann dort nicht für **alle** verborgenen Anfangswerte πF=Aπ erfüllen. Die Ableitung links hätte Rang 20, rechts höchstens Rang A. Vorausgesetzt wird eine Projektion mit Rang 20 an Ausgang und Eingang. Eine speziell präparierte Teilmenge, eine nichtreguläre Wirkung, ein offenes System mit auslaufenden Trägern oder eine abweichende Dynamik fallen nicht unter diese Aussage. Insbesondere sind die 20 Registerwerte eine Darstellung mit redundanter Historie. Dies widerlegt keine Wirkung auf einem kleineren physikalischen Zustandsraum. Hinzu kommt der unstetige Entnahmeschalter in A. Eine gemeinsame physikalische Wirkung bleibt offen. Die stationäre Randwirkung wird beibehalten.

## N137 · Entsteht eine neue Schicht?

Der Übergang arbeitet auf zwei vorgegebenen Stationsketten. Die Zahl ihrer Plätze ist bereits festgelegt. Als Gegenprobe wird die Energie der jeweils abgehenden Paare lokal gesammelt. Ein idealer Empfänger speichert pro vollständigem Quantum q eine Marke mit Energie q. Rest R bleibt im Empfänger. Der Zuwachs an Marken bei der aktuellen Zahlung ist floor((R+E₀u²)/q), anschliessend wird der gebundene Betrag abgezogen. Diese Aufteilung ersetzt den Posten abgegebene Paararbeit, sonst würde dieselbe Energie zweimal gezählt. Sie ist eine einseitige Zusatzregel ohne Rückwirkung und ohne Kostenmodell für den Zähler.

Für denselben exakten Impuls in der ersten Tabellenzeile ergeben q=E₀/256 und E₀/128 zusammen über beide Stationen sechs und zwei Marken. Bei 24 Bits sind es 98 und 48. Jederzeit gilt Anzahl mal q ≤ abgegebene Energie ≤ E₀/2. Die zwei Zählungen haben identische Stationsverläufe. Weder q noch neue kausale Beziehungen folgen aus dem Regler. Eine autonome Geburt von Raumzeitereignissen oder eine Wachstumsrate wird damit nicht nachgewiesen. Die physikalische Folgeprüfung mit erzeugten Schichten ist NOT_RUN.
