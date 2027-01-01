# SW154 · Welche Fehlerpfade bleiben trotz Schutz offen?

[Prüfplan](Pruefplan.md) · [Eigenständiges Programm](kritik154.py) · [Rechenwerte](kritik154.json) · [Vorarbeit zur exakten Rückkehr](../sw131_sw140_v1_0/SW134_Kritik.md)

Die Gegenrechnung prüft zwei Einwände. Erstens könnte die zusätzliche Kapazität einen Ladungswechsel so weit verzögern, dass W zwangsläufig anspricht. Zweitens könnte der passive Serienwiderstand selbst bei defektem Ausgangstreiber die Dauer erzwingen, solange der Strom durch ihn fliesst. Wir untersuchen beide Fälle mit intakten Schutzteilen.

## Vier gleich belastete Paare

Die Bezugskontrolle ist in jedem Fall die [isolierte Vollserie mit 5 ns](../sw131_sw140_v1_0/SW134.md). Betrachte den ersten START an Adresse 23 (intakt b = 0) oder 26 (intakt b = 1) in getrennten Läufen. Die ankommenden P-Anforderungen liegen bei 3750 und 6750 ps ab ID-Beginn. Wähle J bei +16 ps relativ zu P, die Zellzeiten nominal, gültige Referenzen und keine Drift. Die regulären D-Querungen bleiben bei rund 5191 und 8188 ps. V, L, F tragen je 2,5 fF, J 15 fF und die Zelle 7,5 fF.

Wähle je Kandidat den **Gesamtwert** R = 25 Ω und C_D = 40/ln 2 fF, also τ = 1/ln 2 ps mit kompensierter Halbwertszeit 1 ps. Bei Bestückung gelten für diese Gegenrechnung Rₛ = 0,15 Ω, Cₛ = 0,75 fF und W mit 0,175 fF. Die Serienrechnung mit 0,20 fF an W nutzt einen zweiten Arbeitspunkt mit gleicher Gesamtlast. Wähle den übrigen Ausgangswiderstand R − Rₛ und die Altlast C_D − 30 fF − Zusatzkapazität. Ohne das jeweilige Teil entfällt sein Abzug. Innerhalb jedes Paars bleiben sämtliche Bauteile gleich. Die Wahl **zwischen** Varianten ist erlaubt, weil jede für alle ihre zulässigen Bauteilwerte bestehen müsste. Gegenüber SW131 mit jeweils derselben Altlast und demselben Treiber beträgt der zusätzliche Halbsprung gerundet

| Schutz | Treiber Ω | Altlast fF | Zusatzverzögerung ps |
|---|---:|---:|---:|
| Rₛ | 24,85 | 27,707802 | 0,006000 |
| Cₛ | 25 | 26,957802 | 0,012997 |
| W | 25 | 27,532802 | 0,003033 |
| RCW | 24,85 | 26,782802 | 0,021933 |

Der äussere Anschluss bleibt isoliert. Die isolierten Pflichtimpulse sind durch mindestens 47 ns Ruhe getrennt. Bei den regulären Treiberdauern über 2900 ps ist die Restkorrektur zur Halbwertszeit für τ ≤ 1/ln 2 ps kleiner als 2⁻²⁸⁰⁰ ps, auch bei Wiederholung aus einem beliebigen Startpegel vor der Ruhephase. Die kleinen Zuschläge genügen für diese Kontrolllage. Die Rechnung garantiert keine Obergrenze für beliebige Pulsfolgen.

## 1 · Innerer Strompfad hinter dem Serienwiderstand

Zeit s in ps relativ zur tatsächlichen P-Anforderung. Im Bereich |s| ≤ 20 gilt für den gesunden Abstand y₀ = |v₀−b| vom Plateau y₀ ≤ 2⁻¹³⁸⁰. Verwende den tatsächlichen Verlauf v₀ einschliesslich des kleinen Spannungsrests. Für 0 < d ≤ 0,10 ps sei

    g(s) = (3/4) [1−(s/d)²]³   bei |s| ≤ d, sonst 0
    v₁(s) = v₀(s) + (1−2b) g(s).

Am Rand verschwinden g, g′ und g″. Die Spannung bleibt im zulässigen Bereich und bei s = 0 wechselt das Bit strikt. Unmittelbar ausserhalb der Stütze stimmen beide Spannungen wieder exakt überein. Die Fläche nach Division durch den Logikhub U beträgt 24d/35 ps. Die Spitze von |g′| liegt bei |s| = d/√5 und beträgt 72/(25√5 d) je ps.

