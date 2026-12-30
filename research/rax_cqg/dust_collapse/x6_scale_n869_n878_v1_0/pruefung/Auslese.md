# N874–N875 · Was verrät ein einzelner Ablesezeitpunkt?

Nach [N873](N873.md) · [Rationale Nachrechnung](lesen.py) · [Schranken](lesen.json)

Diese Folgeprüfungen gelten für C mit einer Stufe. Die Impulsauslese ist eine zusätzliche Idee nach dem Beschluss. Sie verändert das N873-Kriterium nicht.

## N874 · Unbekannte Zeit innerhalb des Fensters

**Die W-Änderung allein reicht nicht.** Für alle drei Profile liegt die Änderung seit Start bei λ = 0,005 unter 0,000294 und bei λ = 0,010 über 0,001119. Die Endpunkte stammen aus den eingeschlossenen Schritten 20 und 40 in [schieber.json](schieber.json). Jede der stetigen Bahnen erreicht daher zum Beispiel 0,0005 im Fenster. Ist der Zeitpunkt unbekannt, kann selbst ein fehlerfreier Einzelwert zu beiden Klassen gehören. Dies betrifft die ursprüngliche Messgrösse ohne Zeitangabe. Es ist kein Ausschluss von Zeitreihen oder weiteren Messkanälen.

**Eine zweite lokale Messgrösse genügt unter einer Zusatzannahme.** Die Ausgangsuhr W hat Einheitsträgheit. Ist ihr momentaner Impuls p = y′ direkt zusammen mit der seit Start gemessenen Änderung Δy verfügbar, betrachte

    J = p²/2 − a₀ Δy,     a₀ = 23,283608.

a₀ ist die für alle Profile gleiche Nennbeschleunigung von W am Start. Weder eine Zeitangabe noch der Vergleichslauf wird in J eingesetzt. Die Vorschrift lautet Nein bei J > 0 und Ja bei J < 0, jeweils nur innerhalb der gesicherten Messbedingungen. Sie entscheidet die Frage nach mindestens einem gemeinsamen Elternort in C. Eine Unterscheidung von einem und zwei Elternorten ist nicht gefordert.

Setze σ = +1 bei Nein, −1 bei Ja. In der gemeinsamen Box aus [gegen.py](gegen.py) gilt 14 < y″ < 33, |uᵢ″| < 1,52 und 73 < −σ z″ < 215. Für f = y″ beträgt die absolute Zeilensumme der Ableitungen nach (y,u₁,u₂,u₃) höchstens D = 560. Es gilt 547 < −∂z f < B = 560. Die Ableitungsrechnung steht unten. Bei Nennstart aus Ruhe folgt für die Hilfszeit t

    σ y‴ ≥ (547·73 − 560·33)t = K t,    K = 21 451
    σ(y″ − a₀) ≥ K t²/2
    σ J′ = σ y′(y″ − a₀) ≥ 14 K t³/2.

Mit J(0) = 0 ergibt sich σ J ≥ 14 K t⁴/8. Schon am unteren Fensterrand sind das 2,346203125·10⁻⁵. Der Impuls macht den lokalen Bewegungszustand unterscheidbar, obwohl sich die Anzeigen überlappen.

Das ist eine rechnerische Alternative zur synchronisierten Referenz. Die Hilfszeit, die gemeinsame Präparation, die Speicherung der Startanzeige und die Gewähr, im Fenster zu lesen, bleiben Voraussetzungen. Die Konstruktion erzeugt keine Uhr, die selbständig den Ablesezeitpunkt auslöst. Eine Schätzung des Impulses aus zwei zeitversetzten Anzeigen würde wieder einen Zeitmassstab und eigene Fehlergrenzen erfordern. Ein reales Impulsmessgerät und seine Belastung der Bahn sind offen.

## N875 · Unabhängige Störungen am Start

Für jede der 17 beweglichen Koordinaten (neun X, Z, drei Ausgänge u, drei Schieber v und W) seien die anfänglichen Fehler unabhängig betragsmässig höchstens ε = 10⁻⁶ in der Lage und η = 10⁻⁵ in der Geschwindigkeit. Der Stamm bleibt unverändert. Die Gewichte folgen den gestörten Lagen nach derselben algebraischen Regel. Zusätzliche Gewichtsstörungen oder eine Restkopplung zwischen u und v sind hier nicht untersucht.

Die vollständige Spaltenrechnung in [gegen.py](gegen.py) verwendet kartesische Ortsintervalle. Gleiche Intervalle für verschiedene Koordinaten erzwingen keine gleichen Werte. Für die Ausgänge und Schieber wird dieselbe Box getrennt benutzt. Die Summen der Vorgängerreaktionen enthalten damit auch ungleiche Lagen aller beweglichen Orte. Wir verwenden nur die Kraft- und Gewichtshüllen dieser Rechnung für die 296 Eingaben. Der frühere Vergleich für identische Ausgänge wird durch den folgenden Vierkomponentenvergleich ersetzt.

