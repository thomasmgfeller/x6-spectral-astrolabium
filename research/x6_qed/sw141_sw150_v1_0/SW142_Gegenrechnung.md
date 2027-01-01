# SW142 · Wann schützt die Last eine Mindestfläche?

[Prüfplan](Pruefplan.md) · [Eigenständiges Programm](gegenrechnung142.py) · [Zahlen](gegenrechnung142.json)

Unabhängige Gegenrechnung ohne Import der Studienprogramme. Zeit in ps, Spannung in Einheiten des Logikhubs. Eine Fläche von 1 bedeutet bei 1 V Hub 1 V·ps. Die Rechnungen betreffen D vor der Schienenwahl. Den Vergleich der zugehörigen vollständigen Daten übernimmt SW144.

## 1 · Stärkster Einwand aus dem Einpol

[SW132](../sw131_sw140_v1_0/SW132.md) gibt τ = RC/1000 in ps für Ω und fF. Alle 128 Ecken liefern 0,42 bis 4,17 ps, die drei Abgriffe verlängern die isolierte Halbwertszeit um höchstens 0,187150 ps. Die Zeitkonstante schützt tatsächlich eine Fläche, **wenn** das gesunde Referenzsignal ein dauerhaft eingeschwungenes Plateau ist und der gestörte Zweig ausschliesslich über denselben Widerstand mit Treiberspannung in [0,1] wirkt.

Orientiere y als Abstand von diesem Plateau, also v oder 1−v. Setze die Anforderung auf s = 0. Es gilt τ y′ = u−y mit 0 ≤ u ≤ 1. Aus y(0) ≥ 1/2 folgt durch Fortschreibung nach vorn und Rückrechnung nach hinten

    y(s) ≥ max(0, 1 − exp(−s/τ)/2)     für s ≤ 0,
    y(s) ≥ exp(−s/τ)/2                  für s ≥ 0.

Tatsächlich ist die schnellste Aufladung diejenige bei u = 1 und die schnellste Rückkehr diejenige bei u = 0. Die Integrale über beide Halbachsen betragen für diese unteren Hüllen τ(ln 2 − 1/2) und τ/2. Folglich gilt A ≥ τ ln 2 auch bei beliebig vielen Treiberwechseln im Teilmodell. Der Wert ist scharf. Bei einem isolierten Rechteck, dessen **logische** Dauer am geladenen D gleich w > 0 ist, liegt die Fläche einschliesslich Ausklang bei der **Treiberdauer** τ ln(1 + exp(w/τ)). Denn Integration der Differentialgleichung über die gesamte Zeit beseitigt den Zustandsbeitrag. Die Grenze für w gegen null ist τ ln 2. Beim Arbeitspunkt aus [SW134](../sw131_sw140_v1_0/SW134_Kritik.md) mit 25 Ω und 40/ln 2 fF ist das 1 ps, bei w = 0,5 bereits 1,271553 ps. Ein endliches Messfenster kann den Ausklang abschneiden.

Eine schwächere bedingte Schranke erfasst endliche Verläufe. Beträgt der intakte Abstand zur Schwelle bei jeder relevanten Probe mindestens m > 0 und ist die Differenz beider Spannungen gleichmässig K-Lipschitz, so ist |Δv(s)| ≥ max(0,m−K|s|). Die gesamte Fläche beträgt mindestens m²/K. Ein gemeinsamer Einpol mit gesperrten Nebenpfaden und beschränkten Treiberspannungen liefert beispielsweise K = 2/τ. Ohne feste Spannungsmarge oder ohne gemeinsame Steigungsgrenze ist diese Folgerung nicht verfügbar.

## 2 · Eine reguläre Flanke kann beliebig nahe kommen

Ein Gegenbeispiel zur allgemeinen Flächenthese innerhalb des engeren Einpolmodells verwendet eine einzige 3-ns-Anregung aus Ruhe. [SW61](../sw61_sw70_v1_0/Pruefplan.md) erlaubt kontinuierliche START-Lagen. Wähle 250 mV und den kompensierten Arbeitspunkt aus Abschnitt 1. Die Anschlussquerungen nach Beginn liegen gemäss [SW92](../sw91_sw100_v1_0/SW92.md) bei rund 191,102449 und 3187,953298. Die resultierende C-Treiberdauer sei S, die Differenz dieser Zeiten. Ein Abzug von 1 ps an beiden Treiberflanken kompensiert den Anstieg. Die Halbwertsverzögerung nach dem Ende ist exakt τ ln(2(1−exp(−S/τ))).

