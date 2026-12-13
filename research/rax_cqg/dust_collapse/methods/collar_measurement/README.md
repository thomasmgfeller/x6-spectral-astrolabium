# Wie genau lässt sich die äusserste Staubschale messen?

**Methodenergänzung vom 3. Dezember 2026.** Der veröffentlichte Ein-Dicken-Versuch berücksichtigt Poisson-Rauschen, die unabhängige Eichzählung, Taktfehler, radiale Drift und die zeitliche Änderung des Radius unter den geprüften Voraussetzungen. Seine 5 % sind ein **Präzisionsziel für die Fläche**. Die 95 % bezeichnen die statistische Überdeckung der neun Referenzflächen pro Serie. Für die Kombination mehrerer Dicken braucht es ein neues Fehlerbudget. Die unten geprüften Teile liefern noch keinen Flächenwert auf einer dynamischen N23-Historie. P3 steht auf **HOLD**, acht Pilotradien und 60 Prüfpunkte auf **NOT_RUN**. [Ein-Dicken-Versuch](../../schalenflaeche_aus_zaehlungen_v0_1/README.md) · [Physischer Messvertrag](../../p3_schritt_3_flaeche_der_stauboberflaeche_v0_1/README.md)

**Ausgeführter Folgeversuch.** 96 vierdimensionale Punktwolken verbinden auf derselben Historie Materialspur, Echo, Winkelmeldungen und Kragenzählung. [Ergebnisse des gemeinsamen Blindversuchs](../joint_shell_trial/README.md)

## 1. Was beim Extrapolieren mit dem Zählfehler geschieht

Fest vorgegeben seien ein gemeinsames Zeitfenster der Dauer $D$, die Intensität $\rho$, vollständige Winkelerfassung und geschachtelte, unabhängig von der Punktwolke definierte Streifen der Eigendicken $h_i$. Für diese Referenzmessung sind die Dicken zeitlich konstant. Sei $N_i$ die Zahl im ganzen Streifen und $\mu_i=\rho V_i$ ihr Erwartungswert. Die relative Standardabweichung der Zählung ist $1/\sqrt{\mu_i}$. Bei kleinen Zahlen braucht man auch für null beobachtete Ereignisse ein gültiges Intervall. Das Raumzeitvolumen $V_i$ ist hier die Exposition des Prozesses.

Für $h_i\le h_j$ besteht $N_j$ aus $N_i$ und einem davon unabhängigen Poisson-Zuwachs. Für $Q_i=N_i/(\rho D h_i)$ gilt daher

$$
\operatorname{Cov}(Q_i,Q_j)=\frac{\mu_i}{(\rho D)^2h_ih_j}.
$$

Für einen lokal konstanten Flächenquerschnitt $A$ sind die folgenden Varianzfaktoren exakt. Die Einheit ist $\operatorname{Var}Q(h)=A/(\rho D h)$. Alle Messungen verwenden dieselbe Punktwolke und dasselbe äussere Fenster. Die Vier-Dicken-Schätzer verwenden $h/4,h/2,3h/4,h$. Verallgemeinerte kleinste Quadrate (GLS) verwendet die vollständige Kovarianzmatrix.

| Flächenschätzer | Gewichte auf den vier kumulativen $Q_i$ | Varianzfaktor |
|---|---|---:|
| Einfache Messung bei $h$ | $(0,0,0,1)$ | 1 |
| Zwei-Punkt-Extrapolation | $(0,2,0,-1)$ | 5 |
| Linearer GLS-Achsenabschnitt | $(2,4,6,-7)/5$ | $21/5$ |
| Quadratischer GLS-Achsenabschnitt | $(26,12,-42,19)/15$ | $509/45$ |

Der quadratische Fit minimiert unter dieser Kovarianz die Varianz unter *linearen*, für alle quadratischen Mittelprofile unverzerrten Schätzern. Er hat rund das 11,31-Fache der Ein-Dicken-Varianz. Bei einer ruhenden Kugel auf flachem Schnitt ist $\mathbb E Q(h)/A=1-h/R+h^2/(3R^2)$. Die Zwei-Punkt-Kombination hebt den linearen Fehler auf. Bei $h/R=1/20$ lauten die relativen **geometrischen** Fehler der einfachen Messung, der Zwei-Punkt-Kombination und des quadratischen Fits genau $-59/1200,-1/2400,0$. Die zuvor genannten 0,042 % bezogen sich auf den Betrag des zweiten dieser Fehler. [Exakte Rechnung](nested_collars.py)

