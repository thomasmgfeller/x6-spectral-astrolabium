# CST-DUST — Signiertes Wirkungsfluss-No-go und positiver Referenzmarker (N25/N26)

**Stand 10. Dezember 2026.** Gültig nur für die 32 unveränderten archivierten Intervallboxen der beiden endlichen Posets N25/N26 und die dort gespeicherte stationäre Modellwirkung. Kein Nachweis einer positiven physikalischen Staubwirkung, keiner P3-Massenladung und keiner materiellen Fläche.

## 1. Was aus den Originalgleichungen folgt

Sei `(C, ≺)` eine endliche kausale Halbordnung; `k_ij` sind die *originalen*, rationalen Wirkungskopplungen auf vergleichbaren Paaren. Mit Uhr `y` und Gewichten `w` ist der untersuchte stationäre Wirkungsrepräsentant

\[
S_C(y,w)=19\sum_jw_j+\sum_{i\prec j}k_{ij}w_j(y_j-y_i)^2.
\]

Die Variation einer gemeinsamen Uhrverschiebung liefert den orientierten **signierten** Paarstrom

\[
J_{ij}=k_{ij}w_j(y_j-y_i),\qquad
F_i=\sum_{j:i\prec j}J_{ij}-\sum_{h:h\prec i}J_{hi},
\qquad \partial_{y_i}S=-2F_i.
\]

Für ein nach unten abgeschlossenes Ordnungsideal `I` gilt die kombinatorische Schnittidentität

\[
\Phi_J(I)=\sum_{i\in I,j\notin I}J_{ij}=\sum_{i\in I}F_i.
\]

Sie gilt off shell. `F_i=0` ist nur für die freien (nicht festgehaltenen) Uhrvariablen erzwungen. Deshalb muss der Wirkungsstrom durch *beliebige* Schnitte nicht dieselbe Ladung tragen. Gerade an festgehaltenen Uhren können Randreaktionen auftreten.

## 2. Etikettierungsinvariante Höhenschnitte

Definiere die Höhe eines Ereignisses intrinsisch als

\[
h(v)=\max\{\ell:\;x_0\prec x_1\prec\cdots\prec x_\ell=v\};\quad h(v)=0\;\text{für minimale Ereignisse}.
\]

Dann ist `I_k = {v : h(v)<k}` ein Ordnungsideal, ohne Bezug auf die ursprünglichen Datei-IDs. Ein kausaler Isomorphismus transportiert `I_k` nach `I'_k`, und der vollständig mittransportierte Paarstrom hat denselben Zahlenwert `Φ_J(I_k)`.

**Exakte Ergebniseinschlüsse:** Die Rechnung nimmt die durch die Vorstudie festgelegten rationalen Intervalle der *Original*-Uhren und Gewichte unverändert; sie ersetzt sie nicht durch deren Mittelpunkte. Jede Intervallgrenze ist nach aussen eingeschlossen. Alle 32 Fälle erfüllen die folgenden bewusst etwas abgeschwächten *einheitlichen rationalen* Schranken:

\[
\boxed{\Phi_J(I_1)>8259/10000>0},
\qquad
\boxed{\Phi_J(I_4)<-53/5000<0},
\qquad
\boxed{\Phi_J(I_{11})<-293/10000<0}.
\]

Die tatsächlichen 96 Intervallpaare sind in `results/Analyse.json` als exakte `Fraction`-Strings enthalten. `I_4` besteht in beiden Posets gerade aus dem frühen viergliedrigen Kragen `{0,1,2,3}`; `I_11` enthält alle ausser dem oberen maximalen Ereignis `10`. Diese Gleichsetzung nennt nur Original-IDs *nach* der intrinsischen Auswahl.

In jedem Fall lautet die vollständige Folge der zwölf Höhenschnitt-Vorzeichen

`+ + + − − − − − − + − 0`.

Also insgesamt 128 strikt positive, 224 strikt negative und 32 identisch verschwindende Höhenschnittflüsse. Für die Schnittwerte `I_1` und `I_11` stimmen die neu berechneten **exakten rationalen Endpunkte** zusätzlich mit dem vorangegangenen, unveränderten `VORSTUDIE_stromregister.json` überein.

## 3. Ausschlusssatz für positive Fluss-Umverteilung

**Satz (endliches Signatur-No-go, bedingt auf den 32 Archivboxen):** Es gibt auf einem der beiden Posets zu keiner der untersuchten archivierten stationären Lösungen einen überall nichtnegativen, kausal vorwärtsgerichteten Paar- oder Linkstrom `f` und eine **einzige feste von null verschiedene** Einheitenkonstante `α`, sodass für **alle** Ordnungsideale zugleich

\[
\Phi_f(I)=\alpha\,\Phi_J(I)
\]

gilt.

**Beweis:** Für jeden nichtnegativen gerichteten Strom ist jeder Summand in `Φ_f(I)` nichtnegativ: Ein Ordnungsideal besitzt keine vom Äusseren ins Innere gerichteten kausalen Kanten. Damit gilt `Φ_f(I)≥0`. Ist `α>0`, verletzt die strikt negative Ladung an `I_4` diese Voraussetzung. Ist `α<0`, verletzt die strikt positive Ladung an `I_1` diese Voraussetzung. `α=0` trägt keinerlei Information über den Wirkungsstrom und ist ausgeschlossen. Damit ist die Aussage für jede archivierte Box bewiesen. □

