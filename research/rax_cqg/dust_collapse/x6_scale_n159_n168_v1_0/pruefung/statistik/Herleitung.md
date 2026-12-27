# N167 · Fluktuationen in einer vollständigen Schicht

[Prüfer](test.py) · [Bruchwerte](Lauf.txt)

Der vorgeschlagene Strom an den drei freien alten Uhren ist in N159 exakt null. Statt einen positiven Mittelwert zu fordern, untersuchen wir eine beobachtbare Modellgrösse an den **neuen** Spitzen, vor jeder Weitergabe. In den Einheiten s=z²/4096 gilt für die Abweichung von der mittleren Last der drei Profile

    D = R_e/s − 45 = 4(i+j−14).

D bezeichnet hier eine zentrierte Last, keine Intervallsumme, Energie oder Raumzeitkomponente. Der Bezugswert 45 wurde aus den bekannten Profilen gewählt. Die Summe ist konstruktionsbedingt null. Die Rechnung ist rückblickend bedingt auf I, II oder III. Nach N166 sind innerhalb eines solchen Profils alle Geburtsfolgen gleich wahrscheinlich. Das entspricht einer zufälligen Permutation der 18 indizierten Spitzen, da jede Elternfolge gleich viele Vertauschungen gleicher Typen erlaubt. Die Folge ist keine Messung physischer Zeit.

## Zwei Schätzer

Jede Position hat Mittel null und Varianz v=64/3. Wegen der festen Gesamtsumme ist die Kovarianz zweier verschiedener Positionen −v/17. Für k geborene Spitzen folgt durch Ausmultiplizieren

    A_k = Σ_{r≤k} D_r / (23+k),    Var(A_k) = v k(18−k) / [17(23+k)²].
    B_k = Σ_{r≤k} h_r D_r,   h_r=1/(23+r),
    Var(B_k) = v [18 Σ_{r≤k} h_r² − (Σ_{r≤k} h_r)²]/17.

A₁₈ ist null für jede Reihenfolge. B₁₈ hat nach striktem Cauchy-Schwarz positive Varianz. Vertauschen benachbarter Werte a,b an r,r+1 ändert die Summe um (a−b)(h_r−h_{r+1}) bis auf das Vorzeichen. Daher maximiert die absteigende Reihenfolge den Wert. Für I und II ist die maximale positive Teilsumme der D gleich 32, für III gleich 24. Die Ergebnisse zeigen eine Ordnungsabhängigkeit des zweiten Schätzers bereits am untersuchten Datensatz.

**Was trennt die Varianten?** Beide Varianzen sind für jedes k und jede Mischung der drei Klassen gleich. Das vierte Moment einer Position beträgt für I und II 1024 und für III 4096/3. Eine solche Einzelstatistik kann I und II auch mit beliebig vielen Wiederholungen nicht trennen, da sogar ihre vollständigen D-Multimengen übereinstimmen. Das Programm prüft alle 2¹⁸ Teilmengen je Profil und die gemischten Terme der gewichteten Summe.

## Grenzkontrolle und Einheiten

Wiederholt man künstlich vollständige Schichten mit denselben Profilen, bleiben die kumulierten Teilsummen betragsmässig ≤32. Der Betrag von A ist dann beschränkt durch 32/(23+k), also O(1/k), unabhängig von der Reihenfolge. Bei unabhängigen, zentrierten Ziehungen mit Zurücklegen und gleicher Varianz wäre die Standardabweichung √(kv)/(23+k). Die gewichtete Summe B hat dann Varianz v Σ h_r² mit positivem endlichen Grenzwert. Das sind verschiedene Kontrollensembles, keine Fortsetzung der X6-Geometrie.

Für eine kosmologische Interpretation fehlen ein physisches Vierervolumen, ein Massstab und ein Energie-Impuls-Tensor. Bei G_{μν}+Λg_{μν}=κT_{μν}, κ=8πG/c⁴ konstant, müsste die Einsform J_ν=∇^μT_{μν} die Gleichung dΛ=κJ erfüllen. Lokal ist dJ=0 erforderlich, global müssen alle Perioden verschwinden. [Josset, Perez und Sudarsky, 2017, Gl. 5](https://arxiv.org/pdf/1604.04183). Die skalare Abweichung erfüllt keine solche Zuordnung aus sich heraus. Eine andere Reihenfolge unvergleichbarer Ereignisse darf ohne zusätzliche physische Zeitordnung keinen anderen Endskalar ergeben.

Auch steigende Geburtszahlen würden keine beschleunigte Expansion belegen. Bei konstanter physischer Viererdichte in einer festen mitbewegten Zelle gilt im externen homogenen Vergleich d⟨N⟩/dt proportional zu a³. Schon der lineare Skalenfaktor a=t liefert positive zweite Ableitung der Anzahl bei verschwindender Beschleunigung des Skalenfaktors. Kontinuumsprojektion und kosmologische Prognose NOT_RUN. Im Modellvertrag bleibt Λ=0.
