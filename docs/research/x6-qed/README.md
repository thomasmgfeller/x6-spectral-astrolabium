# X6-QED C0.1 · Anschluss an den photonischen Zwei-Qubit-Versuchsaufbau

**Status des Nachtrags** Entwurf zur Algorithmusspezifikation v0.2 vom 3. November 2026. Vorschlag vom 4. November 2026 für C0.1. Implementierungsziel C0.2. CAL und C0-VALIDATION stehen auf HOLD. Der Nachtrag setzt die vollständige Spezifikation einschließlich ihrer Originalformeln voraus.

**Geprüfte GitHub-Basis** `thomasmgfeller/x6-spectral-astrolabium` auf `main`, Commit `8f55867de35233b760594fdf6468b729f5706833`. Der [photonische Zwei-Qubit-Versuchsaufbau](../../../experiments/photonic-two-qubit/README.md) verlinkt diesen Nachtrag unter „Einstieg und Unterlagen“.

## Aktive Haltezelle H211 · SW211–SW220 · 1. Januar 2027

Der Schalter trennt den Treiber korrekt ab. Trotzdem kann eine lokale Quelle auf der Speicherseite den Pegel genau beim Eintreffen der Anforderung P verändern. In der Zelle H211 bleibt dieser Fehler im Modell unbemerkt. SW215 STOP · SW220 HOLD.

