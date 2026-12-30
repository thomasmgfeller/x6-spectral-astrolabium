# N879 und N881 · Zwei unabhängige Referenzprüfungen

[Rechnung](referenz.py) · [Rationale Daten](referenz.json) · [Wandlergleichungen](Algebra.md)

## N879 · Alte Messgrenze aus den archivierten Intervallen

Wir verwenden die nach aussen gerundeten Grenzen der [passiven Zwei-Stufen-Rechnung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6e0e5fc33d18b0de7972dc02b4963f3b52ce6bbe/research/rax_cqg/dust_collapse/x6_scale_n869_n878_v1_0/pruefung/Stufe.md) für Versuch C. Die Kopie [stufe.json](stufe.json) wird mit SHA-256 geprüft. Diese Gegenprobe verwendet die früheren Kraft- und Zeitschranken, keine Lösung des neuen Wandlers.

Mit H = 0,010 und τ = t/H seien B und C die jeweils grössten Beträge der veröffentlichten W- und Y-Grenzen eines Profils. Das N876-Argument gibt ab Start

    |δw| ≤ B τ⁴,    max(|δy|,|δr|) ≤ C τ⁶.

Diese Form nutzt ausdrücklich die zeitabhängigen Majoranten der damaligen Herleitung. Eine blosse Intervallschranke für das Gesamtfenster dürfte man nicht auf diese Weise skalieren. Die letzte Kraftzeile hat Ableitungsbetrag nach W unter 560 und Zeilensumme nach (y,r) unter 4500. Für den Impuls p = y′ folgt daher durch einmalige Integration

    |δp| ≤ H (560 B τ⁵/5 + 4500 C τ⁷/7).

Bei τ = 1/2 ergeben sich für alle drei Profile |δy| ≤ 2,45·10⁻⁹ und |δp| ≤ 2,29·10⁻⁶. Die Nullbahn ist diejenige mit konstantem Z und beweglichem W. Ihr Anzeigepaar liegt für jedes Profil im Rechteck der gleichzeitig zulässigen Messwerte. Ein Paar aus je einer Ja- und einer Nein-Eingabe kann somit bei zulässigen, unabhängigen Fehlern von 10⁻⁷ und 10⁻⁵ exakt dasselbe Paar liefern. Das widerlegt die durchgehende robuste Entscheidung durch einen einzelnen Abgriff beider Grössen an Y im bisherigen passiven Aufbau.

## N881 · Referenz der aktiven Schaltung

Die neue Referenz hat Z = T + 0,50 konstant. Die vollständige aktive Schaltung läuft dabei mit. Der Leser kann an W und Y jeweils die eigene Anzeigeänderung mit dem entsprechenden Wert aus derselben Referenz vergleichen. Statt eines erneuten Modellversuchs genügt ein Polynom pro Uhr. Vorausgesetzt sind ein gemeinsamer Start, Kenntnis der Startanzeige und eine externe Zeitangabe zur Auslese. Kein Wert des Polynoms wird in die Kraftgleichungen eingespeist.

### Rationale Konstruktion und Residuum

Die Zeitkoordinate τ ist auf [0,1] normiert. Der Zustand x besteht aus den Verschiebungen von w,u,s,r,y, ihren Geschwindigkeiten in Hilfszeit, c und Ω. Der Wärmeinhalt und die beiden zyklischen Koordinaten wirken nicht zurück. Der Start ist null bis auf Ω = 10. Das Feld F der Gleichung dx/dτ = F(x) ist die rechte Seite aus [Algebra.md](Algebra.md) mal H. Die Rechnung bildet ein Polynom P vom Grad 24.

    P₀ = x(0)
    (i+1)Pᵢ₊₁ = Koeffizient von τⁱ in F(P₀ + … + Pᵢ τⁱ),    0 ≤ i < 24.

Die Ausgabe unter reference enthält die rationalen Koeffizienten der Verschiebungen in aufsteigenden Potenzen von τ. Die folgenden Abschätzungen erfolgen ohne Gleitkommaarithmetik. Insbesondere überprüft das Programm das **vollständige** Residuum P′−F(P), einschliesslich aller Produktterme höheren Grades.