| Koordinate | Radius | Beschleunigungsbetrag höchstens |
|---|---:|---:|
| X | 0,025 | 338 |
| Z | 0,015 | 215 |
| u | 0,0001 | 1,52 |
| v | 0,0001 | 0,913 |
| W | 0,002 | 33 |

Bei H = 0,010 und E = ε + ηH gilt in jeder Zeile E + H²·Beschleunigungsgrenze/2 < Radius. Das schliesst einen ersten Austritt aus und sichert weiterhin Ordnung, innere Gewichte, Schutz und Reaktionen unter 22 325. Die Schieberkraft wurde durch 1000 geteilt. Die übrigen Lastgrenzen der [Fachprüfung](Fachpruefung.md) gelten auf der ganzen Box. Mit l = 0,005 bleibt der richtig orientierte Z-Abstand selbst gegen den nominalen Start mindestens 73 l²/2 − E = 0,0009114.

### Ableitungen bei ungleichen Ausgängen

Schreibe hᵢ = y−uᵢ, g = y−z, F = Σhᵢ − 8g und m = 68,5 + Σhᵢ² − 8g². Die vier Kräfte sind f = −mF und m hᵢ. Auf der Box gilt |hᵢ| ≤ h = 0,0221, |g| ≤ G = 0,067, |F| < 0,61 und 68,5 − 8G² ≤ m < 69. Für die Ableitungen nach (y,u₁,u₂,u₃) sind die absoluten Zeilensummen begrenzt durch

    f       8·69 + 2·0,61² + 6h·0,61 < D
    m hᵢ    2·69 + (2·0,61 + 6h)h < D.

Die z-Ableitungen sind −8m − 16gF und 16g hᵢ. Ihr Betrag liegt unter B. Für f liegt der Betrag über 547 und die Ableitung ist negativ.

### Ursprünglicher Leser mit Referenz

Vergleiche die vier Lagen mit der nominellen Nullbahn bei konstantem z₀. Die Abweichung von Z zerfällt in Anfangsfehler samt linearer Drift vom Betrag höchstens E und den zweimal integrierten Beschleunigungsanteil mit festem Vorzeichen −σ. Sein Betrag liegt zwischen 73 t²/2 und 215 t²/2. Mit S(t) als grösstem Betrag der vier Lageabweichungen bis t ergeben die Ableitungsgrenzen und zweimalige Integration

    S(t) ≤ E + D t² S(t)/2 + B E t²/2 + B·215 t⁴/24 ≤ S₀ + S₄ t⁴
    ρ = D H²/2,   S₀ = E(1 + B H²/2)/(1−ρ),   S₄ = B·215/(24(1−ρ)).

Bei der gemessenen Änderung e gegenüber der Nullbahn entfällt der anfängliche W-Lagefehler direkt. Indirekt ist er in S enthalten. Die W-Zeile liefert über die ganze Zeitspanne l ≤ t ≤ H

    σ e ≥ (547·73/24 − D S₄ H²/30) l⁴ − η H − (B E + D S₀)H²/2
        > 8,70·10⁻⁷.

Nach dem vollständigen Fehlerbudget 1,8501·10⁻⁷ aus N872 verbleiben mehr als 6,85·10⁻⁷. Die Schwelle 2·10⁻⁷ wird sicher überschritten.

### Zusatzprobe am Impulsleser

Zerlege jede Geschwindigkeit in Startfehler und integrierte Beschleunigung. Der Anteil der integrierten Beschleunigungen in σ y‴ ist wie oben mindestens K t. Der Startfehler in y″ gegenüber a₀ ist höchstens (D+B)ε, der Beitrag der Anfangsgeschwindigkeiten zu y‴ höchstens (D+B)η. Mit R = (D+B)E und M = (D·33+B·215)H²/2 gilt somit

    σ(y″−a₀) ≥ K t²/2 − R,      |y″−a₀| ≤ R + M.

Der integrierte Anteil von y′ liegt zwischen 14t und 33t. Den Fehleranteil von y′ begrenzen wir separat mit η. Aus J′ = y′(y″−a₀) und |J(0)| ≤ η²/2 folgt

    σ J ≥ 14 K l⁴/8 − 33 R H²/2 − η H (R+M) − η²/2
        ≥ 2,073465805·10⁻⁵.

Für gleichzeitige Ablesung mit Impulsfehler höchstens 10⁻⁵ und Fehler der Änderung höchstens 10⁻⁷ sowie Rechenfehler höchstens 10⁻⁸ beträgt der zusätzliche Fehler höchstens (33H+η)·10⁻⁵ + 10⁻¹⁰/2 + a₀·10⁻⁷ + 10⁻⁸. Der gesicherte Abstand von null bleibt über 1,50·10⁻⁵. Alle Schranken gelten nur für die bezeichnete einstufige Schaltung.
