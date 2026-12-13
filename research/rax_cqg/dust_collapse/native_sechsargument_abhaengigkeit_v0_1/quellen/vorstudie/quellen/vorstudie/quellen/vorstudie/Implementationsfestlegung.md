# Feste rationale Einschließungsarithmetik

Diese Ergänzung wird vor der ersten neuen numerischen Antwortauswertung gehasht. Der Prüfplan mit SHA-256 `318099ba239af992ecaca7f957e287261664759b90bc923dcfb66081fcf4f257` und der veröffentlichte Anschlussvertrag bleiben unverändert.

## 1. Genaues Intervallgitter

Es gilt durchgehend das feste Gitter h=2^(-256). Für jedes rationale Intervall [a,b] bezeichnet round([a,b]) die Verbreiterung [floor(a/h)h,ceil(b/h)h]. Diese Einschließung wird mit ganzen Zahlen oder exakten Brüchen berechnet. Sie ist keine Gleitkommaheuristik und verändert keine ursprünglichen Zentren, Parameterboxen, Radien oder Vorkonditionierer.

Die Gitterwahl wird weder nach einem Ergebnis erhöht noch fallweise verändert. Ein nicht entscheidbares Resultat bleibt OPEN. Die Rundung begrenzt das Wachstum der rationalen Nenner bei den wiederholten Matrixprodukten.

## 2. Reihenfolge und Rest

Die ursprünglichen freien Variablen werden als z=(freie Uhren,freie Gewichte) geordnet. Mit der exakt zu prüfenden Zeilenabbildung L gilt F=L grad_z Q, J=L H_zz und H_zz^(-1)=J^(-1)L. Die Originalresiduen stehen in der Reihenfolge (Q_w,−Q_y/2); die Anzahlen der beiden Blöcke müssen nicht gleich sein. Alle konkreten Indizes und Formen werden im Theorie- und Zahlenregister geführt.

Für die vier Zielzeilen I und zehn Zielspalten B werden zunächst durch exakte rationale Intervallauswertung aufgebaut und anschließend eintragsweise nach außen gerundet:

```
M = round(D^(-1)(I−A J)D),
C = round(H_Iz D),
V = round(D^(-1) A L H_zB),
B0 = round(H_IB).
```

J und die Hessianblöcke werden auf den bereits vorhandenen Boxen nach fünf Bildschnitten und mit den ursprünglichen gehaltenen Parameterboxen ausgewertet. D besteht aus den ursprünglichen, nicht den verengten Radien. q ist die ursprüngliche zertifizierte radiusgewichtete Kontraktionsschranke. Die Herkunft beider Größen wird überprüft.

Jedes der folgenden Matrixprodukte wird mit exakten rationalen Intervallprodukten und einer exakten Dot-Summe je Eintrag ausgewertet. Erst die fertige Dot-Summe wird nach außen auf h gerundet. Ein alternativ mit ganzen Gitterkoordinaten implementierter identischer Rechenweg ist zulässig.

```
T0 = V,
Tk = round(M T(k−1))          für k=1,...,8,
S8 = T0+T1+...+T8             (exakte dyadische Addition),
K  = round((B0−round(C S8))/38),
r  = q^9/(1−q),
eps_ij = ceil_grid(||C_i,:||_1 * r * ||V_:,j||_infinity /38),
R_IB,ij in K_ij + [−eps_ij,+eps_ij].
```

Die Normen verwenden für jedes Intervall dessen maximalen absoluten Endpunkt. Der skalare Rest wird zunächst exakt rational berechnet und dann nach oben auf dasselbe Gitter gerundet. Das Endintervall ist damit wieder dyadisch; eine weitere Verbreiterung ist nicht nötig.

## 3. Warum diese Verbreiterung den Beweis erhält

Für jedes tatsächliche J der zertifizierten Box liegt das tatsächliche M_true=D^(-1)(I−AJ)D in M. Die ursprüngliche Normschranke ||M_true||_infinity≤q<1 gilt unabhängig davon, ob die absichtlich verbreiterte Intervallmatrix M als ganze Box einen größeren Normwert besitzt. Der Neumann-Rest wird für M_true bewiesen; q wird nicht aus M ersetzt.

Induktiv enthält Tk sämtliche M_true^k V_true, weil jede Intervalloperation einschließt und round nur verbreitert. Damit enthält S8 die feste Summe der neun Terme. Für den tatsächlichen Rest R_E mit ||R_E||_infinity≤r gilt komponentenweise

```
|(C_true R_E V_true)_ij|
  ≤ ||C_i,:||_1 * r * ||V_:,j||_infinity.
```

Die eingeschlossenen C- und V-Normen liefern konservative obere Schranken. Das Vorzeichen des subtrahierten Schur-Terms wird durch den symmetrischen Rest korrekt erfasst. Alle Faktoren, insbesondere 1/38 und die Stellung von A vor L H_zB innerhalb V, bleiben erhalten.

## 4. Festgelegte Determinanten und Kontrollen

Für jeden der 32 Fälle wird genau der festgelegte 4x4-Minor aus den ersten vier Zielspalten ausgewertet. Der feste Leibniz-Ausdruck über die 24 Permutationen verwendet die fertigen Antwortintervalle. Die Produkte und die Summe werden vollständig rational ohne Zwischenrundung berechnet. Keine Pivotstrategie oder andere Minorwahl ersetzt dieses Verfahren.

Die Implementationen dürfen Ergebnisse zur Anzeige nach außen kürzen, speichern aber die vollständigen exakten Endpunkte und die verwendeten Matrix-, Norm-, Rest- und Herkunftsdaten. Gezielte negative Kontrollen sind getrennte Implementationskontrollen und dürfen weder die wissenschaftlichen Eingabefälle noch die festgelegte Auswertung verändern.
