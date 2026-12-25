# N2 · Wann bleibt dieselbe Portion erkennbar?

Ein Zusatzstrom erhält seine Gesamtmenge an jedem Schnitt. Selbst wenn wir alle seine Kantenmengen kennen und bei 10 die ganze zuvor bei 16 markierte Portion zurückerhalten, bleibt ihr Weg häufig mehrdeutig. Die Grösse dieser Mehrdeutigkeit lässt sich exakt bestimmen. Die Gewichte der stationären Referenz eignen sich unter den hier geprüften Voraussetzungen auch unabhängig von den Reaktionen nicht als Durchsatz.

## Eingaben und Abgrenzung

Wir verwenden die beiden Ordnungen aus I1.36 mit ihren zwei Hilfsenden. N25 und N26 bezeichnen die Stämme. Der Prüfer baut über `ref/a36/test.py` die vollständige Relation einschliesslich der Paare mit Kopplungswert null auf. Er wiederholt das rationale Zertifikat für die Zeitordnung und die Positivität der Gewichte ausser bei 15, 17, 20 und 22. Damit gilt der Strukturtest im ganzen geprüften Bereich von Modus L. Die Zahlen der Ereignisse dienen der Identifikation im Archiv.

Der [Prüfplan](Plan.md) trennt die Tests vor der Auswertung. Ein früherer Versuch zum Markentausch in einer anderen Präparation war bekannt. Neu sind hier die Durchsatzschranke, die vollständige Schnittprüfung an den beiden erweiterten Ordnungen und das Intervall für beliebige markierte Anteile. Die Rechnung betrifft dimensionslose Mengen in einem endlichen gerichteten Netz. Ein physikalisches Gesetz für die Staubmasse wird dadurch nicht vorausgesetzt.

## Zwei verschiedene Ausschlüsse

**Reaktionen.** Eine nichtnegative Strömung auf nach vorn gerichteten Paaren hat an einem maximalen Ort eine nichtpositive Divergenz, wenn wir Ausgang minus Eingang zählen. Setze Δᵢ = t₁₀ − tᵢ. Bei 10 geben die überprüften Kopplungen

J₁₀ / w₁₀ = 8 (Δ₁₄ + Δ₁₈ + Δ₁₉ + Δ₂₂) − 16 Δ₇ + 9 Δ₈ − Δ₉ > 15 Δ₇ > 0.

Jeder der vier Summanden in Klammern ist grösser als Δ₇. Für das umgekehrte Vorzeichen liefert der nach unten abgeschlossene Schnitt {0, 1} einen Widerspruch. Dort ist die Summe der Divergenzen nichtnegativ, aber −J₀ − J₁ = −1639/500 im Modus L. Wir verwenden die reinen Zeitreaktionen vor Abzug der äusseren Lasten. Damit gilt das Argument der Integrationsprüfung auch hier. Zusätzliche Anschlüsse oder geänderte Randreaktionen fallen nicht darunter.

**Gewichte.** Versuchsweise sei wᵢ die gesamte transportierte Menge, die den Ort i passiert. Bei einziger Quelle 0 und Erhaltung an allen inneren Orten ist die Summe der Durchsätze auf jeder Menge paarweise unvergleichbarer Orte höchstens w₀. Jeder positive Strom lässt sich in diesem endlichen Netz durch schrittweises Abziehen eines positiven Wegstroms von der Quelle bis zu einem Austritt zerlegen. Jeder Weg trifft höchstens einen der unvergleichbaren Orte. Nun sind 3 und 16 unvergleichbar. Bereits w₃ = w₀ = 1/8 schöpft die gesamte Menge aus, während w₁₆ > 0 gilt. Das widerlegt die direkte Gleichsetzung selbst bei Zulassung aller kausalen Sprünge. Der Schluss trifft eine Dichte mit eigenen Volumenfaktoren oder unterschiedlich langen Verweilzeiten nicht.

## Kontrollstrom und seine Schnitte

Bei ausschliesslicher Benutzung ursprünglicher Links zwischen positiven Orten ist 16 von 0 aus unerreichbar. Sein einziger unmittelbarer Vorgänger ist 15 mit Gewicht null. Als zusätzliche Transportregel entfernen wir die vier Nullorte und bilden die unmittelbaren Nachfolger in der verbleibenden Ordnung neu. Damit kommt insbesondere 2 → 16 hinzu. Dies ändert ausschliesslich die zugelassenen Transportwege, keine Kopplungen der stationären Rechnung.

Wir legen eine Einheit bei 0 an und teilen die eintreffende Menge an jedem inneren Ort gleichmässig auf alle diese Nachfolger. Das setzt Kenntnis der Nachfolgermenge voraus. Die Regel liefert einen Kontrollstrom auf bekannter Ordnung, kein autonomes Wachstum. Bei der Auswertung einer nach unten abgeschlossenen Teilmenge zählen wir jede austretende Kante und jede bereits an einem maximalen Ort angekommene Menge genau einmal. Die Summe ist eins, sobald 0 enthalten ist, sonst null. Ein Schnitt muss sich dabei nicht auf eine einzige Uhrzeit beziehen.

