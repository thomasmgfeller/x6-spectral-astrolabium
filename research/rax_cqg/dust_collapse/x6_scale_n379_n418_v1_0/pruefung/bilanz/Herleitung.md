# N409–418 · Wie viel kostet eine späte Nachricht?

[Programm](test.py) · [Rohwerte](Lauf.txt) · [Signaltest](sicht.js) · [Alarme](Sicht.txt)

Bedingte Beispielrechnung. Wir setzen die Zeiten und die Ordnung von aussen. Die Gewichte folgen wie in N373–376 aus Variante II mit Λ = 0. Der Zugang ist ein präparierter, unveränderlicher Baum. Es gibt keine Messzeit und keine physikalische Eichung. K bezeichnet die Stammzahl, dᵤ den Grad im Zugangsbaum.

## N409 · Was ist vor der ersten Nachricht vorhanden?

N381 erfordert in seiner minimalen Darstellung K−1 Eltern und 2(K−1) Inzidenzen. Zusätzlich brauchen wir die vollständigen lokalen Anschlüsse, gerichtete Zustellung, stabile Marken und eine gemeinsame, frische Versuchsepoche. Die Elternordnung aus N380 wird **nicht** in die disjunkten Sechserstämme eingeklebt. Dies würde neue Vorfahren schaffen und eine erneute Prüfung der Stammgleichungen verlangen. Wir führen die Kosten der Zugangsannahme separat. Die folgende Rechnung beginnt an bereits eingerichteten Anschlüssen. Eine Gesamtbilanz der Erzeugung ist damit offen.

## N410 · Welche Ereignisse werden in der Wirkung sichtbar?

Pro Stamm 99 Orte und vier P wie N373. Die Marke aᵤ = (40503u+23) mod 65536 wird ab u=0 in den drei r-Uhren als 1,8+aᵤ·2⁻²⁶ ± 2⁻²⁸ gelesen. Die ungerade Steigung macht die Testmarken verschieden. Wir übernehmen die vier P-Zeiten p+jτ mit j=1,…,4 und τ=1/256. Alle weiteren Gruppen entstehen einen Takt nach ihrem spätesten Elternort, ausser beim ausdrücklich verzögerten Paket.

* M(u,v) besteht aus vier gleichzeitigen Orten mit allen P von u und allen M(w,u) ausser w=v als Eltern.
* T(u) besteht aus vier gleichen Abschlussorten mit allen P von u und sämtlichen Eingangsgruppen. T bescheinigt nur den lokalen Empfang.
* Für jedes benachbarte Paar der Markenordnung setzen wir einen gemeinsamen Ort O mit den acht T beider Seiten, sofern beide fertig sind. O ist eine hypothetische Auslese. Die zusätzliche direkte Zusammenführung wird in der Ordnung berechnet, ihre Verfügbarkeit über den Baum bleibt unbewiesen.

Die Eltern einer Gruppe sind unvergleichbar, da die ankommenden Teilbäume disjunkt sind. Die Richtungen eines Anschlusses gehören zu verschiedenen Ereignissen. Die Liste steckt in der angenommenen Lesbarkeit der Vorgeschichte. Die vier Orte modellieren die Abhängigkeit eines ganzen Pakets unabhängig von seiner Länge. Eine reale Bitcodierung fehlt.

## N411 · Wie wird die Rückwirkung kontrolliert?

Jeder indirekte Vorfahr ab M und T hat mindestens vier Zwischenorte durch eine vollständige Gruppe. Auch die vier verschieden getakteten P haben dieselben Eltern. Mit den Schichtkoeffizienten (1,−9,16,−8) bleiben für die neuen Spalten nur direkte Eltern. Für einen neuen Ort j mit Δᵢⱼ = tⱼ−tᵢ und L = 280576/531 gelten daher

    mⱼ = 137/2 + Σᵢ Δᵢⱼ²                    0 < mⱼ < L
    wⱼ = mⱼ/L                               Sⱼ = 16 − 1024 wⱼ²
    ΔRᵢ = mⱼ Δᵢⱼ                            Rⱼ beginnt bei −Σᵢ ΔRᵢ

Jede Kopie zählt einzeln. Die Summe der Reaktionsänderungen einschliesslich der neuen Orte ist exakt null. Dies ist eine Identität der Ableitungen. Eine Energieerhaltung für Pakete folgt daraus nicht.