Mit t in Sekunden erfüllt ein innerer Fehlerstrom im C-Zweig am D-Eingang genau die Differenz der beiden Knotengleichungen

    i(t) = (1−2b) U (C_D dg/dt + g/R).

Rₛ bleibt im Widerstand R enthalten. Der Strom durch den Widerstand ist nur ein Teil des Knotenstroms. Die Ladung des **gesamten** Kondensators ändert sich von Beginn bis zur Spitze gegenüber dem intakten Verlauf um 3 C_D U / 4 im Betrag, rund 43,28 fC je Volt. Diese Ladung wird wieder abgebaut. Der gesamte Puls hat daher keine verbleibende Differenz der Kondensatorladungen. Der resistive Anteil benötigt zusätzlich Strom. Für d = 0,10 ps reicht eine obere Schranke des Betrags von 0,774 A je Volt. Ohne gemeinsame Stromgrenze kann die notwendige Ladung in beliebig kurzer Zeit fliessen. Bei noch kleineren d wächst der Spitzenbedarf.

Das ist eine zulässige interne Wirkung des beliebig defekten C-Zweigs nach SW151. Es ist keine behauptete einsatzfähige Stromquelle und kein Nachweis, dass ein bestimmter Chip solche Stromstärken und Zeitverläufe erzeugt. Der mathematische Fehlerterm erfordert weder eine Änderung der intakten fremden Versorgung noch einen eigenen Defekt von Rₛ, Cₛ oder W.

### Beide Ausgaben von W

Jedes W-Mittel ist um höchstens

    2⁻¹³⁸⁰ + (24/35) · 0,10 / 0,4 = 2⁻¹³⁸⁰ + 6/35 < 0,20

vom gesunden Plateau entfernt. Das gilt für jede relative Fensterlage, da W nur Werte von −12,6 bis +12 ps benötigt. Der Abstand vom Gegenplateau ist stets grösser als 0,25. Die beiden Zeitmesser erhalten somit vor Sättigung genau 0 und 16 ps oder deren Vertauschung. W gibt für b = 0 das Flagpaar (0,1) und für b = 1 das Paar (1,0) aus, jeweils genauso wie im gesunden Lauf. Kein Schwellen- oder Dauergrenzfall entscheidet.

V bleibt mit 0,02 + (12/175)/8 plus Rest unter 0,25, L und M mit 0,01 + (12/175)/32 plus Rest unter 1/16. Die neue logische Exkursion dauert höchstens 0,20 ps. Sie erreicht weder das Mindestalter 2 ps von F noch die 40-ps-Bestätigung von J. Der Pegel bei +16 ps ist unverändert.

### W-Gegenkontrolle mit getrennten Anläufen

W kann tatsächlich zusätzliche Information liefern. Bei d = 1/8 ps, a = 0,4 ps ist das Mittel mindestens 3/14 für eine Dauer von 0,15 ps in Richtung Gegenpegel. θ = 0,20 und Dauergrenze 0,10 ps lösen aus. Bei θ = 0,25 bleibt dieses Mittel unterhalb der Schwelle.

Eine zweite Kontrolle prüft ausdrücklich das **Aufsummieren**. Wähle d = 0,14 ps, a = 0,4 ps, θ = 0,2395 und Dauergrenze 0,20 ps. Das Mittel fällt mit wachsendem Abstand des Aperturzentrums vom Pulszentrum monoton, weil g gerade ist und für positive s fällt. Bei 0,06 ps Abstand ist es 0,24, bei 0,095 ps weniger als 0,239, jeweils bis auf den vernachlässigbaren Rest. Ein einzelner Anlauf überschreitet die Schwelle länger als 0,12 und kürzer als 0,19 ps. Zwei solche Anläufe bei −1 und 0 ps haben disjunkte Mittelwertspuren. Sie liefern gemeinsam mehr als 0,24 ps und damit ein Veto, auch wenn jeder für sich frei bleibt.

## 2 · Zusatzprüfung für Rₛ und RCW ohne Einspeisung am D-Knoten