[Was garantiert ein offener Schalter?](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw211_sw220_v1_0/index.html#de) · [Studie, Quellen und Gegenrechnungen](../../../research/x6_qed/sw211_sw220_v1_0/README.md)

## Speicherzelle Z201 · SW201–SW210 · 1. Januar 2027

Die lokale Messung schliesst im Modell rund 24,95 fs zu spät. Erlaubt sind 20 fs. Die Zeitreplik übersieht die Verletzung bei korrekten Bits. SW205 stoppt Z201. In einem getrennten Versuch passieren vier von 16 gezielten Modellstörungen mit falschem Bit. SW210 hält die experimentelle Vorbereitung zurück.

[Kann die Zelle ihre Messzeit garantieren?](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw201_sw210_v1_0/index.html#de) · [Nachweise und Prüfpaket](../../../research/x6_qed/sw201_sw210_v1_0/README.md)

## Momentanpegel am Speichereingang SW191–SW200 · 1. Januar 2027

Ein kurzer Puls kann das Eingangsbit im Abtastmoment umkehren. Kann der Leser mit zusätzlichen gefilterten Messwerten jeden solchen Puls fristgerecht erkennen und zugleich alle vorgeschriebenen intakten Serien auswerten? SW195 beweist für die Klasse F, dass eine falsche Übernahme unentdeckt bleiben kann. Der separate Entwurf G200 liefert eine bedingte Pegelgrenze. Die experimentelle Vorbereitung bleibt gesperrt.

[Wann lässt sich ein Momentanpegel sicher prüfen?](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw191_sw200_v1_0/index.html#de) · [Nachweise und Prüfpaket](../../../research/x6_qed/sw191_sw200_v1_0/README.md)

## Ladung und Spannung bei der ersten Bitübernahme SW181–SW190 · 1. Januar 2027

Lässt sich die Bitübernahme prüfen, wenn man zu- und abfliessende Ladung getrennt erfasst? Die Studie vergleicht ein gemeinsames Messfenster, zwei an der Speicheranforderung geteilte Fenster und Spannungsgrenzen für den gesamten Abtastbereich. SW185 stoppt alle drei Geräte. Jedes gab vier gestörte Serien mit vollständig identischen sichtbaren Daten wie bei der intakten Pflichtserie frei. Die experimentelle Vorbereitung bleibt gesperrt.

[Studie](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw181_sw190_v1_0/index.html#de) · [Nachweise und Prüfpaket](../../../research/x6_qed/sw181_sw190_v1_0/README.md)

## Stromrichtung bei der ersten Bitübernahme SW171–SW180 · 1. Januar 2027

**SW175 STOP für R.** Zwei Richtungswerte erkennen sechs von 16 gezielten Störungen. Zehn Fehlfreigaben zeigen identische vollständige Aufzeichnungen. SW176–179 entfallen. Die experimentelle Vorbereitung bleibt bei SW180 auf HOLD.

[Studie](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw171_sw180_v1_0/index.html#de) · [Nachweise und Prüfpaket](../../../research/x6_qed/sw171_sw180_v1_0/README.md)

## Stromgrenzen am Speichereingang SW161–SW170 · 1. Januar 2027

**SW165 STOP für alle drei Varianten.** Im Modell kann ein einzelner Fehler im C-Zweig das Eingangsbit ändern, während die Zelle den bisherigen Wert speichert. Trotz Strombegrenzung, galvanischer Trennung oder Ladungsbegrenzung gibt der jeweilige Leser alle 36 000 IDs frei. Die sichtbaren Daten stimmen mit der intakten Kontrolle überein. SW166–169 entfallen. Die experimentelle Vorbereitung bleibt bei SW170 auf HOLD.

[Studie](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw161_sw170_v1_0/index.html#de) · [Nachweise und Prüfpaket](../../../research/x6_qed/sw161_sw170_v1_0/README.md)

## Schutz bei der ersten Bitübernahme SW151–SW160 · 1. Januar 2027

**SW155 STOP für alle vier Varianten.** Im Modell kann ein einziger Fehler im C-Zweig das Eingangsbit für 0,0625 ps umkehren. Auch mit Serienwiderstand, zusätzlicher Kapazität und Schwellenwächter zusammen gibt der Leser das falsche Bit frei. Alle 36 000 Ergebnisse stimmen mit der intakten Kontrolle überein. SW156–159 entfallen. Die experimentelle Vorbereitung bleibt bei SW160 auf HOLD.

[Studie](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw151_sw160_v1_0/index.html#de) · [Nachweise und Prüfpaket](../../../research/x6_qed/sw151_sw160_v1_0/README.md)

## Mindestfläche eines Bitwechsels SW141–SW150 · 1. Januar 2027

**SW145 STOP für beide Thesen.** Im Fehlermodell von SW141 kann eine Spannungsabweichung mit beliebig kleiner Zeitfläche das Eingangsbit ändern. Für jede vorab festgelegte endliche Gruppe der untersuchten Flächenmessungen können alle Anzeigen mit denen einer intakten Pflichtkontrolle übereinstimmen. SW146–149 entfallen. SW150 belässt die experimentelle Vorbereitung auf HOLD.

[Studie](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw141_sw150_v1_0/index.html#de) · [Nachweise und Prüfpaket](../../../research/x6_qed/sw141_sw150_v1_0/README.md)

## Drei Messwege für ein unabhängiges Veto SW131–SW140 · 1. Januar 2027

**SW135 STOP für alle vier Kandidaten.** Bei 0,5 ps Gegenpuls kann die Zelle trotz unauffälligem Spannungsfenster, Ladungscode und Flankenwächter das falsche Bit speichern. SW136–139 entfallen. SW140 belässt die experimentelle Vorbereitung auf HOLD.

[Studie](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw131_sw140_v1_0/index.html#de) · [Nachweise und Prüfpaket](../../../research/x6_qed/sw131_sw140_v1_0/README.md)

## Beobachtbarkeit SW121–SW130 · 1. Januar 2027

**SW125 PASS für Satz T.** Kein rein nachgelagerter Leser kann unter SW111 alle Pflichtkontrollen nutzen und gleichzeitig jede falsche Bitübernahme verhindern. Die zusätzliche Information für ein Veto unterscheidet sich von der für eine vollständige Rekonstruktion. SW115 bleibt STOP. SW130 belässt die experimentelle Vorbereitung auf HOLD.

[Studie](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw121_sw130_v1_0/index.html#de) · [Beweis und Prüfpaket](../../../research/x6_qed/sw121_sw130_v1_0/README.md)

## Zweischienenspeicher SW111–SW120 · 1. Januar 2027

**SW115 STOP.** Der Beobachter erkennt eine stehen gebliebene Schiene und ein fehlendes Schreiben. Nach korrekter Rückstellung kann er jedoch eine neu gesetzte falsche Schiene gültig quittieren. Bei beiden Polaritäten bleiben alle 36 000 Ergebnisse gleich. SW116–119 entfallen. SW120 belässt die experimentelle Vorbereitung auf HOLD.

[Studie](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw111_sw120_v1_0/index.html#de) · [Nachweise und Prüfpaket](../../../research/x6_qed/sw111_sw120_v1_0/README.md)

## Überwachung am Speichereingang SW101–SW110 · 1. Januar 2027

**SW105 STOP für I.** Eine 20 ps kurze Störung direkt am Speichereingang kann dem intakten Wächter entgehen. Bei verpasster Übernahme bleiben alle Beobachtungen einer vollständigen Kontrolle mit 36 000 IDs unverändert. SW106–109 entfallen. SW110 belässt die experimentelle Vorbereitung auf HOLD.

[Studie](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw101_sw110_v1_0/index.html#de) · [Nachweise und Prüfpaket](../../../research/x6_qed/sw101_sw110_v1_0/README.md)

## Flankenfenster SW91–SW100 · 1. Januar 2027

**SW95 STOP für H.** Der unabhängige Messweg R sperrt alle 20 Fälle aus SW85. Im vollen Modell kann eine Störung im Zweig C die Komparatorschwelle verschieben und eine Übernahme verhindern. R sieht am Anschluss reguläre Flanken. Der Leser akzeptiert eine gespeicherte Eins, obwohl am Registereingang eine Null anlag. Im separaten Versuch mit 36 000 IDs blieb die Wertung unverändert. SW85 bleibt STOP für G. SW96 bis SW99 entfielen. SW100 belässt die experimentelle Vorbereitung auf HOLD.

[Flankenfenster und Bilanz SW01–SW100](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw91_sw100_v1_0/index.html#de) · [Nachweise und Prüfpaket](../../../research/x6_qed/sw91_sw100_v1_0/README.md)

## Zwei Register am Komparator SW81–SW90 · 1. Januar 2027

**SW85 STOP für G.** Im Modell kann das Signal in den 4 ps zwischen den beiden Abtastungen die Schwelle überschreiten. Hält das spätere Register den alten Wert, stimmen beide Aufzeichnungen überein und der Leser gibt ein falsches Bit frei. Die Zeitschranke von 49 ps setzt voraus, dass die zusätzliche Ausgangslast das angenommene Fehlerbudget einhält. SW86 bis SW89 entfielen. SW90 belässt Hardware und Labor auf HOLD.

[Studie](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw81_sw90_v1_0/index.html#de) · [Nachweise und Prüfpaket](../../../research/x6_qed/sw81_sw90_v1_0/README.md)

## Zeitbasis und erste Übernahme SW71–SW80 · 1. Januar 2027

**SW75 STOP für F.** Zwischen zwei zulässigen Meldungen erreicht C im Modell 50,999750 ps. Ein zweiter Versuch zeigt, wie ein verlorenes Bit vor der Wortnummer beide Kopien passiert. SW76 bis SW79 entfielen. SW80 hält die Umsetzung zurück.

[Studie](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw71_sw80_v1_0/index.html#de) · [Nachweise und Prüfpaket](../../../research/x6_qed/sw71_sw80_v1_0/README.md)

## Dritter Messweg SW61–SW70 · 31. Dezember 2026

**SW65 PASS im Modell E.** C erkennt eine zu lange Hochphase beim Doppel-START um 4,25 und 7,45 ns auch nach gemeinsamem Austausch der A/B-Daten. Gemeinsamer Ersatz von A, B und C bleibt offen. Zwei Bit genügen für die lokale Entscheidung in A. Für die Verwahrung bleiben die Originale erforderlich. SW70 belässt Hardware und Labor auf HOLD.

[Studie](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw61_sw70_v1_0/index.html#de) · [Nachweise und Prüfpaket](../../../research/x6_qed/sw61_sw70_v1_0/README.md)

## Pulsverlauf und unabhängige Breitenmessung SW51–SW60 · 31. Dezember 2026

**SW55 PASS für Entwurf D im Modell SW51.** Auch bei einem fehlerhaften Zweig lassen sich die elektrischen Querungen jeder freigegebenen Serie eindeutig START, Port, ID und Takt zuordnen. Bei START-Impulsen um 4,25 und 7,45 ns erfasst Pfad A zwei Folgen hoher Proben. Pfad B misst 6,2 ns. Jeder Befund für sich sperrt die Serie. Ein gemeinsamer Austausch beider Aufzeichnungen kann die zweite Querung verdecken. SW60 belässt Hardware und Labor auf HOLD.

[Pulsverlauf und unabhängige Breitenmessung](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw51_sw60_v1_0/index.html#de) · [Nachweise und Prüfpaket](../../../research/x6_qed/sw51_sw60_v1_0/README.md)

## Analoger Minimumspeicher SW41–SW50 · 31. Dezember 2026

**SW45 STOP für den Minimumspeicher A.** Bei Nennwerten sperrt der neue Entwurf alle drei früheren Impulspaare. Beginnen die START-Impulse bei 4,25 und 7,45 ns, steigt die Spannung zweimal über die Schwelle. Der Konfliktspeicher bleibt leer. Im Modell liefern 36 001 und 36 000 START-Flanken identische Aufzeichnungen. SW46 bis SW49 bleiben NOT_RUN. SW50 hält die experimentelle Vorbereitung auf HOLD.

[Der zweite Impuls zwischen zwei Proben](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw41_sw50_v1_0/index.html#de) · [Nachweise und Prüfpaket](../../../research/x6_qed/sw41_sw50_v1_0/README.md)

## Getrennte Flankenzähler SW31–SW40 · 31. Dezember 2026

**SW35 STOP für diesen Entwurf im Modell Z.** Die beiden Zähler melden das Impulspaar mit 6 ns Abstand. Beim Doppel-START bleibt die Spannung nur 185,307 ps unter der Schwelle. Beide Zähler benötigen 250 ps, um wieder zählen zu können. So liefern 36 001 START-Flanken dieselben Aufzeichnungen wie 36 000. SW36 bis SW39 bleiben NOT_RUN. SW40 schliesst die Studie ab. Experimentelle Vorbereitung HOLD.

[Warum zwei Zähler einen zweiten Impuls übersehen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw31_sw40_v1_0/index.html#de) · [Nachweise und Prüfpaket](../../../research/x6_qed/sw31_sw40_v1_0/README.md)

## Elektrische Ereignisbestätigung SW21–SW30 · 31. Dezember 2026

SW25 STOP für den geprüften Doppelabgriff. Ein zweiter Impuls kann in beiden Erholungszeiten verschwinden und den Entscheid ändern. SW26 bis SW29 bleiben NOT_RUN. Hardware HOLD.

[Studie](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw21_sw30_v1_0/index.html#de) · [Nachweise und Prüfpaket](../../../research/x6_qed/sw21_sw30_v1_0/README.md)

## Versuchserfassung SW11–SW20 · 31. Dezember 2026

SW15 besteht im Modell M mit festem START-Register und zwei getrennten Rohpfaden. Eine gemeinsame Störung vor der Aufteilung bleibt unerkannt. Experimentelle Vorbereitung HOLD. Der Decoder und SGNCv007 bleiben unverändert.

[Studie](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw11_sw20_v1_0/index.html#de) · [Nachweise und Prüfpaket](../../../research/x6_qed/sw11_sw20_v1_0/README.md)

## Eigenständige Studie SW01–SW10 · 31. Dezember 2026

SW05 besteht im Idealmodell gegen serielle Verfahren der Klasse K. Der synthetische Blindtest ist bei nachträglicher Auswahl angreifbar. Die Hardware bleibt offen. Die Studie verändert weder den Decoder noch dessen Freigabestand.

[Studie](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw01_sw10_v1_0/index.html#de) · [Rechnungen und Prüfpaket](../../../research/x6_qed/sw01_sw10_v1_0/README.md)

## 1. Daten und Zuständigkeiten

| Datenpfad | Eingang und vorhandene Auswertung | Aussage und Verwendung in C0 |
|---|---|---|
| Sagnac v0.7 | SGNCv007-Snapshots mit Zählern je Einstellung. Der bestehende Import prüft unter anderem CRC32, Sequenz und Zählerkonsistenz. Das Ergebnis hat das Schema `x6.sagnac.evidence/1`. | Referenz für Rohdatenbindung, Integritätsprüfung und deterministische Wiederholung. Aus aggregierten Zählern lässt sich die Folge einzelner Klicks oder Surface-Code-Syndrome nicht rekonstruieren. |
| Optikplan v0.1 | Vorgesehene Vierkanal-Zeitmarken für A+, A−, B+, B−. `OPTIK-CHSH-0.1` legt ein Koinzidenzfenster von insgesamt 2 ns und eine eindeutige bipartite Paarregel fest. Der vorhandene Statistikprüfer beginnt bei vier Zähltabellen. | Eigenständige Prüfung der Polarisationskorrelation. Rohdatenadapter und Paarbildung sind als offen dokumentiert. Hardware und realer CHSH-Lauf stehen auf NOT_RUN. |
| X6-QED C0.1 | Stim-Detektorbits pro Shot in der Reihenfolge des definierten Schaltkreises, mit validiertem FrozenGraph. Die tatsächlichen logischen Flips stehen nur der Auswertung zur Verfügung. | Vorhersage eines festgelegten logischen Observablenbits oder HOLD. Als erster Entwicklungsfall gelten Rotated Surface Code, Distanz 5, fünf Runden, Radius 2, Clustergröße höchstens 8 und Pfadtiefe höchstens 4. |

## 2. Gemeinsamer Nachweis

Ein Auswertungsindex darf auf Nachweise beider Systeme verweisen. Jeder Eintrag nennt den Datentyp mit Version, die deklarierte Herkunft, die Software-Revision, die zugehörige Konfiguration und den SHA-256 der Originaleingabe. Der Photonik-Eintrag referenziert seinen bestehenden Export. Der C0-Eintrag bindet zusätzlich Schaltkreis, Rauschmodell, DEM, Adapterkonfiguration und FrozenGraph an den Lauf. Beide Ergebnisse behalten ihre Einheit, ihren Nenner und ihren eigenen Status.

Der C0-Eingang akzeptiert ausschließlich einen zum FrozenGraph passenden Detektorvektor. Der Aufrufer prüft Datentyp, Modellidentität, Länge und binäre Werte vor der Inferenz. Ein SGNCv007-Frame, ein Sagnac-Evidence-Export, eine Zeitmarkendatei oder eine CHSH-Zähltabelle am C0-Eingang führt zu einem Eingabefehler außerhalb der Shot-Statistik. Ein gültiges C0-HOLD zählt dagegen als Decoderentscheidung. Der Photonik-Status `physical_quantum_claim` und die vorab festgelegte CHSH-Paarselektion werden unabhängig von C0 geführt.

## 3. Änderungen am Decoderentwurf

1. **Quellereignisse erhalten.** Pro ausgeführter Stim-Fehlerinstruktion eine stabile Identität führen. Separator-Komponenten teilen diese Identität. Detektor- und Observablen-XOR der ausgegebenen Komponenten gegen das Quellereignis prüfen. Bei identischen Endpunkten verschiedene Masken unterscheidbar halten. Unrepräsentierte wirksame Beiträge zählen und vor einer CAL-Freigabe entscheiden.
2. **Kosten festlegen.** Das volle Quell-`p` je Teilkante ist ein Parameter der C0-Näherung. Für überlappende Kandidatenpfade muss die Hauptspezifikation festlegen, ob sie eine Pfadsumme oder die Kosten der XOR-Kantenmenge bewertet. Radius, Nachbarschaft, Kandidatenbudget und Shot-Fusion müssen auch für leeres Syndrom, Budgetabbruch und mehrere Cluster eindeutig sein.
3. **§17 im Entwicklungsmodell ausgezählt.** Unter der syntaktischen Zuordnung erreichen bei 55 von 1.679 verschiedenen nichtleeren Einzelfehler-Syndromen alle Cluster beide Observablenklassen. Werden die Observablenbits je Quelle auf deren erste Komponente gelegt, sind es 979. Die Quellereignisse haben in beiden Fällen dieselbe Gesamtwirkung. Jedes Syndrom zählt einmal. Die PASS-Quote auf zufälligen Shots ist weiterhin offen. [Auswertung und Suchregeln](../../../research/x6_qed/section17_d5_v0_1/README.md) · [Alle Syndrome als CSV](../../../research/x6_qed/section17_d5_v0_1/results/development_syndromes.csv) · [Vollständiges Prüfpaket](../../../research/x6_qed/section17_d5_v0_1/X6_QED_Paragraf17_d5_Pruefpaket.zip).

   **Pfadnachweise für die 924 zusätzlichen Fälle.** Bei 459 Syndromen genügt die zusätzliche Observable-Maske an einem Endpunktpaar. Bei 465 sind zwei verschiedene Endpunktpaare erforderlich, damit beide zuvor blockierten Cluster den Margenvergleich erreichen. Für alle 924 liegen Erklärungen beider Klassen mit identischer Pfadführung pro Cluster vor. Die 55 bereits syntaktisch erreichbaren Syndrome benötigen in der ursprünglichen Zuordnung einen Wechsel zwischen Detektor-Paarung und zwei Boundary-Zuweisungen. [Bericht](../../../research/x6_qed/section17_d5_v0_1/pfadnachweise/README.md) · [Falltabelle](../../../research/x6_qed/section17_d5_v0_1/pfadnachweise/results/cases.csv) · [Einzelnachweise](../../../research/x6_qed/section17_d5_v0_1/pfadnachweise/results/witnesses.jsonl) · [Prüfpaket](../../../research/x6_qed/section17_d5_v0_1/pfadnachweise/X6_QED_Paragraf17_Pfadnachweise.zip).

4. **Schritt 2 · Abdeckungsziel im Entwicklungsmodell verfehlt.** Von 50.000 simulierten Shots waren 44.805 nichtleer. Davon erreichten 1.681 (3,75 %) den Margenvergleich. Das zweiseitige exakte 99-%-Intervall beträgt 3,52–3,99 %. Seine obere Grenze liegt unter dem vorab gesetzten Arbeitsziel von 5 %. Für diese Variante und dieses Ziel gilt `NO_GO_5PCT`. 42.294 nichtleere Shots waren durch eine einzelne erreichbare Klasse blockiert, 830 durch Clusterüberlauf. Die gewichtete Inferenz wird für dieses Ziel zurückgestellt. CAL und C0-VALIDATION bleiben auf HOLD. [Bericht und Reproduktion](../../../research/x6_qed/section17_shot_coverage_d5_v0_1/README.md) · [Ergebniszahlen](../../../research/x6_qed/section17_shot_coverage_d5_v0_1/results/summary.json) · [Shot-Tabelle](../../../research/x6_qed/section17_shot_coverage_d5_v0_1/results/shot_status.csv) · [Originales Prüfpaket mit Rohbits](../../../research/x6_qed/section17_shot_coverage_d5_v0_1/X6_QED_Schritt2_Shotabdeckung_d5.zip).
5. **Leistungsprüfung bei einer künftigen Freigabe separat planen.** Schaltkreisvariante, Rauschraten, PyMatching-Version und Vergleichsmodus zuerst festlegen. Auf denselben simulierten Shots Abdeckung, Abdeckung unter nichtleeren Syndromen sowie Fehlerrisiko unter PASS bestimmen. Bei null PASS ist das bedingte Fehlerrisiko undefiniert. Der Vergleich verwendet die simulierten wahren Observablenflips. CAL-A/CAL-B, F1–F3 einschließlich F2, Shotzahl oder Stoppregel, U18-Grenze und Sealing benötigen vor dem Validierungslauf ihre vollständigen Festlegungen.

## 4. Prüffälle für den ersten Softwarebeitrag

| Fall | Erwartung | Stand am 4. November 2026 |
|---|---|---|
| Vorhandenen SGNCv007-Datensatz mit dem vorhandenen Referenzkern auswerten | Vier synthetische Snapshots, Sequenzen 100 bis 103, Einstellungen 0 bis 3. Physikalischer Status NOT_ASSESSED. | Reproduziert. Neun bestehende Kerntests bestanden, darunter der Vergleich mit der Python-Referenz und die Zurückweisung aller 1.952 einzelnen Bitfehler eines 244-Byte-Frames. |
| Dieselbe Binärdatei oder ihren JSON-Export an den geplanten C0-Eingang geben | Abweisung vor der Inferenz. Kein QED-Shot und kein Eintrag im HOLD-Nenner. | Bestanden. Binärdaten und Sagnac-JSON wurden vor dem Aufruf der Inferenz abgewiesen. |
| Synthetischen d=5-Shot mit passender und mit absichtlich falscher Modellidentität einspeisen | Nur der passende Fall erreicht die Inferenz. Der logische Sollwert ist für die Inferenz unzugänglich. | Bestanden. Die Testfunktion erhielt ausschließlich den unveränderten Detektorvektor. Eine fremde Graphkennung wurde vor ihrem Aufruf abgewiesen. |

Der vorhandene Test lässt sich vom Repository-Stamm mit `node tests/sagnac/test_core.cjs` wiederholen. Die benutzte Datei `device/fixtures/synthetic_chsh_capture.bin` hat SHA-256 `cc74c62abdbe1fd38c0960ca98462308a81f94d4d6733c2ba64219c3a5ec900b`.

### Implementierte C0.2-Eingangsprüfung

[`decode_shot`](../../../research/x6_qed/c0_input.py) erhält die SHA-256-Kennung und die Detektoranzahl vom Aufrufer, der die Inferenz an einen bereits validierten FrozenGraph bindet. Das JSON-Objekt enthält genau die Felder `schema` mit Wert `x6.qed.detector-shot/1`, `frozen_graph_sha256` und `detector_bits`. Die Liste enthält für jede Detektor-ID eine Ganzzahl 0 oder 1 in der Reihenfolge des Graphen. Zusätzliche Felder, insbesondere logische Sollwerte, führen zu `ShotInputError`. Die Konfiguration des Aufrufers muss aus vertrauenswürdiger Quelle stammen. Die Schnittstelle implementiert die Eingangsprüfung. Die separate §17-Auswertung ist in Abschnitt 3 dokumentiert. Die gewichtete Inferenz und die vollständige FrozenGraph-Validierung stehen noch aus.

Der [gespeicherte Testfall](../../../tests/sagnac/fixtures/qed_d5_single_fault.json) stammt aus Stim 1.16.0, `surface_code:rotated_memory_x`, Distanz 5, fünf Runden. Ein einzelner möglicher Z-Fehler auf Datenqubit 1 vor der finalen X-Auslese liefert den DEM-Term `error(0.125) D108 L0`. Der ausgewählte synthetische Shot hat genau Bit 108 von 120 gesetzt. Der mitgeführte wahre Observable-Flip ist getrennt unter `evaluation_only` gespeichert. Dieser Graph mit einem Fehlermechanismus dient ausschließlich der Schnittstellenprüfung. Sein Fingerabdruck umfasst die UTF-8-JSON-Darstellung des Objekts `graph` mit sortierten Schlüsseln und ohne Zwischenräume.

Vom Repository-Stamm aus prüft der folgende Befehl den gespeicherten Fall ohne Stim-Installation. Python und Node.js werden benötigt.

```sh
python3 -m unittest discover -s tests/sagnac -p 'test_qed_input.py' -v
```

Mit Stim 1.16.0 lässt sich der Testfall unabhängig neu erzeugen und mit der eingecheckten Fassung vergleichen.

```sh
python3 tests/sagnac/fixtures/rebuild_qed_d5.py
git diff --exit-code -- tests/sagnac/fixtures/qed_d5_single_fault.json
```

## 5. Späterer photonischer Vergleich

Für den geplanten Singulettzustand eignet sich als eigenständige Hardwarefrage, wie häufig bei gleicher Analysatorbasis auf beiden Armen die erwartete Antikorrelation verletzt wird. Dafür werden etwa H/V und D/A in getrennten Serien an frisch präparierten Paaren gemessen. Vorab sind Basiszuordnung, Behandlung von Verlust und Mehrfachklicks, Nenner und Kontrollen festzulegen. Ein solcher Versuch liefert eine beobachtete Paritätsfehlerrate unter seinen Messbedingungen. Eine physische C0-Prüfung erfordert zusätzlich einen kodierten Versuch, bekannte Stabilisatorprüfungen über mehrere Runden und eine auswertbare logische Observable.

## Referenzen

- [Photonischer Zwei-Qubit-Versuchsaufbau](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/8f55867de35233b760594fdf6468b729f5706833/experiments/photonic-two-qubit/README.md)
- [Sagnac-Import und Replay](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/8f55867de35233b760594fdf6468b729f5706833/docs/SAGNAC_INTEGRATION.md)
- [Optikplan und Implementierungsstand](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/8f55867de35233b760594fdf6468b729f5706833/experiments/photonic-two-qubit/optics/optikplan-v0.1/README.md)
- [Synthetischer Referenztest](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/8f55867de35233b760594fdf6468b729f5706833/tests/sagnac/test_core.cjs)
- [Stim-Spezifikation des Detector Error Model](https://github.com/quantumlib/Stim/blob/main/doc/file_format_dem_detector_error_model.md)
- [Surface-Code-Detektoren aus wiederholten Paritätsmessungen](https://doi.org/10.1038/s41586-022-05434-1)
- [Polarisations-Antikorrelation des Singuletts](https://doi.org/10.1088/1367-2630/15/2/025033)
