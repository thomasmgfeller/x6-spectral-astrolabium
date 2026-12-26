# N58 · Was erzwingt die Wirkung?

## Auswahl bei der Vorbereitung von N53

Wir verwenden die gemeinsame Kinderzeit 64, sechs Arme und die Reaktionsgleichungen der vorigen Studie. Dort ist bei zwei Wiederholungen der ersten Lücke und der vorgegebenen Strangform unter allen 4’599 Gruppen nur das Armprofil 112222 zulässig. Seine Gradsumme 10 entspricht fünf Kindern. Die Auswahl unter den 465 Einbettungen dieses Profils folgt daraus nicht.

Jeder zulässige Strang trägt bei der vierten Schicht einzeln null zu jeder Kinderreaktion bei. Zwischen den Strängen gibt es keine vergleichbaren Ereignisse. Ein Ort eines anderen Strangs liegt in keinem der neuen Kopplungsintervalle. Damit bleibt jeder Teilbestand zulässig, solange die 25 Randreaktionen und die vier offenen Reaktionen je Strang mitgeführt werden dürfen. Diese Lasten können sich beim Entfernen eines Strangs ändern.

Jedes Kind gehört mindestens 21 Gruppen an. Auch bei Weglassen einer beliebigen einzelnen Gruppe bleiben alle neun Kinder beteiligt. Zwei unter Umbenennung invariante Regeln sind „alle passenden Gruppen“ und „alle passenden Gruppen mit fünf verschiedenen Armpaaren“. In Klasse 4 liefern sie 45 bzw. 36 Stränge. Die zweite Regel kann in Klasse 1 leer bleiben. Wer volle Überdeckung fordert, kann bei drohender Lücke auf alle Gruppen zurückgreifen. In Klasse 4 bleibt die Überdeckung erhalten, da dort mindestens 24 Gruppen je Kind vorhanden sind und nur neun entfallen. Diese Alternativen illustrieren Freiheit der Konstruktion, keine aus der Wirkung gewonnene Wahrscheinlichkeit.

## Gruppengrösse bei geänderter Vorbereitung der offenen Uhren

Setze H=19/3528 und C=(1,−9,16,−8), danach null. Für die Zeiten z relativ zu 64 gilt für jede neue Spalte

    w(z) = (531 + H Σ c(z−z_i)²)/4096.

Bei der ersten Spalte setzen wir die Uhrenableitung bei Entstehung null. Das ergibt d=Σ c z_i / Σ c. Bei der vierten Spalte fordern wir an jedem ausgewählten Kind

    f(z) = d w₁ − 9 a d w₂ + 16 b d w₃ − 8 z w(z) = 0.

Die drei Vorgängerzeiten sind d, a d, b d. Dasselbe f gilt für jedes ausgewählte Kind. Die übrigen erhalten keinen Beitrag. Die quadratische Gewichtsregel, der Start und die Armpräparation bleiben unverändert. Das Raster ändert die zwei danach eingefügten Abstände. Es dient der Suche nach Gegenbeispielen.

Jedes Profil mit positivem d durchläuft das Raster bis zum ersten Treffer. Für z prüfen wir 24 aufeinanderfolgende Intervalle der Länge d/4 ab b d. Ein Vorzeichenwechsel mit 170 rationalen Halbierungen und eine Schranke für die Variation von w sichern eine zulässige Nullstelle. Für z und z' in [l,r] ist |w(z)−w(z')| höchstens H(r−l) Σ |c|(2r+2|z_i|)/4096. Die Suche beansprucht keine Vollständigkeit. Der spätere Test der Trefferliste dient nur der Regression.

Die fünf Gegenbeispiele ausserhalb der Fünfergrösse verwenden bereits a=5/4 und b=3/2. Für 2, 3, 4, 6 und 7 Kinder ergeben sich als vierte Zeiten relativ zu 64 ungefähr 50,88617, 16,67631, 10,44209, 9,37785 und 12,75155. Beim Paar sind es die Kinder mit Indizes 3 und 5 ab null in Klasse 2. Die ersten drei Zeiten relativ zu 64 sind 18, 22,5 und 27.

Das Programm rekonstruiert für jeden Zeugen die Ordnung aus den direkten Vorgängern. Es zählt Zwischenorte und berechnet für jedes Paar i vor j mit Beitrag w_j c (u_j−u_i) diesen Wert positiv bei i und negativ bei j. Damit bestehen die Summenbilanz und Σ u_i p_i = −Σ w_j c (u_j−u_i)² exakt am rationalen Näherungswert. Alle freien Gewichtsableitungen verschwinden dort exakt, die Kinderreste liegen unter 10⁻⁴⁰. Die Vorzeichenklammer beweist die Existenz einer echten Lösung. Lauf.txt listet die 25 vorbereiteten, neun freigegebenen und vier offenen Reaktionen in dieser Reihenfolge. Die früheren Randreaktionen werden nicht festgehalten. Eine geschlossene Dynamik für alle Orte folgt daraus nicht.

Schon eine Viertelung der beiden wiederholten Abstände lässt andere Gruppengrössen zu. Die Fünferbedingung hängt von der Anlaufregel ab.
