# N884 · Auslesen ohne Zeitstempel

Nach dem [Beschluss N883](N883.md) · 30. Dezember 2026 · [Rechnung](synchron.py) · [Daten](synchron.json)

**Ergebnis für die Nennpräparation.** W und Y können jeweils die Richtung aus einem örtlich gleichzeitig gemessenen Paar von Uhränderung und Impuls bestimmen. Weder der genaue Ablesezeitpunkt noch eine zeitgleich laufende zweite Anlage müssen mitgeteilt werden. Die Auslese setzt eine hinterlegte Nullkurve, eine bekannte Startanzeige und eine Messung innerhalb des Fensters voraus. Die Wahl des Fensters und die gemeinsame Präparation sind damit nicht erklärt.

## Feste Regel

Vor Auswertung dieser Anschlussfrage wurden die beiden lokalen Messgrössen, die aktive Nullkurve als einzige Vergleichsbahn, das volle Fenster [0,005, 0,010], die Fehler, die Richtungsauswertung und die maximale dyadische Tiefe 18 festgelegt. Das ist eine neue Ausleseprüfung nach N883. Die Mechanik und ihre Parameter bleiben unverändert. Die unabhängigen Fehler 10⁻⁷ und 10⁻⁵ werden je um eine Rechenreserve von 10⁻⁸ erweitert. So ergeben sich E = 1,1·10⁻⁷ für die Änderung und F = 1,001·10⁻⁵ für den Impuls.

Jeder Anschluss verwendet seine eigene Projektion der gemeinsamen aktiven Nullbahn für konstantes Z. Die Referenz besteht aus den [eingeschlossenen Taylorpolynomen mit Rest](Einschluss.md) der acht Fensterschritte. Ihr Zeitparameter ist eine interne Laufvariable bei der Suche. Der Leser kennt weder die Klasse noch das Profil oder die Vorgabe.

1. Zur Messung (x,p) suche alle Nullzellen, deren Intervall der Uhränderung sich mit [x−E,x+E] schneidet. Jede Nullzelle ist ein Teilintervall eines Schrittes nach 18 Halbierungen.
2. Schneidet ein zugehöriges Nullimpulsintervall [p−F,p+F], melde neutral. Andernfalls melde plus, falls der gemessene Impuls einschliesslich Fehler über allen passenden Impulsintervallen liegt, und minus im umgekehrten Fall. Widersprüchliche Richtungen ergeben keine Entscheidung.
3. Gibt es keine passende Zelle, entscheide nach der Uhränderung allein. Rechts oberhalb des um E erweiterten ersten Nullintervalls gilt plus, unterhalb gilt minus.

Die Funktion read durchsucht diese endliche Darstellung. Sie verwirft ganze Teilbäume bei unvereinbarer Uhränderung und kürzt die Suche ab, wenn alle Unterzellen dasselbe Ergebnis liefern. Rechnen mit ganzen Zahlen auf dem Gitter 10⁻⁵² ermöglicht exakte Vergleiche. Die Messfehlergrenzen beziehen sich auf das bereits digitalisierte Paar. Es wird kein dynamischer Messapparat modelliert.

## Warum jede Ablesezeit funktioniert

Die Nullbahn ist stetig. Die Zellen überdecken ihren gesamten Wertebereich. Bei einer Nullmessung ist die Zelle der wirklichen Zeit in beiden Koordinaten verträglich. Damit wird immer neutral gemeldet. Die Nullbahn ist durch die geschlossenen Ausgangsgleichungen für alle Unterbauten identisch.

Im Nichtnullversuch seien X,P die tatsächliche Änderung und der Impuls zur Zeit t, X₀,P₀ die Nullgrössen zur unabhängigen Zeit s. Für beide Richtungen d = +1 oder −1 wird auf jedem betrachteten Rechteck in (t,s) mindestens eine der folgenden Aussagen bewiesen.

    |X(t) − X₀(s)| > 2E
    d [P(t) − P₀(s)] > 2F

Die erste Aussage schliesst eine Zellzuordnung bereits über die Anzeige aus. Die zweite garantiert bei Zuordnung das verlangte Impulsvorzeichen. Begonnen wird mit allen 8 × 8 Schrittpaaren. Wo nötig werden beide Zeitintervalle halbiert und alle vier Teilrechtecke geprüft. Der Einschluss durch dieselbe Horner-Auswertung auf kleineren Intervallen kann nur enger werden. Somit gilt der Beweis auch für die feineren Zellen des Lesers. Die grösste benötigte Beweistiefe war drei.

Für d positiv liegt X(t) sogar über der oberen Grenze der ersten Nullzelle. Für d negativ liegt X(t) unter der unteren Grenze der letzten. Falls keine Zelle passt, muss die Anzeige wegen der lückenlosen Überdeckung auf der richtigen Aussenseite liegen. Es ist keine Monotonie des Impulses vorausgesetzt.

## Durchgeführte Prüfungen

Die Rechnung übernimmt die bewiesene Reduktion der 296 Eingaben aus N882 und berechnet die Bahnen erneut mit motor.solve. In A gilt die Gleichheit bei gleichem Z. In B interessiert hier die Richtung. Die beiden positiven Vorgaben werden beide positiv an Y gemeldet. Die Auslese verspricht keine Unterscheidung ihrer Amplituden. In C entscheiden die Vorzeichen über die ursprüngliche Elternfrage.

| Versuchsgruppe | W | Y | Kleinster gesicherter Impulsrest beider Anschlüsse nach 2F, über |
|---|:---:|:---:|---:|
| β = 0 | neutral | neutral | entfällt |
| β = −50 | + | − | 0,0000587 |
| β = 50 | − | + | 0,0001040 |
| β = 100 | − | + | 0,0007843 |
| C · 232 Nein | + | − | 0,0003539 |
| C · 48 Ja mit einem gemeinsamen Elternort | − | + | 0,0001564 |
| C · 16 Ja mit zwei gemeinsamen Elternorten | − | + | 0,0006659 |

Der Impulsrest gilt für die Rechtecke, deren Uhrintervalle nach Fehlererweiterung überlappen. Die Daten geben abgerundete Untergrenzen in 10⁻¹² an. Zusätzlich wurden 1 134 Aufrufe des Lesers an den neun Schrittgrenzen mit beiden Anschlüssen, sieben Bahnen und neun Fehlerkombinationen ausgeführt. Diese Beispiele prüfen die Implementation. Den Nachweis für alle Zeiten liefern die Intervallvergleiche.

## Reichweite

In C hängen die Bewegungsgleichungen nur vom Zustand ab. Der Wandler nimmt keine zeitabhängigen Befehle entgegen. Auch die Auswertung benötigt keine laufende äussere Zeitreferenz. In A und B ist die Z-Vorgabe ein äusserer Eingriff. Die 198 Stammhalter, die gemeinsame Vorbereitung, eine Auslösung im zulässigen Fenster, ein lokaler Impulszugang sowie Speicherung und Anwendung der Nullkurve bleiben Voraussetzungen. Eine selbsttätige Auswahl des Ablesemoments, ein rückwirkungsfreier Messvorgang oder die Autonomie des Gesamtaufbaus sind nicht nachgewiesen.