| Stamm mit zwei Hilfsenden | Relationen | Links nach Reduktion | Geprüfte Teilmengen | Ausgang 10 | Hauptende | Je Hilfsende |
|---|---:|---:|---:|---:|---:|---:|
| N25 | 198 | 32 | 1 402 | 17/48 | 7/48 | 1/4 |
| N26 | 213 | 37 | 1 546 | 5/16 | 3/16 | 1/4 |

Gezählt wurden alle Ideale der vollen Ordnung einschliesslich der leeren und der ganzen Menge. Der Prüfer durchläuft eine topologische Sortierung und verzweigt an jedem Ort in Auslassen und, sofern alle Vorgänger enthalten sind, Aufnehmen. Zwei Umbenennungen je Ordnung prüfen den Strom zusätzlich.

## Scharfe Grenze der Wiedererkennung

Bei 16 kommen 1/4 an. Wir markieren dort eine Teilmenge t und verlangen ihren vollständigen Ausgang bei 10. Die Marke darf sich aufteilen. Ihre Verteilung muss nur nichtnegativ, erhalten und durch die Gesamtströme begrenzt sein. Gleichteilung wird ausschliesslich für die Summe der markierten und unmarkierten Anteile verlangt. Eine zwingend homogene Durchmischung wäre ein weiteres Gesetz.

Der erste Test auf vollständig kantendisjunkte Wege findet kein Paar. Der Grund ist die gemeinsame Endstrecke 7 → 8 → 9 → 10. Der im Plan vorgesehene zweite Test lässt gemeinsame Abschnitte zu. Es gibt genau zwei Wege von 16 nach 10, über 18 und über 19. Die maximale Kapazität über 18 beträgt A = 1/8. Über 19 bleiben B = 1/16, weil die andere Hälfte nach 21 fliesst. Die gemeinsame Endstrecke trägt mindestens A + B.

Ist x die über 18 geleitete Markenmenge, so sind alle und nur die folgenden Werte möglich.

    0 ≤ t ≤ A + B
    max(0, t − B) ≤ x ≤ min(t, A)

Tatsächlich kann man x und t − x auf die beiden Wege legen und von jedem Gesamtstrom den jeweiligen markierten Anteil abziehen. Die Restmengen sind nichtnegativ und die gesamte Bilanz bleibt erhalten. Diese Rechnung gilt für beliebige vorliegende Kapazitäten A und B der beiden Zweige, sofern die gemeinsame Strecke mindestens ihre Summe trägt. Der Code prüft alle Randbelegungen an den Knickpunkten 0, B, A und A + B über sämtliche Schnitte. Zwischen den Knickpunkten sind die Grenzen linear und die Bedingungen konvex.

Für 0 < t < 3/16 ist die Aufteilung mehrdeutig. Bei t = 1/16 kann die ganze Marke wahlweise über 18 oder 19 laufen. Die beiden Orte haben in der vollen Ordnung drei beziehungsweise einen direkten Vorgänger. Die Alternativen sind dadurch strukturell unterscheidbar. Von allen Einzelkanten liefern genau vier eine unterschiedliche Markenauslese für diese Extremfälle, nämlich 16 → 18, 16 → 19, 18 → 7 und 19 → 7. Eine genaue Messung des markierten Anteils auf einer davon bestimmt x. Die technische Auslese samt Rückwirkung bleibt offen.

**Zusatzkontrolle nach der Wegzählung.** Zum Hauptende führt bei N25 nur ein Weg ab 16 mit Kapazität 1/16. Bei N26 teilen zwei Wege die Folge 16 → 19 → 21 und laufen danach über 23 oder 24 zum Hauptende. Beide tragen einzeln bis zu 1/32. Anders als bei 18 und 19 erhält die Vertauschung von 23 und 24 hier Paarmatrix und Gesamtstrom. Ohne weitere Markierung liefern die beiden Namen allein keine physikalische Unterscheidung.

## Quellen und Reichweite

Alle Projektquellen beziehen sich auf den Stand [5409fff](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/5409fff1758a3cc0a5fc31907f1779421f7a6949/research/rax_cqg/dust_collapse/) unter `research/rax_cqg/dust_collapse/`.

- `x6_scale_s1_v1_0/pruefung/X6_SCALE_S1_Wirkung.md` für Reaktionen und Einheiten.
- `x6_scale_integrationspruefung_v1_0/README.md` für die beiden Vorzeichen der Divergenz.
- `p3_gemeinsame_historie_v0_1/README.md` für das frühere Tauschbeispiel auf V25−.
- `x6_scale_i1_40_v1_0/pruefung/a36/Herleitung.md` und das zugehörige Prüfarchiv für die Ordnungen und Feldbereiche.

Die zusätzliche Einheit hat keine unabhängige Masseneichung. Die Tests begründen weder die Zugehörigkeit zur materiellen Randfläche noch den Transport eines bestimmten Staubkorns im nativen Modell. Für N3 wäre ein unabhängig messbares mitbewegtes Volumen derselben Portion nötig. P3 bleibt auf HOLD.
