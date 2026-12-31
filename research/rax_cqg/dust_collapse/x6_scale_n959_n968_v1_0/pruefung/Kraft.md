# N960 und N962 · Zwei innere Kräfte zentrieren beide Paare

[Vorabplan](Pruefplan.md) · [Rechnung](kraft.py) · [Rationale Hüllen, dezimal nach aussen gerundet](kraft.json)

**Beide Paare erfüllen im idealen Schaltmodell ihre Lage- und Tempogrenzen.** Am früheren Gegenbeispiel lässt sich auf derselben Bahn erst Beschleunigung zur Mitte und dann Bremsung nachweisen. Diese mechanische Teilprüfung entscheidet noch nicht, was die Arbeitsquelle nach dem Eingriff verrät.

## Lokale Mechanik

Der Schieber betätigt an der zweiten Marke zusätzlich zum Differenzabgriff einen Summenabgriff. Eine umkehrende Übersetzung eines Parallelzweigs ändert das Vorzeichen der R-Bewegung. Die Federwege sind jetzt z = q − r und S = q + r. Ein gemeinsames Verschieben beider Körper eines Paares verändert keinen der beiden Wege. Ein örtlich festgehaltener Ursprung im Raum ist damit entbehrlich. Die Nullabstände innerhalb der Paare bleiben als geometrische Präparation nötig.

Die virtuelle Arbeit F_z δz + F_S δS ergibt für B die Relativkraft F_z + F_S, für R die Relativkraft F_S − F_z. In jedem Paar wirken auf die Körper entgegengesetzte Kräfte. Der jeweilige räumliche Mittenimpuls ist konstant. Addition und Subtraktion der beiden Bewegungsgleichungen mit reduzierter Masse μ ergeben für jede Mode y mit ν = μ/2

    ν y″ = F_y = −ν ab y − ν (a+b) y′.

Damit ist μS″ = 2F_S. Schaltet man den Summenweg ganz aus, folgt wieder die affine Summe aus N953. Beide neuen Kräfte setzen bei t₂ ein und enden bei t₃. An diesen Kanten ändern sich die Arbeitskonten, die Geschwindigkeiten bleiben stetig. Ab t₂ bleibt die alte Feder geklemmt. Die Kraftangaben gelten für das Bewegungsgesetz unter diesen Idealisierungen.

## Ein gemeinsames Zeitfenster

Der Schieber läuft frei. Der Startfehler kürzt sich in der Dauer heraus. Aus den Markenfehlern, unabhängigen Verzögerungen und der gemeinsamen Schiebergeschwindigkeit folgen

    T₋ = 5ε/(1+η) − ℓ ≤ T = t₃−t₂ ≤ 9ε/(1−η) + ℓ = T₊,
    0,010033/(1+η) ≤ t₃ ≤ 0,010037/(1−η) + ℓ.

Die neue Stufe dauert zwischen 4,949950 und 9,050091 Millionsteln und endet vor 0,010037151. Die obere t₂-Grenze aus [N940](ruecklauf.json) liegt vor 0,010031. Der Schieber bleibt in seiner Führung. Für beide Anschlusszweige nehmen wir jeweils die grössere Schranke für B. R läuft bis t₂ frei. Für den Eintritt in jede Mode erhalten wir so

    |y₀| ≤ X = max |q| + ε + η max(t₂) < 6,063·10⁻⁶,
    |p₀| ≤ P = max |u| + η < 0,000032321,    p₀ = y′(t₂).

## Warum auch die enge Tempogrenze von R gilt

Mit τ seit t₂ und I(τ) = [exp(−aτ) − exp(−bτ)]/(b−a) gilt exakt

    y  = exp(−aτ) y₀ + I(τ) (a y₀ + p₀),
    y′ = exp(−bτ) p₀ − a I(τ) (b y₀ + p₀).

Die Darstellung I(τ) = ∫₀^τ exp[−a(τ−s)−bs] ds zeigt bei fester Zeit monotone Abnahme mit jeder Rate. Damit darf man beide **unteren** Raten a₋ und b₋ gleichzeitig einsetzen und erst dann den subtrahierten Exponentialterm im Zähler weglassen. Für alle Endzeiten genügt

    0 ≤ I(T) ≤ exp(−a₋ T₋)/(b₋−a₋).

