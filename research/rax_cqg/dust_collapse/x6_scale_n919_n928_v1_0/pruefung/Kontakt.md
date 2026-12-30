# N920–N922 · Zwei endliche Kontakte

[Plan](Pruefplan.md) · [Lösung](kontakt.py) · [Einzelergebnisse](kontakt.json) · [Zweiter Beweis](Vergleich.md) · [Vorstufe](Vorstufe.md)

## Vom Rotor zum Paar

A sind die abgelösten Messkörper an Y. B startet isoliert mit je derselben Masse m = 10⁻¹⁰. Die beiden Orte und Geschwindigkeiten weichen unabhängig um bis zu ε = 10⁻⁶ bzw. η = 10⁻⁵ von null ab. B hat bis zum Kontakt keinen Signalanschluss. Vorausgesetzt wird die Reichweite einer ortsunabhängigen, geschalteten viskosen Verbindung über den gesamten Bewegungsbereich im lokalen Modul. Das Modell erfordert keinen Stoss beim Zusammentreffen zweier Oberflächen.

Für jede Marke M gilt wie in N914 mit festem Gehäuse Φ = 0

    h = θ − Φ − r(ψ−Φ) − M − δ,    U = κ max(h,0)²/2
    F = κ max(h,0),    ψ″ = rF,    r = 0,05,    κ = 10⁻⁴.

Die Ableitungen von −U nach θ, ψ und Φ ergeben −F, rF und (1−r)F. Jeder Folger belastet den Rotor auch nach dem Schalten. Bei 9,94 < θ′ < 10,001 folgt unter |ψ″| ≤ ε bis H der Winkelbetrag ≤ p = ε+H(η+Hε). Somit ist F ≤ κ(10,001H+2ε+rp−0,0978) für die neuen Federn und rF < ε. Vier alte und fünf neue Federn bleiben unter 1,112·10⁻⁵ am ersten, zwei alte unter 5,004·10⁻⁶ am zweiten Rotor. Beide Vorstufenrechnungen lassen 2·10⁻⁵ und 10⁻⁵ zu. Die strikten Verbesserungen schliessen einen ersten Austritt aus. Das Gehäuse nimmt das Gegenmoment arbeitsfrei auf.

Die Kompression wächst strikt durch den Schaltweg 10⁻⁷ ± 5·10⁻⁸. Der Durchgangswinkel liegt bei M+10⁻⁷ ± d mit d = ε+rp+5·10⁻⁸. Aus |θ(0)| ≤ ε folgen die absoluten Zeiten durch Division der Extremabstände durch die entgegengesetzten Geschwindigkeitsgrenzen, danach unabhängig je 0 bis ℓ = 5·10⁻⁸ Nachlauf. Bei zwei Marken desselben Rotors mit ΔM > 2d ist der Zeitabstand mindestens (ΔM−2d)/10,001−ℓ und höchstens (ΔM+2d)/9,94+ℓ. Für gleiche Marken gilt im Betrag σ ≤ 2d/9,94+ℓ.

| Ereignis | Einschluss in Modellzeit |
|---|---|
| A sicher regeneriert | spätestens 0,00975005 |
| Abtrennung bei 0,0978 | [0,00977882 bis 0,00983931] |
| Abstand bis zum Einschalten bei 0,098 | [0,00001972 bis 0,00002040] |
| Kontaktdauer bis 0,098012 | [0,92890 bis 1,47958] · 10⁻⁶ |
| Versatz beider Einschaltungen bzw. Ausschaltungen | höchstens 0,27234 · 10⁻⁶ |
| T ab späterer Ablösung bis ℓ danach | [0,0098000194 bis 0,0098606841] |

Die breiten absoluten Ereignisintervalle verschiedener Starts überlappen. Die Differenzschranken erzwingen auf jeder einzelnen Bahn die Reihenfolge. Bei Trennung von A ist die Rampenkraft null, das Potential bleibt am aktuellen Plateau gespeichert. Die zentrale Dämpfung wird bei Null entfernt. Die Kontakte lösen ohne Impuls. Die Meldung eines Federwegs, das Öffnen und Schliessen und die erste UND-Freigabe sind ideale lokale Operationen.

## Bewegung, gemeinsame Drift und Wärme

Seien aᵢ und bᵢ die einzelnen Geschwindigkeiten unmittelbar vor Kontakt, Dᵢ = aᵢ−bᵢ, λᵢ = 2γᵢ/m. Der Gesamtimpuls m(aᵢ+bᵢ) bleibt erhalten. Unter den Kräften ∓γᵢ(a−b) fällt der Schlupf mit Ableitung −λᵢ(a−b). Nach Dauer τᵢ mit Eᵢ = exp(−λᵢτᵢ) lauten die Änderungen

    Δbᵢ = Dᵢ(1−Eᵢ)/2,   Δaᵢ = −Δbᵢ,   ΔQᵢ = m Dᵢ²(1−Eᵢ²)/4.

Nach der Trennung gibt es keine innere Kopplung mehr. Jeder Körper läuft bis zum eigenen Kontakt frei. Die A-Mitte läuft bis dahin mit Betrag ≤ 4, das Relativtempo bleibt ≤ 0,025. Also |Dᵢ| ≤ C = 4,02+η. Auf der kürzesten Dauer bei λ₀ = 4·10⁷ ergibt der Kehrwert der positiven Exponentialsumme bis Grad 59 eine rationale obere Schranke E für beide Eᵢ. Der Fehler von u₂ gegenüber der halben, entsprechend verdrahteten A-Differenz ist höchstens η+CE.

Für die Lage kommt zum freien Lauf xᵢ(0)+bᵢT folgender Zusatz mit Ein- und Ausschaltzeit tᵢ und fᵢ hinzu

    Dᵢ/2 · [T−tᵢ − (1−Eᵢ)/λᵢ − Eᵢ(T−fᵢ)].

Bei der Differenz zählt für die gemeinsame Laufzeit höchstens |D₁−D₂| ≤ 0,0202+2η. Für den Versatz muss dagegen C angesetzt werden. Mit längster Kontaktdauer L folgt einschliesslich Restschlupf nach Ablösung

    |q₂(T)| ≤ 2ε+2ηH + (0,0202+2η)(L+σ+ℓ)/2 + C(σ+2/λ₀)/2 + CE(σ+ℓ).

Lage und Geschwindigkeit gelten zusammen während des ganzen Übergabefensters. Die Wärme jedes Kontakts steigt um weniger als 4,041·10⁻¹⁰. Die maximale Einzelkraft bleibt unter 0,012061.

## Zuordnung

In cases steht pro Matrix eine Folge der 84 lexikographischen Tripel, Punkt für ausgeschlossen, + für Ja und Minus für Nein. per_profile enthält pro Betriebsart die Richtung bei direkter, unterbrochener und gekreuzter Verbindung. Die drei Profile entsprechen null, einer oder zwei gemeinsamen Ecken. Alle freien Eingaben und die vier Vorgaben werden mit allen drei Verdrahtungen geprüft. Bei Unterbruch bleiben die freien B-Starts übrig. Bei Kreuzung kehrt die A-Differenz ihr Vorzeichen um. Die Kontakte behalten ihre B-seitigen Parameter und ihre Steuerung, auch bei verschiedenen γ. Diese Eingriffe benötigen weder Zugriff auf Z noch auf L. Die Identitätskontrolle hinter Z folgt aus unveränderten Gleichungen und gleichen lokalen Daten samt Rotorverlauf. Der Empfänger erhält kein Profil. Der Richtungscode unterscheidet +50 und +100 nicht, die vorgelagerte Amplitudenordnung bleibt geprüft.
