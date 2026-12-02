# Strombilanz der gemischten Kette

## Eingaben und Zählung

Das ZIP aus PR #439 ist unverändert enthalten. Die SHA-256-Prüfsumme ist fa5ab62714daad24d8ecac12d33ca718bd3ad1e5b427be2dc9b947f51f7aa76b. Die 58 Einträge werden anhand der vollständigen Mengen P, Q, U und R_e, R_c, R_d abgeglichen. Der Prüfer kontrolliert Eindeutigkeit und Vollständigkeit. Die alten Ereignisse und ihre Beschriftung bleiben fest. Jede der vier Ausgangsanbindungen besitzt 300 geschachtelte Dreierfolgen alter Ideale. PR #439 schloss 1 142 davon aus. Bei der vierten Anbindung schloss bereits die alte Dichtegleichung an Ort 18 alle 300 Fälle aus.

Die acht Randuhren und Randgewichte liegen in den archivierten Intervallen, die positiven inneren Gewichte dürfen frei variieren, und die alten Nullgewichte sind fix. Der zusätzliche Uhrenradius ist 1/1024. Die beiden gekoppelten Linkkoeffizienten und die vier Gerätekorrekturen behalten ihre archivierten Bereiche. Alle neuen Orte liegen strikt nach b. Die gemischte Kette hat die Form b≺e≺c≺d mit w_e=0 und w_c,w_d>0. Die Uhrbilanz am leeren Ort erzwingt für diese Kette ein negatives Vorzeichen des Ausgangsstroms von b. Es gilt daher die bereits bewiesene untere Empfängeruhrwurzel. Der Prüfer konstruiert sie neu und wiederholt die Einengung der alten Dichtegleichungen aus PR #439.

## Vorzeichen der gemeinsamen Uhrbilanz

Für eine Relation i≺j ist der Stromterm Jᵢⱼ=kᵢⱼ wⱼ(Yⱼ−Yᵢ). Die Summe der ausgehenden abzüglich der eingehenden Ströme ist Gᵢ. Für eine stationäre Konfiguration muss Gᵢ an jeder freien Uhr null sein. Beliebige ganzzahlige Zahlen φᵢ auf den freien Uhren, auf dem Rand durch null ergänzt, erfüllen die Identität

```
Σᵢ φᵢ Gᵢ = Σ_{i≺j} (φᵢ−φⱼ) kᵢⱼ wⱼ (Yⱼ−Yᵢ).
```

Setze a₀=Y_e−Y_b, x=Y_c−Y_e und v=Y_d−Y_c. Die rationalen unteren Schranken l₁,l₂,l₃ für diese positiven Abstände folgen aus den alten Uhrordnungen, der leeren Uhrgleichung und den notwendigen Uhrbedingungen an c und d. Die lineare Fourier-Motzkin-Projektion aus PR #439 wird für jeden Einzelfall wiederholt und mit dem archivierten Intervall verglichen. Obergrenzen der drei Abstände werden beim Hauptnachweis nicht benötigt.

Nach Einsetzen von a₀=l₁+z₁, x=l₂+z₂ und v=l₃+z₃ mit zᵢ≥0 ist die gewichtete Uhrbilanz linear in den folgenden nichtnegativen Grössen.

- Eine feste Spalte 1 sammelt alle Terme der acht Randgewichte.
- Weitere Spalten gehören zu jedem frei variierbaren positiven alten Gewicht, den positiven N25-Gewichten und den beiden Gewichten w_c,w_d.
- Fünf Spalten erfassen w_c z₁, w_c z₂, w_d z₁, w_d z₂ und w_d z₃. Die leere Empfangsstelle e trägt als Ziel keinen Stromterm, hat aber als Ausgangsort eine freie Uhrbilanz.

Der Prüfer berechnet jede Spalte einmal aus den expliziten Gᵢ-Zeilen und einmal aus der Kantenformel. Beide Wege müssen für sich allein nichtnegative Untergrenzen liefern. Auf beiden Wegen ist die feste Randspalte C₀ für jeden der 58 Fälle strikt positiv. Rundungsfehler aus Gleitkomma gehen nicht in die Prüfung ein. Die Wahl der ganzzahligen Multiplikatoren erfolgte explorativ mit linearer Optimierung. Der Wiederholungslauf benötigt ausschliesslich die gespeicherten ganzen Zahlen und exakte rationale Arithmetik.