Für jedes h = 2⁻ⁿ ps mit n ≥ 1 verschiebe den gemeinsamen Pulsbeginn beider Läufe so, dass D intakt bei t−h quert. Für den Anstieg wähle t = 4750, für den Abfall t = 7750 nach ID-Beginn. Die Pulsanfänge tendieren zu 4558,897551 bzw. 4562,046702. Der START bleibt im zulässigen Intervall. Alle übrigen Leitungen und Anforderungen können unverändert bleiben. Im gestörten C verzögere nur die betreffende interne Treiberflanke um 2h. Der Anstieg verschiebt sich genau um 2h. Der verzögerte Abfall erfolgt wegen der höheren Vorladung mindestens 2h später. In beiden Fällen sind die D-Bits bei t strikt verschieden.

Die Differenz beider Treiberverläufe ist ein Rechteck von Betrag 1 und Breite 2h. Die lineare Einpolantwort darauf hat nur ein Vorzeichen. Mit dem ganzen Ausklang folgt **A = 2h → 0**. Die ungestörte äussere Anregung ist innerhalb jedes Paars dieselbe. Der Leser darf hier wegen der nahen Flanke sperren. Dieser Teil widerlegt keine Trennung von zwingend nutzbaren Kontrollen.

## 3 · Festes Pflichtplateau, beliebiger Fehler in C

Jetzt bleibe bei der intakten 5-ns-Vollserie aus SW134. Verwende jeweils nur den ersten START an Adresse 23 (b = 0) oder 26 (b = 1). Im Abstand von höchstens 20 ps um die Probe weicht der intakte Verlauf um weniger als 2⁻¹³⁰⁰ vom Plateau b ab. Die vorherige und nächste relevante reguläre Flanke sind dort weit entfernt. Addiere zum tatsächlich intakten Verlauf, ohne ihn auf ein ideales Plateau zu runden,

    Δv(s) = (1−2b) · (3/4) · (1−s²/h²)²    bei |s| ≤ h,
    Δv(s) = 0                               sonst.

Hier ist s die Zeit relativ zur ankommenden Anforderung, h wie oben. Beide Verläufe bleiben in [0,1]. Das D-Bit kippt bei s = 0 mit strikter Schwellenüberschreitung. Die Spannung und ihre Ableitung stimmen an beiden Nähten mit dem intakten Verlauf überein. Damit bleibt insbesondere der gesamte Ausklang identisch. Integration des Polynoms gibt **A = 4h/5 → 0** auch auf dieser festen Pflichtserie. Die Absolutfläche jedes einzelnen Paars ist positiv.

Das Gleichungsmodell gestattet die Störung bei unveränderter Eingangslast. Ein interner Zusatzstrom im defekten C erfüllt pro Volt Hub in SI-Einheiten

    i/U_Hub = C · dΔv/dt + Δv/R.

Die Betragssteigung ist höchstens 2/(√3 h) je ps. Jeder Einzelstrom ist endlich und endet stetig bei der Wiedervereinigung. Bei 25 Ω, 57,708 fF und h = 0,5 ps reicht rechnerisch eine Schranke von rund 0,164 A je Volt. Die erforderlichen Spitzen wachsen ohne gemeinsame Grenze. Der Fehler greift am belasteten Knoten selbst an, ohne den Anschluss oder einen unabhängigen Melder zu ersetzen. Ein auf [0,1] begrenzter Treiber ausschliesslich hinter dem Serienwiderstand wäre ein anderer Vertrag. Diese Konstruktion beschreibt eine zulässige Störung im abstrakten Modell, keine nachgewiesene technische Quelle für beliebige Ströme, Frequenzen oder Zeitpräzision.

Die Gegenphase bleibt kürzer als 2 ps, die zusätzlichen Abweichungen der 8- und 32-ps-Mittel bleiben bei höchstens 0,05 und 0,0125. Auch mit den SW131-Fehlern 0,02 bzw. 0,01 werden keine Codegrenzen erreicht. J kann bei +16 ps unverändert lesen. Die 40-ps-Bestätigung bleibt aus. Der C-Zweig darf weiterhin die Schiene für b setzen. Die Zeit der regulären Folgeflanken bleibt exakt unverändert. Dies erlaubt den Vergleich mit einer zulassungspflichtigen Aufnahme, der in Abschnitt 2 fehlte.

## Rechenkontrolle

Das Programm prüft die reguläre Flanke in zwölf Fällen mit 115 Dezimalstellen, ermittelt sechs Treiberdauern zusätzlich durch Halbierung und integriert die kompakte Polynomfolge für beide Vorzeichen mit rationaler Fünfpunktquadratur nach Boole. Die gespeicherten Dezimalzahlen sind gekürzt. Die analytischen Aussagen gelten unabhängig von der Rasterdichte.

```sh
python3 -IBS gegenrechnung142.py | cmp - gegenrechnung142.json
```