Wir benutzen die Maximumsnorm nach Multiplikation mit den Zeilenfaktoren

    (100,100,100,100,10, 1,1,1,1,1/10, 1,1).

Darin liegt das Residuum unter 3,27·10⁻¹⁶. Dafür genügt je Zeile die skalierte Summe der Beträge ihrer Koeffizienten. Wir wählen die folgenden Radien um den Start.

    (0,001 / 0,007 / 0,0001 / 0,0003 / 0,003)
    (0,10 / 2 / 1 / 1 / 0,99)
    (0,01 / 1).

### Lipschitzschranke

Auf dem Quader gelten |a| < 0,2, |b| ≤ 1 und |Ω| < 12 für die in Algebra.md definierten Argumente. Die Abstände in den drei Spalten haben Beträge unter 0,1 und die Schichtzahlen ergeben Koeffizientenbetragssummen von höchstens 28. Es gelten 0 < m < 69, |Fⱼ| < 2 und die absoluten Ableitungszeilensummen der m unter 12. Die grösste mögliche Summe nach den fünf Positionen genügt der Ortsgrenze 4500 aus N876. Im Einzelnen kosten die Ableitungen von m mal einem Abstand höchstens 2·69 + 12·0,1, diejenigen von m Fⱼ höchstens 2·69 mal die Koeffizientenbetragssumme plus 12·2. Bei W sind die zusätzlichen Terme mit 3 und 8 eingeschlossen.

Für einen Abstand eins in der skalierten Norm ist die grösste rohe Positionsdifferenz 1/10, die grösste Änderung von a ist 2 und diejenige von b ist 11. Damit ergeben sich für die skalierten Zeilensummen des normierten Feldes die Obergrenzen

    Positionen       1
    w′,u′,s′,r′      H (4500/10 + 2)
    y′               H (4500/10 + 160·(24+0,2))/10
    c                H (2 + 160·(24+0,2))/1000
    Ω                H ·160·(2 + 11·0,2).

Alle Zeilen bleiben unter 7. Das Integralargument von Gronwall liefert bis zu einem möglichen ersten Austritt für den normierten Fehler höchstens 3⁷ mal die Residuumsgrenze, also unter 7,15·10⁻¹³. Wir verwenden exp(7) < 3⁷. Der Abstand jedes Polynoms zur zugehörigen Boxgrenze ist grösser als der auf seine Komponente zurückgerechnete Fehler. Damit ist ein erster Austritt ausgeschlossen. Die analytische Referenz existiert eindeutig bis zum Fensterende.

### Polynombereich und Messfehler

Auf dem Intervall [0,U] ist der Betrag eines Polynoms vom Grad n durch das Maximum der Beträge seiner Bernstein-Koeffizienten begrenzt. Für Potenzkoeffizienten pⱼ sind dies

    bᵢ = Σ für 0 ≤ j ≤ i von pⱼ Uʲ binom(i,j)/binom(n,j).

Die Rechnung verwendet U = 1 für die Zustände und U = 1 + 3·10⁻⁷/H für die Ableitungen der beiden Anzeigepolynome. Die Ableitung in Hilfszeit erhält den Faktor 1/H. Der tatsächliche Abgriff muss im Fenster liegen. Nur die eingesetzte Zeit des Auslesepolynoms darf um höchstens 3·10⁻⁷ abweichen. Die nachstehenden Summen enthalten Näherungsfehler, Zeitversatz mal Ableitung, 10⁻⁷ absoluten Anzeigefehler der Änderung und 10⁻⁸ Rechenfehler.

| Anzeige | Betrag der Polynomgeschwindigkeit unter | Gesamtfehler unter |
|---|---:|---:|
| W | 0,01607 | 1,149·10⁻⁷ |
| Y | 0,09068 | 1,373·10⁻⁷ |

Beide Grenzen liegen unter 2·10⁻⁷. Diese Aussage betrifft die Referenz für die Uhränderung. Für die mechanische Geschwindigkeitskopplung wird keine gemessene oder referenzbereinigte Geschwindigkeit verlangt.
