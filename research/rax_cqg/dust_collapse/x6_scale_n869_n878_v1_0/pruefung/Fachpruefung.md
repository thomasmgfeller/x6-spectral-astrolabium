# N872 · Fachprüfung der Kraftwege und der gemeinsamen Referenz

30. Dezember 2026 · [Prüfplan](Pruefplan.md) · [Rationale Rechnung](referenz.py) · [Daten](referenz.json)

## Was die Trennung mechanisch kostet

An jedem der drei U verbleiben zwei unabhängige Koordinaten. Die lokale Spalte des Eingangs hängt mit allen ihren bisherigen Schichtargumenten von v ab, die Spalte von W von u. Die Differenz der reduzierten Potentiale V_U(v) − V_U(u) ist eine Möglichkeit, die Änderung zu schreiben. Sämtliche Vorgänger müssen dabei aus der geänderten Spalte ihre entsprechenden Gegenkräfte erhalten. Genau diese Rückwirkung auf Z, X und Stamm wäre bei einer blossen Streichung der U-Kraft ungesichert.

Ein Schieber ist ein eigener Freiheitsgrad. In Relativkoordinaten d = v − u lautet die kinetische Energie je Anschluss (u′² + 1000(u′ + d′)²)/2. Die Matrix hat führenden Eintrag 1001 und Determinante 1000. Sie ist positiv definit. Das gemischte Glied ist notwendig. Die Kraft am Schieber ist die tausendfache Beschleunigung. Die grosse endliche Masse begrenzt die Verschiebung auf dem Prüfintervall. Sie allein könnte die Gleichheit in A nicht begründen. Diese Gleichheit folgt aus der Trennung der Kraftwege.

Die Stammhalter bleiben als externe Randbedingung wirksam. In A und B kommt der Z-Antrieb hinzu. Weder u noch v wird an diese Halter angekoppelt, um einen festen Uhrwert zu erzwingen. In C wirken die Kräfte auf Z zurück. Für die Eingangsspalte gilt das operative Gewicht bei v. Die zusätzlich geprüfte Auswertung bei u prüft die frühere Gewichtsformel, erzeugt aber keine zweite eingehende Kraft.

**Grenze der Interpretation.** Das Signal erreicht W über den direkten Schichtterm mit Koeffizient −8 von Z. Zwischen v und u gibt es keinen eigenen Kraftpfad. Die drei Orte bestimmen die Schichtzahl, während die mechanische Kopplung eines jeden Orts aufgetrennt wurde. Das ist eine passive Entkopplung in einer explizit erweiterten Hilfsmechanik. Sie begründet weder eine Kette dreier aktiver Relais noch einen Stabilisierungsmechanismus aus der unveränderten Wirkung. Eine Rückkehr zum Anfangszustand oder dauerhafte Stabilität folgt aus dem Verbleib in einer endlichen Zeitröhre nicht.

## Zusatzlasten der Potentialdifferenz

Die gemeinsame Box in [gegen.py](gegen.py) schliesst u und v jeweils bis auf 0,0001 um T + 0,53 ein. Sie darf für beide getrennt ausgewertet werden. Die Schieberlast bleibt unter 913 und die Ausgangslast unter 1,514, wie die Werte in [gegen.json](gegen.json) in Einheiten von 10⁻¹⁰ zeigen. Dieselbe absolute Schranke 913 gilt für die aufgehobene Eingangskraft bei u, da beide Koordinaten in derselben Box liegen. Selbst die Summe der drei Beträge pro Anschluss bleibt unter 1828.

Für einen Vorgänger i lässt sich die Änderung der Belastung zusätzlich unabhängig vom nominalen Gesamtkrafttest begrenzen. In einer Eingangsspalte tragen die beiden direkten Stammzweige von Z je höchstens 9 + 16 + 2·8 zum Betragssummenwert der Koeffizienten bei. Die höchstens vier weiteren erreichten Zweige liefern je höchstens 16 + 8. Dazu kommen drei X mit je 9 und Z mit 1. Somit gilt Σ|c| ≤ 206. Alle aktiven Differenzen sind betragsmässig kleiner als 3, denn T liegt zwischen 2,67 und 2,68 und selbst die ältesten hier wirksamen Zweiguhren liegen über 1. Mit m = Lw, 0 < m < L < 529 folgt

    |m(v) − m(u)| ≤ 206·6·0,0002 = 0,2472
    Σ über drei U |ΔR_i| ≤ 3·16·(3·0,2472 + 529·0,0002) < 41.