Aus Σ φᵢGᵢ≥C₀ folgt maxᵢ|Gᵢ|≥C₀/Σ|φᵢ|. Die Normierung verhindert, dass eine blosse Vergrösserung der Multiplikatoren die ausgewiesene Schranke aufbläht. Für alle 58 Fälle liegt der nach unten abgesicherte Wert über 0,00024. Für alle 21 Fälle mit U={8,9,10} genügt der einzelne Zeuge Z01. Seine Einsnorm ist 4 509 und seine Randuntergrenze liegt über 99,9373. In dieser Gruppe folgt maxᵢ|Gᵢ|>0,02216. Die Schwellen gelten innerhalb der notwendigen Uhrbereiche und der archivierten Gewichtsnormalisierung. Sie sind ein Residuum der diskreten Gleichungen in rohen Einheiten. Jeder Fall führt seine rationalen Grenzen im Register mit.

## Gegenrechnung an den Endorten

Für die ersten Momente und Dichten an c und d verwenden wir hier nur die eingehenden Terme aus N25. Wähle einen festen rationalen Uhrenursprung o und schreibe u=Y_c−o. Für j=c,d setze

```
Kⱼ = Σ kᵢⱼ,   hⱼ = Σ kᵢⱼ(o−Yᵢ),   pⱼ = 19+Σ kᵢⱼ(o−Yᵢ)²,    i∈N25.
```

Der Beitrag zum ersten Moment bei Uhr o+u ist Kⱼu+hⱼ. Der Dichteanteil ist Kⱼu²+2hⱼu+pⱼ. Der Gewichtsquotient lässt sich durch r=x/(x+v) mit 0<r<1 ausdrücken. Aus G_e folgt w_c/w_d=9/r. Aus G_c folgt K_c u+h_c=−(8+r)x/9. Aus G_d folgt K_d u+h_d+(K_d−8)v−9x=0. Daraus erhält man ohne Umsortierung nach numerischer Grösse der Variablen

```
S=r(8+r),  W=9[(K_d+1)r−(K_d−8)],  L=S K_d+W K_c,
N=−S h_d−W h_c,   E=K_d h_c−K_c h_d,
L u=N,   L x=−9r E,   L v=−9(1−r)E.
```

Für N_d=N−9(1−r)E ist L(Y_d−o)=N_d. Multiplikation der beiden vollständigen Dichtezeilen mit L² liefert die notwendigen Gleichungen

```
K_c N²+2 h_c N L+p_c L²+81r²E²=0,
K_d N_d²+2 h_d N_d L+p_d L²−729E²+81(1−r)²E²=0.
```

Der Prüfer behandelt den ganzen abgeschlossenen Bereich [0,1] als äussere Einschliessung. Nur wenn das Intervall von L die Null ausschliesst, wird durch L dividiert. Sonst werden allein die nennerfreien notwendigen Zeilen ausgewertet. Eine Aufteilung muss beide geschlossenen Hälften vollständig ausschliessen. Mit höchstens acht Halbierungen je Pfad ergibt sich für das Idealtripel (5,5,7) bei jedem der drei verbliebenen Ursprünge ein Zusatzbeweis. Die übrigen 55 bestehen diesen endlichen Test im Sinn eines fehlenden Zusatzbeweises. Ihre Hauptzertifikate gelten unabhängig davon.

## Kontrollen und Reichweite

Ein direkter rationaler Testpunkt je Fall prüft die Übereinstimmung mit den unentwickelten Gᵢ an genau eingesetzten Uhren, Gewichten und Kopplungen. Auf der archivierten schweren N23-Präparation enthalten alle 15 freien Uhrzeilen und alle elf positiven Dichtezeilen die Null. Diese Kontrollen ergänzen die flächendeckenden Intervallschranken. Das Resultat umfasst alle geprüften N28-Anbindungen dieser gemischten Form. Zusätzliche Orte verändern in der Regel die Uhrbilanzen und die verwendeten Projektionen. Eine Aussage über eine längere gemischte Zukunft oder die physische Schalenfläche erfordert eigene Gleichungen und Nachweise.