Für diesen separaten Modellfall halte die Treiberspannung sogar auf die beiden Schienen beschränkt. Der C-Fehler überbrückt zeitweise den internen Treiberwiderstand **vor** dem intakten Rₛ. Orientiere die Spannung wieder als Abstand y vom Plateau b. Jetzt ist τₛ = Rₛ C_D und q = τₛ ln 4 = 0,012 ps. Schalte von −q bis 0 zur Gegenschiene, von 0 bis 4q zurück zur normalen Schiene, beides durch Rₛ allein. Anschliessend ist der Ausgangswiderstand wieder regulär.

    y₁(0) = 3/4 + y₀(−q)/4
    y₁(4q) = y₁(0)/256.

Der kurze Gegenpegel kippt das Bit. Über [−20,+20] ps liegt die Fläche unter y₁ bei höchstens 40·2⁻¹³⁸⁰ + 5q + τ/256 < 0,066 ps. Damit greifen die obigen Meldergrenzen erneut. Die Spannung kann am Ende von 4q noch einen kleinen Rest tragen. Auch dieser Fall erfordert exakte Gleichheit der später zugänglichen Zeiten.

Setze X = 2^s bei s in ps, y₀ = ρ/X bis zum nächsten regulären Treiberwechsel bei X = K. Hier ρ ≤ 2⁻¹⁴⁰⁰, K ≥ 2¹⁴⁰⁰. Nach Rückkehr des regulären Widerstands ist y₁ = c/X mit c = y₁(4q)·2^(4q). Es gilt ρ < c < 1/128. Der gesunde Verlauf ist nach K gleich 1−(K−ρ)/X. Verschiebe im gestörten C den nächsten internen Treiberwechsel auf Z = K + c − ρ. Dann gilt

    K < Z < 2(K−ρ),    c/Z = 1−(K−ρ)/Z.

Beide Spannungen stimmen vor der nächsten regulären Halbwertsquerung wieder exakt überein und folgen ab Z derselben Gleichung. An der dazwischenliegenden nächsten Probe mit s = 1000 ps ist der Rest für alle Fenster kleiner als 2⁻⁹⁸⁰. Wie in SW134 ist die Verschiebung eine Existenzwahl für eine interne Zeit. Der mögliche Strom von bis zu 6,67 A je Volt, die schnellen Schaltwechsel und die präzise Zeitwahl sind keine technischen Messergebnisse. Schon Fall 1 genügt unabhängig von dieser Zusatzprüfung.

## Vom Knoten bis zur Entscheidung

Im gestörten Lauf setzt C nach echtem Reset 00 die Schiene für b und lässt Q unverändert. Das ist nach dem Vertrag eine weitere Wirkung desselben Zweigfehlers. Eine Fälschung durch einen gleichzeitig defekten Beobachter wäre unzulässig und wird nicht verwendet. Die Schienen wechseln wie in [SW113](../sw111_sw120_v1_0/zelle113.py) bei +105 und +565 ps. E bestätigt bei −170, +125, +275, +425 und +585 ps. Alle Meldertermine −100, +200, +350 und +600 ps bleiben gleich. W benötigt mit 64 ps Verzögerung den letzten Wert bei höchstens +76 ps vor der frühesten Meldung +190 ps. In der nominellen Folge bleiben nach spätester Löschung +610 ps und 150 ps Erholung noch 130 ps bis zur frühesten nächsten Leerprüfung. Gleichheit ist auch mit exakten Uhren möglich.

Alle weiteren Proben, Alarme, Abzüge, Rücklesungen und Bindungen ergeben die gleiche Beobachtung. Der Leser müsste die intakte Pflichtserie freigeben und die gestörte mit genau denselben Daten sperren. Die hier unveränderte elektrische Zuordnung und die gleiche SW16-Wertung der 36 000 IDs ersetzen den fehlenden Nachweis der Bitrichtigkeit nicht. Dieser Schluss gilt für die vier spezifizierten Varianten unter dem bisherigen Vertrag. Der vollständige Serienlauf ist vom lokalen Gegenprogramm getrennt.

## Wiederholung

Das eigenständige Programm prüft vier Lastpunkte, die Polynomfläche mit rationaler Siebenpunktquadratur, beide Flags, die Mehrfachkontrolle und 16 rationale Randprüfungen der zweiten Wiedervereinigung. Die analytischen Grenzen gelten über das geprüfte Raster hinaus.

```sh
python3 -IBS kritik154.py | cmp - kritik154.json
```