Damit vermeiden wir den Verlust durch getrennte Extremierung von Zähler und Nenner. Die Exponentialwerte exp(−x) werden für x > 0 durch den Kehrwert der positiven Taylor-Summe von exp(x) bis Grad 80 nach oben begrenzt. Alle Operationen in der Schrankenrechnung verwenden rationale Zahlen.

| Endbetrag | Lage | Tempo |
|---|---:|---:|
| z | < 2,976·10⁻¹² | < 1,071234·10⁻⁵ |
| S | < 2,635·10⁻¹⁴ | < 1,213·10⁻⁷ |
| q und r einzeln | < 1,501·10⁻¹² | < 5,416770·10⁻⁶ |

Der letzte Schritt verwendet q = (S+z)/2 und r = (S−z)/2. Beide Relativimpulse sind betragsmässig kleiner als 2,709·10⁻¹⁶. Der alte Hub bleibt in beiden Anschlusszweigen bei |h| ≤ 10⁻⁶. Während der gesamten neuen Stufe gilt (y′² + ab y²)′ = −2(a+b)y′² ≤ 0. Deshalb bleiben |y| ≤ X + P/a₋ und |y′| ≤ b₊ X + P. Einsetzen in die beiden Kraftgesetze liefert |q|, |r| < 6,062950·10⁻⁶, Einzelkräfte an B und R < 0,017553 und |G| < 0,021524.

C läuft ab der früheren Freigabe kraftfrei. Sein Anfangszustand und die späteste dritte Marke sind unverändert. Damit gilt die [bisherige Hülle](modell.json) für alle 13 320 Zuordnungen bis t₃. Die Lage bleibt seit Abruf unter 3,269174·10⁻⁶ im Betrag. Aktive Geschwindigkeitsbeträge liegen zwischen 0,00946791 und 0,01021674 mit richtiger Orientierung, neutrale unter 0,00033245.

## Beide Kraftrichtungen auf der vorgegebenen Randbahn

Wähle 003120210/64 synchron direkt wie in [der früheren Gegenrechnung](probe949.json), R anfangs bei +ε mit v = +η, Schieber bei −ε mit Tempo 1+η, Markenfehler +ε,−ε und Verzögerungen ℓ,0 an Marke 2 und 3. Die frühere untere q₂-Grenze gilt bei geänderter R-Geschwindigkeit fort, da R bis t₂ abgetrennt ist. Die Zeiten und der untere Anfangswert S₀ gehören zur selben Präparation.

    t₂ = 0,010030/(1+η) + ℓ,   T = T₋,
    S₀ ≥ q₂,min + ε + η t₂ > 4,606340·10⁻⁶.

Direkt nach dem Schalten gilt G = −μ[ab S₀+(a+b)S′₀] < −0,004864. Setze d = 2·10⁻⁷. Da b₊ d = 1, gilt I(d) ≥ d exp(−1) > d/3. Aus der exakten Geschwindigkeit folgt für alle zugelassenen Summenraten

    S′(d) ≤ P − a₋ (d/3) (b₋ S₀ − P) < −6,485686.

Beim Eintritt ist |S′₀| ≤ P, beim Austritt |S′(T)| < 1,213·10⁻⁷. Integration von G = μS″ über die beiden Teilintervalle ergibt bereits für die vorzeichenbehafteten Integrale

    ∫[0,d] G dτ < −3,24282·10⁻¹⁰,
    ∫[d,T] G dτ > +3,24284·10⁻¹⁰.

Das positive Integral im zweiten Abschnitt erzwingt auch positive Kraft. Somit ist das Integral des Kraftbetrags für diesen konkreten Mechanismus auf der Randbahn grösser als 6,48566·10⁻¹⁰. Das ist eine konstruktionsspezifische Untergrenze. Sie ist vom notwendigen Aufwand beliebiger Alternativen und vom räumlichen Gesamtimpuls zu unterscheiden.