Dies gilt sogar bei beliebiger Umverteilung über die **transitive** Kausalrelation, nicht nur über unmittelbare Links. Es schliesst nicht aus, dass ein *anderer* physikalisch hergeleiteter positiver Materiestrom existiert. Ein solcher Strom müsste eine andere, unabhängig begründete Stromquelle, andere Ladungsdefinition oder zusätzliche physikalische Daten besitzen; er kann nicht aus einer blossen Umorientierung des bestehenden `J` mit unberührten Schnittwerten entstehen.

## 4. Bedingter positiver Referenztransport auf demselben Poset

Als **separater Kontrollversuch** (nicht aus `S_C` abgeleitet) wird eine positive Gesamtladung `M` extern vorgegeben. Beide Posets besitzen genau eine minimale Quelle `s`; unter den zwei maximalen Ereignissen besitzt genau ein Ziel `t` die grösste Anzahl kausaler Vorläufer. Dieser Auswahlmechanismus ist intrinsisch, auch wenn die identifizierten Rollen in der Originaldatei die Indizes `s=0`, `t=10` tragen.

Sei `L` die transitive Reduktion (Hasse-Links) und `\mathcal P` die Menge aller gerichteten Linkpfade von `s` nach `t`. In beiden Geometrien gilt **`|\mathcal P|=13`**. Für ein direktes Link `e=(u,v)` setze

\[
f^M_{uv}=\frac{M}{|\mathcal P|}\#\{p\in\mathcal P:e\in p\}.
\]

Für jedes `M≥0` ist `f^M≥0`. Jeder der 13 Pfade hat an jeder inneren Station genau einen Eingang und Ausgang, deshalb

\[
\operatorname{div}f^M(v)=M\mathbf 1_{v=s}-M\mathbf1_{v=t}.
\]

Für jedes Ordnungsideal, das `s`, nicht aber `t` enthält, gilt exakt `Φ_f(I)=M`. Für andere Ideale gilt die übliche Quellen-/Senkenbilanz. Die Formel ist äquivalent zur dynamischen Wegzählung `f=M·P(s,u)P(v,t)/P(s,t)` und trägt keine willkürliche Umetikettierung. Sie bleibt unter allen Graphisomorphismen invariant.

**Ausgeführte rein mathematische Kontrollen:** `M=0` (Nullmarker), `M=1/4`, `M=4` auf N25 und N26; je 13 Pfade, 33 bei positiver Ladung benutzte Hasse-Links, lokale Bilanz an jedem Ereignis, unveränderliche Schnittmasse, zwei unabhängig programmierte Routenrechnungen und 256 deterministische willkürliche Umetikettierungen. Die 32 stationären Archivboxen sind für die Konstruktion nicht nötig, weil die Markerlösung nur von der Ordnung und der externen Ladung abhängt. Gerade das zeigt ihre physikalische Unbestimmtheit durch `S_C`.

## 5. Keine physikalische Massenaussage

Der markierte Transport stellt die mathematische Konsistenz von **vorgegebener** positiver Ladung mit derselben kausalen Ordnung dar. Er liefert **keine physikalische Normierung**, keine Herleitung der Ladung aus der früheren Wirkung und keine gemeinsame Anfangspräparation von Materie, Uhr und Geometrie. Die Nullmarker-Lösung `M=0` ist ein algebraischer Kontrollsektor, keine stationäre Vakuumlösung der ursprünglichen Wirkung. Weder die Ereigniszahl noch die Linkzählung bestimmt eine zweidimensionale Stauboberfläche `A_phys`. Auch `M=1/4` und `M=4` sind hier nur extern eingesetzte Vergleichszahlen, keine gemessenen CST-Massensektoren.

Der positive Referenztransport ähnelt dem im Projekt bereits am N15-Träger dokumentierten *markierten Strom*, etwa `material_current_surface_v0_1`. Die neue Aussage ist der **exakte Vorzeichen-Ausschluss am N25/N26-Wirkungsstrom** und dessen Vergleich mit einem unabhängigen positiven Marker **auf genau denselben Posets**. Sie ist nicht die erstmalige Erfindung eines positiven Markerstroms.

## 6. Physikalischer Anschluss

Die frühere Kandidatenwirkung `CST-DUST-KG-MIN-v0.1` formuliert explizit einen **endlichen Modellkandidaten** und den Zielgrenzfall relativistischer Staubwirkung; sie belegt keine einzigartige physikalische diskrete Staubdynamik. Der Brown–Kuchař-Referenzstaub beschreibt im Kontinuum durch zusätzliche Staubreferenzfelder und Dichtevariationen die relativistische Strömung; ein entsprechender Positivitäts-/Normierungsbeweis auf den hiesigen N25/N26-Daten fehlt.

Für einen physikalischen Anschluss sind erforderlich: (i) klar deklarierte Staubwirkung oder unabhängig kalibrierte Bilanzregel, (ii) eigenständige positive und einheitlich normierte Masseladung, (iii) korrekte Variations- und Randterme, (iv) physikalisch statt nur kombinatorisch begründete materielle Schnitte und Flächen, (v) zwei echte Massen/Dichten aus **derselben** Präparation und (vi) eigener Rang- und Fehlernachweis der gebauten Observablen. Siehe `ANSCHLUSSVERTRAG.md`.

**Stand:** `ACTION_CUT_SIGN_NO_GO=PASS`, `POSITIVE_REFERENCE_MARKER=CONDITIONAL_TEST_PASS`, `J_DUST=NOT_DERIVED`, `M_phys=NOT_DERIVED`, `A_phys=NOT_DERIVED`, `P3=HOLD`, acht Pilotradien und 60 P3-Checkpoints `NOT_RUN`. Keine Singularitäts-/Bounce-Aussage.