**Vier Dicken allein bestimmen den Achsenabschnitt für allgemeine glatte Geometrien nicht.** In normierten Längeneinheiten setze $F(u)=u\prod_i(1-u/h_i)$. Die Profile $S_0(u)=1$ und $S_1(u)=1+\delta F'(u)$ haben für genügend kleines positives $\delta$ positive Flächenquerschnitte und exakt gleiche Volumina in allen vier Ringen. Am Rand gilt $S_1(0)=1+\delta$. Der Prüfer konstruiert das Beispiel rational. Für eine gekrümmte oder bewegte Schale verlangt eine garantierte Flächenschranke zusätzliche räumliche und zeitliche Regularitätsgrenzen.

### Ein eigenes 95-%-Intervall für den quadratischen Schätzer

Der numerische Referenzlauf verwendet $R=20$, $h=D=1$ und vier **disjunkte** Poisson-Ringzählungen. Er setzt die wahre statisch-quadratische Mittelwertform, volle Sicht, bekannte Intensität, Dauer und Dicken voraus. Für jede Ringintensität bildet der Leser ein zweiseitiges Garwood-Intervall auf Niveau $1-0{,}05/4$ und projiziert deren gemeinsames Rechteck vorzeichenrichtig auf den Achsenabschnitt. Bonferroni sichert bei diesen Voraussetzungen mindestens 95 % Überdeckung pro Flächenintervall. Quantile werden numerisch ausgewertet. Der Sollwert geht erst in die Bewertung ein. Es werden nur die Ringzählungen gezogen, keine räumlichen Punktlagen oder Hasse-Graphen.

| Erwartete Zählung im ebenen Vergleichsstreifen $\rho A D h$ | Sollfläche im Intervall | Ganzes Intervall im Band $[0{,}95A,1{,}05A]$ |
|---:|---:|---:|
| 1 024 | 256/256 | 0/256 |
| 16 384 | 256/256 | 0/256 |
| 262 144 | 256/256 | 256/256 |

