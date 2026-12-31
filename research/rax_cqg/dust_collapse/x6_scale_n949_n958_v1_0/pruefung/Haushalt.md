# N951–N952 · Der Arbeitsvorrat als zweite Spur

[Rechnung](haushalt.py) · [Rationale Schranken](haushalt.json) · [Vorstufe](senke.json) · [Paarpräparation](wiederlesen.json)

**Der Arbeitsvorrat reicht für einen Eingriff. Sein Endwert hängt jedoch bei mindestens einer zulässigen Präparation von der früheren Antwort ab.** Das ist ein eigenständiger Einwand gegen die geforderte exakte Unabhängigkeit von W. Alle Angaben sind Modellgrössen.

## Zwei Paare mit gleicher Vorbereitung

Man wähle je ein freies Ja und Nein der synchronen direkten Teilfamilie aus N942. Für beide gelten dieselben Nicht-Signal-Parameter und Ausgangszustände. Bis t₂ ist R abgetrennt. Deshalb hängen die B-Lagen q₊ und q₋ bei t₂ nicht von r ab. Es gilt q₊ > s und q₋ < −s mit der unteren Schranke s > 1,22·10⁻⁶ aus wiederlesen.json. Wähle v(0)=0. Vergleiche das Ja/Nein-Paar einmal mit r=+ε für beide Antworten, einmal mit r=−ε für beide, ε=10⁻⁶. Bei gleicher Steifigkeit gilt exakt

    ΔW(r) = W₊(Ende) − W₋(Ende) = −K (q₊−q₋)(q₊+q₋−2r)/2.
    ΔW(+ε) − ΔW(−ε) = 2K ε (q₊−q₋).

Mindestens einer der beiden Beträge ist somit grösser als 2·323·ε·s > 7,929·10⁻¹⁰. Diese Differenz bleibt erhalten, weil das Öffnen ausschliesslich Q speist. Die Wahl zwischen zwei zugelassenen Präparationen dient dem Existenzbeweis. Innerhalb jedes Paars ist die Präparation identisch. Daraus folgt weder eine aufgelöste Messung an W noch eine allgemeine Unterscheidbarkeit mit r=0. Dort könnten spiegelgleiche Beträge dieselbe Arbeit erfordern.

## Energiekonto der getrennten Einheit

Ab H ergänzen wir die [alte Bilanz](senke.json) um R und W. Sei Vᵢ die jeweilige Mittengeschwindigkeit, Vᵣ=0, u₃ das Relativtempo von C und vₛ das Tempo des Schiebers der Masse eins. Im Modell bleibt folgende Summe konstant, mit χ=1 bei eingeschalteter neuer Feder und sonst null.

    m(V_B²+V_C²+V_R²) + μ(u²+u₃²+v²)/2 + k h²/2 + χ K z²/2 + vₛ²/2 + Q + W

Bis t₂ gelten die alten Flüsse von N940. Beim Schliessen sinkt W um Kz₂²/2. Die neu gespeicherte Federenergie steigt ebenso. Während des Kontakts gilt

    (μ(u²+v²)/2)′ = F(u−v),    (K z²/2)′ = K z w,    Q′ = D w².

Beim Öffnen sinkt die Federenergie auf null, Q steigt um Kz₃²/2. Lage und Geschwindigkeit sind an beiden Kanten stetig. Mit ν=μ/2 und E=νw²/2+Kz²/2 gilt E′=−Dw². Der gesamte zusätzliche Wärmeeintrag einschliesslich Öffnen ist daher E(t₂+)−νw₃²/2. Die Restfederenergie darf nicht nochmals addiert werden.