Die Lastgrenze 25 000 ist auch unter dieser gesonderten Betrachtung gewahrt. Die maximalen Gesamtreaktionen der geänderten Mechanik und die Steuereingriffe werden getrennt an den tatsächlichen Spalten geprüft.

## Welche Information die Referenz benötigt

Bei gleichem vorgeschriebenem Z bilden W und die drei Ausgangsuhren ein geschlossenes System. Gemeinsame Anfangsdaten und Eindeutigkeit geben gleiche Ausgangsuhren und exakt gleiche W-Bahnen über alle Unterbauten. Ein Vergleich gerundeter Zahlen genügt dafür nicht. Bei konstantem Z bezeichnen y und r die Änderungen der W-Uhr und einer Ausgangsuhr seit Start. Es gilt mit verschwindenden Anfangsdaten für Änderungen und Geschwindigkeiten

    h = 0,02 + y − r,   g = 0,05 + y,   F = 3h − 8g
    m = 137/2 + 3h² − 8g²
    y″ = −mF,   r″ = mh.

Damit verschwinden T, alle Profildaten und die Schieberkoordinaten aus dem Referenzproblem. Die U-Uhren bewegen sich. Die ältere Referenz für festgehaltene U ist deshalb nicht die Referenz dieses Tests.

## Restschranke über das ganze Intervall

[referenz.py](referenz.py) berechnet für beide Komponenten P = Σᵢ₌₁³ pᵢ λ²ⁱ durch Koeffizientenvergleich. Für die rechte Seite G des Systems wird pᵢ durch den Koeffizienten von λ²ⁱ⁻² in G(P) geteilt durch 2i(2i−1) bestimmt. Nur der W-Anteil wird ausgelesen. An den beiden Fenstergrenzen ergibt er gerundet 0,00029125996934 und 0,00116762155229.

In der Maximumsnorm sei der Radius 1/500 für beide Änderungen. Dort gelten |h| ≤ 0,024, |g| ≤ 0,052, |F| < 1/2 und |m| < 69. Die Beschleunigungen liegen unter 69/2. Auf [0,H] mit H = 1/100 sind daher beide Änderungen vor einem möglichen ersten Austritt höchstens 69 H²/4 < 1/500. Damit ist ein Austritt ausgeschlossen. P bleibt per Betragssumme ebenfalls in dieser Box. Da ∇m = (2F, −6h) die Einsnorm kleiner als 2 besitzt und die Einsnormen von ∇F und ∇h gleich 8 und 2 sind, ist 553 eine Lipschitzkonstante für G in der Maximumsnorm.

Das Polynom G(P) − P″ = Σᵢ aᵢ λ²ⁱ wird bis zum letzten Term exakt ausmultipliziert. Die Koeffizienten bis einschliesslich i = 2 verschwinden. Sei D das Maximum der beiden Summen Σᵢ |aᵢ| H²ⁱ⁺² / ((2i+1)(2i+2)). Zweimalige Integration und die Lipschitzschranke geben für den maximalen Fehler E über Zeit und Komponenten

    E ≤ D + (553 H²/2) E
    E ≤ D / (1 − 0,02765) < 2,796·10⁻¹².

Das ist eine rationale Einschliessung des Restes samt Rückkopplung aus r. Zur Reproduktion liefert der Aufruf `python3 -IBS referenz.py` die genauen Brüche.

## Fehlerbudget der lokalen Entscheidung

Für den W-Anteil des Polynoms bleibt die Betragssumme seiner Ableitung bis 0,0100003 kleiner als 1/4. Der tatsächliche Messzeitpunkt muss im Fenster liegen. Für die Referenz genügt dann ein Zeitversatz von höchstens 3·10⁻⁷ in der Hilfszeit.

| Beitrag | Betrag höchstens |
|---|---:|
| Rest des Referenzpolynoms, aufgerundet | 1·10⁻¹¹ |
| Versatz der Zeitbasis | 7,5·10⁻⁸ |
| Rechnen und Subtrahieren | 1·10⁻⁸ |
| Ablesung der W-Änderung einschliesslich Start | 1·10⁻⁷ |
| Summe | 1,8501·10⁻⁷ |

Dies sind hinreichende Bedingungen an die externe Bereitstellung und die Messung. Für das fehlerfreie Signal mit Betrag über 4·10⁻⁷ bleibt die beobachtete Differenz auf der richtigen Seite der neutralen Zone von ±2·10⁻⁷. Der Nullversuch bleibt darin. Die Messung liefert eine binäre Aussage. Die Entwicklung von Z trägt die Information über den Unterbau.