Das Programm berechnet die Zusatzspalten rational und die Stammwerte per Intervall auf dem Raster 10⁻⁵². Für K = 2, 4, 8, 12 auf Pfad, Binärbaum (Elternindex ⌊(u−1)/2⌋) und Stern vergleicht es zusätzlich die vollständigen Vorfahrenmengen im unveränderten Kern mit der Reduktion anhand aller Einzelreaktionen, neuer Gewichte und Gesamtwirkung. Differenzintervalle enthalten null. Die Stammrechnungen teilen denselben Kern. Für 16, 32, 64, 128, 256 und 512 wird nur die Reduktion benutzt. Die Protokolle runden Maximalbeträge auf und geben ganzzahlige Einschliessungen der Wirkung.

## N412 · Was spart der Baum bei gleichem Ausgabeziel?

Bei vollständigem Empfang erzeugen 103K Stamm- und P-Orte, 8(K−1) M, 4K T und K−1 O zusammen 116K−9 Orte. Ab den Stammanschlüssen zählen wir 16K Links zu P, 16Σdᵤ² zu M, 16(3K−2) zu T und 8(K−1) zu O. Die folgende Gegenüberstellung verwendet dieselben Marken, Uhrenschritte und Ausgabeziele bei K = 128. Die Zugangspräparation und die Realisierung der Listen sind ausgenommen.

| Aufbau | Orte | Links ab Anschlüssen | Vorrat nach N413 | letzter Takt ab p |
|---|---:|---:|---:|---:|
| N376 alle Paare | 46 335 | 523 256 | 260 096 | 7 |
| Pfad | 14 839 | 17 272 | 10 144 | 133 |
| Binärbaum | 14 839 | 19 256 | 12 128 | 19 |
| Stern | 14 839 | 269 272 | 262 144 | 8 |

Bei beschränktem Grad wächst die Linkzahl linear, beim Stern quadratisch. Der Stern braucht in unserer Buchung sogar mehr Vorrat als die Referenz. In allen drei Fällen bleiben 260 096 **Nutzbits** nach N396. Die gleiche Zahl in der Vorratsspalte von N376 hat eine andere Einheit. Die neuen M,T,O erreichen aufgerundet 281, 42 und 140 Reaktionseinheiten, während die Gesamtspitze jeweils aufgerundet 24 074 erreicht. Die gesetzte Testgrenze 25 000 ist keine Naturkonstante.

## N413 · Reicht ein ganzzahliger Startvorrat?

Jeder Link Pᵤ→M(u,v) trägt dᵥ Einheiten, P→T und jeder aus M oder T ausgehende Link eine. Damit braucht jeder der vier Eingänge jeder P-Kopie 1+Σᵥ dᵥ über die Nachbarn v. Der Gesamtvorrat ist 16(K+Σdᵤ²). Jede M-Kopie erhält 4dᵥ+4(dᵤ−1), liefert 4dᵥ und behält 4(dᵤ−1). Jede T-Kopie erhält 4(1+dᵤ) und gibt den Ausgabegrad ab. Jedes O behält acht. Die Summe der Reste ist der Startvorrat. Damit ist ein hinreichender Fluss konstruiert. Minimalität und kalorimetrische Bedeutung bleiben offen.

## N414 · Was bleibt nach einem Ausfall?

Auf dem Achterpfad lassen wir jeweils die betroffene M-Gruppe und alle davon abhängigen Gruppen entfallen. Das ist eine neue Ordnung ohne erfolglose Sendeversuche. Beim Verlust 0→1 schliesst nur 0 ab, in Gegenrichtung sieben Stämme mit sechs gemeinsamen Ausgaben. Beim Verlust 3→4 oder 4→3 sind jeweils vier fertig, aber es entstehen null bzw. ein O. Die Markenfolge nach aufsteigendem Wert ist 0,5,2,7,4,1,6,3. Die jeweilige fertige Hälfte enthält unterschiedlich viele benachbarte Paare dieser Folge. Alle vier Fälle sind voll gerechnet. Die Bilanz verlorener Träger ist mit dieser Löschung nicht bestimmbar.

## N415 · Wann verletzt eine Verzögerung die Lastgrenze?