| Schranke über beide Verdrahtungszweige | Modellwert |
|---|---:|
| Entnahme W und jeweils separat gesamte neue Wärme | < 6,617·10⁻⁹ |
| Verbleibendes W | > 9,9338·10⁻⁷ |
| Endinhalt Q einschliesslich Start und N940 | < 1,006617·10⁻⁶ |
| Kontinuierliche Wärmeleistung des neuen Dämpfers | ≤ 0,10944 |
| Energie der getrennten Einheit mit R, Schieber, W und Q | < 0,500013 |

Q wird danach isoliert. Die frühere Vergleichswärme von 62,7729 bis 89,2687 Millionsteln bis H verbleibt separat in der Vorstufe. Die hier ausgewiesene Energiegrenze rechnet deren Zustände nicht zur getrennten Einheit.

## Bewegung und Gegenimpuls

Die Eingangshüllen aus [N942](ruecklauf.json) umfassen beide Zweige. Mit der freien Drift von R bis t₂ folgen |z₂| < 6,063·10⁻⁶ und |w₂| < 0,000032321. Bei festem K je Verlauf gilt z² ≤ z₂²+νw₂²/K und νw² ≤ 2E(t₂+). Damit bleiben |z| < 6,1·10⁻⁶ und |w| < 24. Die mittlere Relativlage (q+r)/2 driftet mit (u₂+v₂)/2. Über höchstens 9,050091·10⁻⁶ Zeit folgt für beide Lagen ein Betrag unter 6,082·10⁻⁶. Dies ist eine Zwischenhülle, keine Aussage über die engeren Endbänder.

Auf die Körper von B wirken F und −F, auf R −F und F. Alle Mittenimpulse bleiben erhalten. Der Impulswechsel an einem B-Körper beträgt μ(u₃ᴮ−u₂ᴮ), am entsprechenden R-Körper das Negative, wobei die Indizes hier die Schaltmarken bezeichnen. Er bleibt im Betrag unter 6,001·10⁻¹⁰. Das Integral des Kraftbetrags bleibt je Körper unter 6,115·10⁻⁸, die Kraft selbst höchstens 0,006756. Aus den alten Hüllen und den zusätzlichen Wegen bleiben die absoluten Einzelpositionen von B, C und R jeweils unter 0,020287, 0,000052 und 0,000055.

- C bleibt kraftfrei mit unverändertem Signal. Selbst eine Fortschreibung der alten maximalen Lage mit maximalem Tempo bis zur spätesten Dauer ergibt |q₃| < 3,291·10⁻⁶.
- Beide alten Federenden bleiben bei |h| ≤ 10⁻⁶ geklemmt. Jede ruhende Klemme trägt ab t₂ höchstens 1,232·10⁻¹¹ Kraft. Ihr absoluter Stützimpuls ab H einschliesslich der alten Phase ist kleiner als 7,974·10⁻¹⁵. Die Gegenkräfte summieren sich zu null, die Halter leisten keine Arbeit. Die vorher übernommene Abgriffslage und h bleiben mögliche Informationsträger.
- Der Schieber läuft mit seinem ursprünglichen Impuls weiter, |x| < 0,010039. Die dritte Auslösung ist bis 0,010037151 beendet. Beide Differenzabgriffe sind getrennt, der neue Dämpfer ist aus und die neue Feder entspannt. Der Schieber ist jenseits der Marke, W vermindert und Q erwärmt. Eine Rückkehr der Hilfskörper ist nicht gezeigt.

**Modellgrenze.** Die Schaltarbeit ist als endliche Energiebuchung erfasst. Der Ansatz löst weder die Spitzenleistung der Sprünge noch die interne Mechanik von W, der masselosen Abgriffe, der Halter oder der Auslöser auf. Die Kraftgrenzen gelten für das Bewegungsgesetz. Das Modell setzt die impulsfreie Umschaltung voraus. Räumliche Drehmomente und die physische Herstellung der Präparation bleiben offen. Eine nachweisbare Abhängigkeit des Wertes W genügt bereits für den Test der exakten Unabhängigkeit, selbst wenn die idealen Schalter keinerlei weitere Spur tragen.