Die Budgetzahlen beziehen sich hier auf einen **ebenen Vergleichsstreifen**. Im älteren Versuch waren es erwartete Zählungen eines separaten Eichvolumens. Die beobachteten Häufigkeiten beider Versuche sind keine universellen Mindestdichten. In einer bewegten Präparation können die Dicken selbst unsicher und miteinander korreliert sein. Dann müssen dieselben zulässigen Uhren, Expositionen, Breiten und Modellreste gemeinsam durch die Intervallrechnung geführt werden. Bei datenabhängiger Gebietswahl muss auch die Auswahl modelliert oder mit unabhängigen Daten bestimmt werden. [Numerischer Lauf](nested_precision.py) · [Garwood, *Fiducial limits for the Poisson distribution*](https://doi.org/10.1093/biomet/28.3-4.437)

## 2. Woher die Radardicke kommt

**Bisheriges Verfahren.** Der Kontrollgenerator wählt einen markierten äusseren Sender und einen inneren sofort antwortenden Reflektor. Er berechnet in der vorgegebenen Metrik die zwei radialen Nullwege und die Umlaufzeit, einschliesslich einer Gegenrechnung per numerischer Integration. Der Leser erhält die beiden Materialkennungen, dieselbe Schnittkennung, den vorgegebenen Pfad $[a,b,a]$ und die quantisierte Umlaufzeit. Die Information «Vollkugel» ist ebenfalls Eingabe. Der veröffentlichte Code extrahiert aus einer unmarkierten Kausalordnung weder einen Lichtstrahl noch eine Reflexion. [Generator](../../schalenflaeche_aus_zaehlungen_v0_1/geometrie.py) · [Format und Taktprüfung](../../schalenflaeche_aus_zaehlungen_v0_1/auslese.py) · [Fehlerhülle](../../schalenflaeche_aus_zaehlungen_v0_1/Herleitung.md)

**Ausleseregel für eine Ordnung mit Pulsaufzeichnungen.** Für eine Pulskennung muss genau je eine Aufzeichnung für Sendung $s$, sofortige Reflexion $e$ und Empfang $r$ vorliegen. Gerätezuteilung, Pulsherkunft und gemeinsame Präparation müssen gesichert sein. Der Leser prüft $s\prec e\prec r$ und liest die geeichten Eigenzeitwerte derselben Senderuhr bei $s$ und $r$. In Einheiten $c=1$ beträgt die Radardistanz $(\tau_r-\tau_s)/2$. Die Ordnung prüft die kausale Verträglichkeit. Der apparative Nachweis, dass das registrierte Signal tatsächlich den vorgeschriebenen radialen Weg nahm, bleibt eine Voraussetzung. Eine nicht kalibrierte Antwortverzögerung oder ein mehrdeutiges Echo sperrt die Zuordnung. Bei bewegtem Rand ist die Radardistanz nur über kontrollierte Drift mit einer Eigendicke auf dem Staubzeitschnitt verknüpft. Im Archiv gilt bei Umlaufzeit $d$ und $|\partial_T\log L|\leq\lambda$ die Hülle $e^{-\lambda D}d/2\le h(T)\le e^{\lambda D}d/2$ zuzüglich Taktunsicherheit. [Perlick zum Radarverfahren](https://arxiv.org/abs/0708.0170)

Die neue Kontrolle enthält zwei künstlich präparierte endliche Minkowski-Ordnungen. Beide liefern dieselbe abgelesene Radardistanz $1/64$, obwohl ihre längsten Ketten zwischen Sendung und Empfang drei bzw. fünf Ereignisse enthalten. Die beabsichtigten Nullbeziehungen sind gezielt eingesetzte Geräteereignisse. Der Leser sieht nur Ordnung und Geräteeinträge. Fehlende, doppelte, falsch zugeordnete oder kausal unvereinbare Reflexionen bleiben offen. Die Länge der längsten Kette ist eine eigene Messgrösse. Nach modell- und dichteabhängiger Eichung kann sie die maximale zeitartige Distanz zwischen zwei vergleichbaren Ereignissen schätzen. Sie liefert keine Reflexionskennung und im Allgemeinen auch nicht die Eigenzeit einer vorgegebenen beschleunigten Senderbahn. [Ausführbarer Echotest](echo_records.py) · [Rideout und Wallden](https://arxiv.org/abs/0810.1768)

## 3. Ein fehlender Keil und die Grenzen eines Winkelnachweises

Ein Schnitt der zeitartigen materiellen Weltfläche bei gleicher Staubeigenzeit ist raumartig. Auf einer exakten Schnittantikette gibt es zwischen den Schnittpunkten keine kausalen Links. Aussagen über die Topologie aus einer verdickten Umgebung erfordern zusätzliche Skalen- und Stichprobenannahmen. Eine beobachtete sphärische Topologie wäre auch noch kein Beleg für eine räumlich gleichmässige Erfassung aller Ereignisse. [Major, Rideout und Surya](https://arxiv.org/abs/0902.0434)

**Blinder Kontrolllauf.** Die vorab vereinbarte Apparatur umfasst 14 geeichte Richtungen auf derselben runden Schale, nämlich sechs Achsenrichtungen und acht normierte Würfelecken. Der Leser erhält pro Kennung einen Treffer, einen bestätigten Nichttreffer oder eine offene Meldung. Ein bestätigter Nichttreffer setzt belegte Auslösung, funktionierenden Empfänger, abgelaufenes Empfangsfenster und dieselbe für die Zählung wirksame Maske als einzige Verlustquelle voraus.

Für jede Einheitsrichtung $v$ sind die besten Skalarprodukte mit einer Achse und einer Ecke $a=\max_i|v_i|$ und $b=\|v\|_1/\sqrt3$. Wegen $ab\ge1/\sqrt3$ liegt wenigstens eine Quelle innerhalb von $\arccos(3^{-1/4})\le40{,}551^\circ$. Ein fehlender offener Längengradkeil von $90^\circ$ hat ein Viertel der Kugelfläche und enthält um seine Mitte eine offene Kappe vom Radius $45^\circ$. Bei jeder Orientierung liegt also mindestens eine Quelle sicher im fehlenden Gebiet. Das Argument gilt auch bei einem gemeinsamen oberen Winkelfehler pro Marke strikt unter der verbleibenden Reserve von rund $4{,}4497^\circ$, sofern die übrigen Voraussetzungen erfüllt sind.

Der Zahlenlauf fand in 272 Drehungen jeweils zwei bis vier bestätigte Nichttreffer. Bei positiven Rückmeldungen aller 14 Quellen darf der Leser «vollständig innerhalb der Modellklasse» ausgeben, **wenn vorab nur Vollsicht oder dieser Keil zugelassen sind**. Fehlen die negativen Rückmeldungen, ist «unbestimmt» eine zulässige konservative Antwort. Für allgemeine Masken ist die Trennung unmöglich. Das offene Breitenband $1/32<z<17/32$ hat auf der Einheitskugel exakt ein Viertel ihrer Fläche und enthält keine der 14 Richtungen. Beide Welten liefern dieselben 14 Treffer. Im offenen Maskenmodell meldet der Leser in beiden Fällen «nicht bestimmbar». Das ist ein Test der Geräteinformation. Eine Rekonstruktion der Schalentopologie aus einer rohen Ordnung ist weiterhin offen. [Blindleser und Keilgenerator](wedge_records.py) · [Frühere Viermarkenprüfung für eine andere Kappenklasse](../../vier_materialmarken_und_kappenpruefung_v0_1/README.md)

## 4. Der N23-Test für die äusserste materielle Grenze

Die archivierte Ordnung besitzt 161 strikte Paare und 35 Hasse-Links. Die maximalen Ereignisse **10 und 21** haben beide ein leeres striktes Zukunftsgebiet und null ausgehende Links. Damit fehlen bei 21 die Ereignispaare für einen Ordnungsanteil und der obere Anker für ein Alexandrov-Intervall. Eine Wachstumsrate benötigt ausserdem eine definierte Familie vergleichbarer Gebiete sowie eine geeichte Skala. Auf den vorbereiteten Erweiterungen zu $N=25,28,100,1000$ hat 21 genau 2, 5, 77 bzw. 977 ausgehende Links zu paarweise unvergleichbaren **Nullgewichten**. Sämtliche alten Felder bleiben erhalten. Die blossen Zukunftszahlen unterscheiden daher zuverlässig verschiedene Empfängeranbauten, ohne eine materielle Fortsetzung nachzuweisen. [N23-Prüfer](n23_future.py) · [Archivierte Vorbereitung](../../p3_schritt_3_flaeche_der_stauboberflaeche_v0_1/README.md)

Staubdichte und geometrische Sprinklingsdichte sind verschiedene Grössen. Im vierdimensionalen Kontinuum kann auf beiden Seiten eines zeitartigen Materierands die gleiche Raumzeitdimension gelten. Eine Myrheim–Meyer-Auswertung in geeigneten Raumzeitintervallen kann als Geometriekontrolle dienen. Ein Dimensionssprung ist keine allgemeine Bedingung für einen Staubrand. Im archivierten geometrischen Gegenpaar ist die gleiche Ordnung sogar mit einem Rand durch 21 und mit einer Lage von 21 strikt im Inneren verträglich. Die 22 übrigen Materialseitenmeldungen stimmen überein. «Äusserste» verlangt globale Information im untersuchten Bereich, insbesondere zeitlich fortgeführte Materialidentität, nach aussen erfasste Materie- und Vakuumgebiete und eine unabhängige Absicherung gegen weiter aussen liegende Materie. [Seitenmessung und Gegenpaar](../../p3_ereignis_21_fortsetzung_und_materialgrenze_v0_1/Herleitung.md) · [Surya, Kinematik der Causal Set Theory](https://arxiv.org/abs/1903.11544)

## Wiederholen

Die folgenden Aufrufe starten im Wurzelverzeichnis des Repositorys.

```sh
checks=research/rax_cqg/dust_collapse/methods/collar_measurement
python3 -B "$checks/nested_collars.py"
python3 -B "$checks/nested_precision.py"
python3 -B "$checks/echo_records.py"
python3 -B "$checks/wedge_records.py"
python3 -B "$checks/n23_future.py"
```

Für die Bruch- und Ordnungsrechnungen genügt Python ab 3.10 mit Standardbibliothek. Der numerische Ringversuch verwendet NumPy und SciPy, Referenzlauf mit Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 und festem PCG64-Startwert 240312. Alle fünf Kontrollen behandeln Teilfragen. Für die physische Auslese muss ein blinder Leser in einer neuen, ausreichend aufgelösten vierdimensionalen Historie auf derselben Präparation die materielle Schale, gültige Pulsaufzeichnungen, kalibrierte Streifenzugehörigkeit und Winkelabdeckung gemeinsam belegen. Wie oft er bei fehlender Information eine falsche Freigabe erteilt, gehört neben Präzision und Überdeckung in diesen Test.