Wir verschieben M(0,1) am Achterpfad um n zusätzliche Takte. Alle abhängigen Orte folgen der Regel aus N410. Der erste Verdacht am Sender verfehlt die kritische Stelle. Für n ≥ 7 liegt T(6) bei n+11 Takten, seine beiden Eingänge bei n+10 und 5. Die beiden Ausgaben mit 1 und 3 liegen einen Takt später. Damit gilt unabhängig vom Rekursionsprogramm

    m₆ = 137/2 + τ² [Σⱼ₌₇…₁₀ (n+j)² + 4 + 4(n+6)²]
    R₆ = −m₆ (8n+62)τ + [137 + 4τ²(2+36+16)]τ.

Der erste Term fällt streng. Die Vollrechnung bestätigt bei n=1764 und 1765 jeweils das Maximum des Betrags an T(6), mit 24 996,352628 bzw. 25 034,424149. Die logischen Ausgaben bleiben gleich. Bei 1933 ist die Spalte noch zulässig, die Last bereits überschritten. Bei 1934 liegt allein m₆ über L. Auch den zunächst vorgesehenen Versuch 2048 verwerfen wir wegen unzulässigen Gewichts. Für solche Ordnungen geben wir keine gültige Reaktionsspitze an. Die Schwelle betrifft genau dieses Zeitmodell.

## N416 · Was kosten Wiederholungen und Rückstellung?

Bei höchstens a unabhängigen Versuchen je Richtung mit Chance p genügt bereits eine erfolgreiche Kopie. Für fest a Kopien je Paket ist die Chance auf vollständigen Empfang [1−(1−p)^a]^(2K−2). Bei K=128 und p=0,99 braucht es für mindestens 99 % erstmals drei Kopien. Im vollständigen Lauf sind dies 762 Pakete mit 780 288 Nutzbits. Die Wahrscheinlichkeit betrifft den Empfang, keine Frist und keine Kollisionsfreiheit der Marken. Gemeinsame Ausfälle würden die Rechnung verändern.

Ein einfacher Speicher hält pro Stamm K Wörter einschliesslich Eigenwert, je Anschluss ein Empfangs- und ein Sendebit. Bei K=128 sind das netzweit 262 144 Datenbits und 508 Statusbits. Bei Erhalt der eigenen Marke müssen vor Wiederverwendung bis zu 260 096 fremde Datenbits und 508 Statusbits logisch freigegeben werden. Metadaten, Sendepuffer, alte Kopien und die sichere Epochenumschaltung kommen hinzu. Freigabe zählt weder tatsächliche Bitwechsel noch Wärme. Für Wiederholung, physisches Löschen und die Epochenbarriere fehlen Träger und Zeiten. Die Rückwirkung dieser Vorgänge bleibt offen.

## N417 · Was erkennt das Causal Lab?

Das unveränderte signal.js verarbeitet fünf synthetische Reihen von 512 Paketanzahlen mit 128 Referenzwerten. Bei 16 Stämmen sind es 30 Pakete und zyklisch 0 bis 7 Kopien. Ein Zusatz von 37 bei Index 192 löst dort einen lauten Alarm aus. Zwei weitere Pakete pro Lauf ab Index 256 lösen den ersten leisen Alarm bei 279 aus. Die Kombination zeigt beides. Basis und Austausch eines Pakets gegen eine Kopie bleiben ohne Alarm, weil die Anzahl identisch ist. Indizes beginnen bei null. Die Funktionsprobe liefert keine Messstatistik. Kein mathematischer Schluss hängt vom Detektor ab.

## N418 · Wo endet der Nachweis?

Die lokale Freigabe ist auf einem verlässlich vorbereiteten Baum möglich. Ein allgemeiner autonomer Ursprung der ersten Verbindung, eine globale Freigabe unter Verlusten und eine vollständige physische Kostenbilanz sind offen. Der Schritt zur physikalischen Deutung wird hier abgebrochen. Ein nächster gezielter Test wäre ein dynamisch erzeugter gemeinsamer Nachfolger zweier bislang getrennter Stämme samt Auswahlregel für dessen Eltern. Dabei sind die Änderung der bisherigen Stammreaktionen und die Herkunft der Auswahl getrennt zu prüfen. P3 HOLD.
