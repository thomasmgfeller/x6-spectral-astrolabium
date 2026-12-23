from pathlib import Path
import sys
root=Path(__file__).resolve().parent
pages=[]
git='https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/343258decaf75b0b01c490deafa396aa85b424ba/'
lab=git+'experiments/photonic-two-qubit/'
def page(name,title,sub,body):
    n=len(pages)+1
    pages.append(f"""<section id="s{n}"><header><b>X6-QGC-03</b><span>MTP-P0 &nbsp; / &nbsp; {name}</span><b>{n:02d}</b></header><article>
    <h1>{title}</h1><p class="intro">{sub}</p>{body}</article>
    <footer><a href="#s1">X6 · Spectral Astrolabium</a><span>23.12.2026 &nbsp; / &nbsp; P3 HOLD</span></footer></section>""")
def table(z,cls=''):
    def row(x,t):return '<tr>'+''.join(f'<{t}>{v}</{t}>' for v in x.split('|'))+'</tr>'
    h,*b=z.strip().splitlines()
    return f'<div class="scroll"><table class="{cls}"><thead>'+row(h,'th')+'</thead><tbody>'+''.join(row(r,'td') for r in b)+'</tbody></table></div>'
def box(head,desc):return '<aside><b>'+head+'</b><div>'+desc+'</div></aside>'
def equation(t):return '<div class="eq">'+t+'</div>'
prev=git+'research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/'
def fig(y,s,desc):
    return f'<figure><div class="fig"><svg role="img" aria-label="{desc}" viewBox="0 0 660 {y}" xmlns="http://www.w3.org/2000/svg" fill="#12384e" font-family="Liberation Sans,Arial,sans-serif" font-size="15"><rect width="660" height="{y}" fill="#f0f6f6" rx="9"/>{s}</svg></div><figcaption>{desc}</figcaption></figure>'
def bars():
    a=''
    for i,(key,p) in enumerate([('Referenzfall',[.992874,.127818,.224745,.957614,.674342]),('Engere Winkel',[.380405,.127818,.024815,.168731,.674342]),('Plus Phasenziel',[.380405,.127818,.024815,.168731,.25])]):
        y=45+46*i
        a+=f'<text x="14" y="{y+5}">{key}</text>'
        x=145
        for v,c in zip(p,['#124666','#178675','#90d1c6','#d2984c','#925c43']):
            a+=f'<rect x="{x:.3f}" y="{y-11}" width="{143*v:.3f}" height="22" fill="{c}"/>'
            x+=143*v
        label=("%.3f"%sum(p)).replace('.',',')
        a+=f'<text font-weight="bold" x="{x+9:.2f}" y="{y+5}">{label}</text>'
    return fig(170,a+'<path d="M288 26V161" stroke="#061d2e" stroke-dasharray="4 3" stroke-width="2"/><text x="288" y="18" text-anchor="middle" font-weight="bold">Ziel 1,000</text>','Obere Fehlergrenzen für die optische Teilstrecke in Prozentpunkten. Von links nach rechts stehen die Farben für den Plattenstapel, das Spektrum, die Gewichtung, die Analyse und die übrige Phase.')
page('Forschungsbericht 0.1','Was die Wegprobe zeigen kann','Zwei getrennte Lichtwege sollen am Ausgang wieder interferieren. Wie genau muss die Optik sein, und welche einfacheren Modelle könnte der Versuch ausschliessen?',
'''<nav><a href="#s2">Mechanik</a><a href="#s4">Spektrum</a><a href="#s6">Fehlerrechner</a><a href="#s8">Gegenprobe</a><a href="#s10">Verlustrechner</a><a href="#s11">Prüfplan</a></nav>
<p>Die bisherige Phasengrenze allein lässt die Genauigkeit des gesamten Aufbaus offen. Wir haben die Fehler der drei gemeinsamen Wellenplatten, der beiden Analyseplatten und des Spektrums getrennt berechnet und anschliessend zusammengeführt.</p>'''+
bars()+
box('Ergebnis für den Entwurf','Bei 0,05° Achsfehler, λ/300 Verzögerungsfehler, 0,01° zusätzlichem Stellfehler der Analyse und höchstens 5 mrad übriger Phase ergibt sich im gewählten Spektralmodell eine Grenze von 0,952 Prozentpunkten. Die Reserve für alle noch fehlenden Beiträge ist sehr klein.')+
'''<h2>Eine zweite Messung schützt vor einem Fehlschluss</h2><p>Eine offene Interferenzkurve lässt sich mit Polarisation in einem Strahl nachbilden. Wir kombinieren deshalb die offene Messung mit zwei Einzelwegmessungen. Die gemeinsame Statistik prüft eine inkohärente Summe und eine blosse Abschwächung. Ein polarisationsselektiver Eingriff bleibt ein Gegenbeispiel. Die Orte der Strahlen müssen separat belegt werden.</p>
<p>Im Verlustbeispiel reichen rechnerisch 2 808 000 geeignete Partnerereignisse für mindestens 95,67 % Teststärke. Die Schwellen hängen von der tatsächlichen Quelle, der Stabilität und dem Detektorverhalten ab.</p>
<p class="cap"><b>Interne Entwurfsprüfung · 23. Dezember 2026</b><br>Integration NOT_READY · Hardware und CHSH NOT_RUN · CST-DUST P3 HOLD<br>Die Rechnungen betreffen die photonische Referenz MTP-P0. Eine Abbildung der X6-Historien auf optische Zustände steht aus.</p>''')
page('Aufbau','Passt die Mechanik ins vorgesehene Feld?','Die Rechnung beginnt hinter FC_A+ im bestehenden 405/810-nm-Entwurf. Der Partner B− legt die zulässigen Ereignisse fest. B+ bleibt zur Kontrolle erhalten.',
'''<p>Nach der H-Auswahl präpariert Wprep bei +22,5° den Pluszweig. BD1 trennt H und V um nominell 4 mm. Zwischen BD1 und BD2 liegen die Wegblende und Q+, Wθ, Q−. BD2 verschiebt in derselben Richtung. Nur der mittlere Ausgang läuft über Wmix, Qa, Wa und den Polarisationswürfel zu O0 und O1.</p>'''+
fig(151,'''<rect x="87" y="28" width="250" height="90" fill="#d9eee7" stroke="#147567" stroke-width="2"/><rect x="96.5" y="53" width="306" height="40" fill="#1a536e" opacity=".86"/><path d="M212 17V130 M337 17V130" stroke="#1d394d" stroke-dasharray="4 3"/><path d="M337 42H402.5M402.5 38V48" stroke="#ac4f1d" stroke-width="2"/><text x="351" y="31" fill="#873f1a">13,1</text><text x="212" y="79" text-anchor="middle" fill="white">61,2 mm mit Hebel</text><text x="212" y="143" text-anchor="middle">50 mm reserviert</text><text x="435" y="50" font-weight="bold">Q+ · Q− · Wmix</text><text x="435" y="78">Achse bis Rand 25 mm</text><text x="435" y="103">Achse bis Spitze 38,1 mm</text>''','Querabmessungen in der gezeichneten Hebellage. Die vertikale Darstellung ist schematisch. Die genaue Überdeckung der Nachbarbauteile ist offen.')+
table('''Vergleich im Nennmass|Befund
Aufnahme|25,4 mm Aussendurchmesser der Zelle bei 15 mm Plattendurchmesser. Aufnahme nominell 25,4 mm.
Öffnung der Q-Strecke|Zwei Bündel benötigen bei drei Strahlradien 9,081 mm. Die Katalogannahme über 12,9 mm ergibt zentriert mehr als 1,909 mm radiale Reserve.
Axiale Tiefe|15,9 mm im 35-mm-Feld. Bei mittiger Lage verbleiben 9,55 mm je Seite.
Querbreite|Mit Hebel 11,2 mm breiter als das 50-mm-Feld. Am Hebelende stehen 13,1 mm über.''')+
'''<p>Der abnehmbare Hebel erlaubt eine andere Betriebsstellung. Vor einer Freigabe fehlen die tatsächliche Zeichnungsrevision, Halte- und Schwenkraum, Einspanntiefe, Bohrbild und die Prüfung bei 75 mm Strahlhöhe. Die Skalenauflösung 0,1° belegt weder Nullfehler noch Wiederholbarkeit. Der Vergleich gilt für feste Plätze, die vier verstellbaren Halter bleiben offen.</p>
<p class="cap">Herstellerangaben · <a href="https://www.newlightphotonics.com/v1/wp-a-zero.html">Zellen</a> · <a href="https://www.newport.com/p/9401-M">Halter 9401-M</a> · <a href="https://api.p1.mks.com/medias/sys_master/images/images/h06/h72/8933892259870/20029401.pdf">Zeichnung 20029401</a> · eigene Nachrechnung in <code>q03_halter</code>.</p>''')
page('Zwischen BD1 und BD2','Zwei Strahlorte auf derselben Platte','Die gemeinsame Fassung sichert keine identische optische Wirkung an beiden Strahlorten. Wir lassen sechs lokale Winkelabweichungen und sechs Verzögerungsfehler getrennt variieren.',
equation('Q(+45°) &nbsp; → &nbsp; W(45° + φ/4) &nbsp; → &nbsp; Q(−45°)')+
'''<p>In der Mitte bei 4 mm treffen die Amplituden c für den Tausch von H nach V und b für V nach H zusammen. Unvertauschte Komponenten erreichen 8 und 0 mm. L begrenzt den maximalen Seitenanteil. D begrenzt nach Auswahl der Mitte den Fehler jeder idealen Ausgangswahrscheinlichkeit.</p>'''+
equation('L = max(1 − |c|², 1 − |b|²) &nbsp; · &nbsp; D = |c − b e<sup>−iφ</sup>| / (|c| + |b|)')+
table('''Achse je Ort|Verzögerung|Seite L höchstens|D in Prozentpunkten
0,10°|λ/100|0,8910 %|0,9929
0,10°|λ/300|0,1006 %|0,7316
0,05°|λ/200|0,2226 %|0,4199
0,05°|λ/300|0,0992 %|0,3805''','nums')+
'''<p>Die rational nach oben abgeschätzten Grenzen gelten für alle Sollphasen, bei verschwindender zusätzlicher skalarer Phasendifferenz. Für die Beispielgrenzen L und D von je 0,005 bleibt im dritten Fall Platz für 1,614 mrad zusätzliche Phase. Die 131 072 Eckrechnungen dienen als eigene numerische Kontrolle.</p>'''+
box('Warum die Seitenmessung allein versagt','Ein ortsabhängiger gemeinsamer Phasenanteil der jeweiligen Jones-Matrix kann bei perfektem Tausch das Licht vollständig in der Mitte halten. Im Gegenbeispiel verschiebt sich p₀ bei der Y-Messung von 0,5000 auf 0,4373. Beide Quadraturen werden benötigt.')+
f'''<p class="cap">Die <a href="{lab}optics/rfq-bom-v0.1/BOM_und_RFQ_Daten.json">bestehenden Anforderungen der Analyse</a> nennen λ/100 und für die motorisierte Halbwellplatte 0,1° Wiederholbarkeit. Wir verwenden diese Grössen auch als Belastungsfall. λ/300 ist eine <a href="https://www.newlightphotonics.com/SPDC-Components/Air-Spaced-0th-Order-Waveplates-SPDC">Familienangabe</a>. Für beide Strahlorte über das gesamte Nutzband und alle Winkel fehlen Messdaten. Herleitung und Nullzweige in <code>q03_optik/Grenzen.md</code>.</p>''')
page('Spektrale Phase','Ein heller Kontrast kann täuschen','Bei 99,995 % Sichtbarkeit verschiebt sich die mittlere Phase im Gegenbeispiel um 3,407 mrad. Das verbraucht bereits mehr als die bisherigen 3 mrad für den gesamten Pilotübertrag.',
equation('Γ = ⟨exp i[2πfτ + β(2πf)²/2]⟩ &nbsp; · &nbsp; maximaler Fehler in p₀ = |1 − Γ|/2')+
'''<p>f ist die Abweichung vom 810-nm-Pilot in THz, τ die Laufzeitdifferenz in ps, β die Dispersion in ps². Wir mitteln über die ausgewählten Photonenpaare. Der Entwurf setzt 10 mm ppKTP, 0,1 nm Pumpbreite, zwei zentrierte 3-nm-Filter und gleiche spektrale Teilwegsamplituden voraus.</p>'''+
table('''τ in ps|β in ps²|Sichtbarkeit|Phase in mrad|Fehler in Prozentpunkten
0,050|0,005|99,9137 %|1,692|0,0949
0,090|0|99,7251 %|0|0,1374
0|0,008|99,9965 %|2,726|0,1363
0,090|0,008|99,7222 %|2,662|0,1923
0|0,010|99,9950 %|3,407|0,1704''','nums')+
'''<p>Das Beispielkriterium |1−Γ| ≤ sin(0,003) begrenzt den Fehler auf knapp 0,15 Prozentpunkte. Bei symmetrischem Spektrum genügt τ² + |β| ≤ 0,00880157 ps². Die zweite und dritte Zeile genügen einzeln dem komplexen Kriterium. Ihre Kombination in Zeile vier verletzt es.</p>
<h2>Welche Messung könnte die Grenze belegen?</h2><p>Bei β = 1/π ps² und τ = 0 sehen drei Proben bei −1, 0 und +1 THz die gleiche Phase. Dazwischen liegt die Gegenphase bei ±1/√2 THz. Im Modell sind bis zu 4,48 Prozentpunkte Fehler möglich.</p>'''+
box('17 oder 33 Frequenzen','Bei τ = 0,05 ps und β = 0,005 ps² sinkt die obere Schranke für |1−Γ| von 0,003524 auf 0,002829, wenn 33 statt 17 Stützstellen verwendet werden. Das gilt unter den im Anhang angesetzten Grenzen für Krümmung, Kalibrierung, Gewichtung und Spektrum ausserhalb des Messbands.')+
'''<p class="cap">Verschiebt sich allein Filter B um +1 nm, sinkt die einzeln berechnete Laufzeitgrenze von 94,04 auf 17,78 fs. Die gemeinsame Spektralverteilung ist daher vorab zu bestimmen. Numerische Gegenprüfung in zwei Dimensionen in <code>q03_spektrum</code>.</p>''')
page('Analyse','Acht Winkelpaare pro Messung','Die beiden letzten Analyseplatten lassen sich in äquivalenten Orientierungen verwenden. Eine gleich gewichtete Kombination unterdrückt systematische Fehler der Verzögerung.',
table('''Maske bei φ = 90°|Logische Achse|Qa Basis|Wa Basis|Vorzeichen w
O · beide offen|Y|−45°|0°|r s
H · nur H offen|X|−45°|−22,5°|s
V · nur V offen|X|−45°|−22,5°|s''')+
'''<p>Für r = +1 bleibt Qa in der Grundstellung, für r = −1 kommen 90° hinzu. Wa durchläuft zusätzlich 0°, 45°, 90° und 135°. Dabei wechselt s zwischen +1 und −1, beginnend bei +1. Jede der acht Kombinationen erhält dasselbe Gewicht. Die Mechanik muss die Stellungen reproduzierbar erreichen.</p>'''+
equation('D<sub>m</sub> = Mittel über acht Zellen von w · Mittel(I₀ − I₁) je Zelle')+
'''<p>Im Stokes-Raum hebt das erste Mittel über Wa konstante und sinusförmige Störterme auf. Das zweite Mittel über Qa trennt die XZ-Ebene von der Y-Achse. Die resultierenden Analysevektoren bleiben orthogonal, wenn die Plattenverzögerungen und Winkelnullpunkte während der Verstellung gleich bleiben. Die Länge darf schrumpfen.</p>'''+
table('''Retardanzfehler|Eine Stellung|Vier Stellungen|Acht Stellungen
λ/100|3,1411|3,1399|0,1479
λ/200|1,5707|1,5706|0,0370
λ/300|1,0472|1,0471|0,0164''','nums')+
'''<p class="cap">Maximaler absoluter Fehler in Prozentpunkten über X, Y und Z an den geprüften Verzögerungsecken, für ideale Achsen. Bei vier Stellungen bleibt Qa fest. Das Raster ist kein Nachweis eines globalen Optimums.</p>'''+
box('Folge für die Auswertung','Ein Doppelklick trägt in der Differenz null und in der Summe zwei bei. Leere Gelegenheiten bleiben im Nenner. Die 24 Diagnosezellen ergänzen die 15 bisherigen Haupteinstellungen. Für eine entsprechende Präzisionsmessung müssten auch deren Analysewinkel vervielfacht werden.')+
'''<p class="cap">1 536 Vergleiche der komplexen Jones-Rechnung mit der Vektorformel. Alle 255 nichtleeren Teilmengen pro Achse auf die festgelegten Ausgleichsbedingungen geprüft. Details in <code>Nachweis.md</code> und <code>Stellungen.csv</code>.</p>''')
page('Genauigkeit','Wie viel Spielraum bleibt für die Phase?','Ziel der Entwurfsrechnung ist höchstens ein Prozentpunkt absoluter Fehler nach Auswahl der Mitte. Die Verluste der Detektoren werden im Anschluss separat betrachtet.',
table('''Beitrag in Prozentpunkten|Referenzfall|Engere Winkel|Plus Phasenziel
Drei gemeinsame Platten|0,99287|0,38040|0,38040
Spektrale Obergrenze|0,12782|0,12782|0,12782
Änderung der spektralen Gewichte|0,22475|0,02481|0,02481
Analyse mit acht Stellungen|0,95761|0,16873|0,16873
Übrige Phase|0,67434|0,67434|0,25000
Summe vor Rundung der Beiträge|2,97739|1,37611|0,95177''','nums')+
'''<p>Im ersten Fall gelten λ/100, je 0,10° fester Achsfehler und zusätzlich 0,10° Stellfehler der Analyse. In den beiden rechten Spalten gelten λ/300, je 0,05° und zusätzlich 0,01°. Durchgehend sind τ = 0,05 ps und β = 0,005 ps² angesetzt. Die spektrale Umgewichtung ist durch L/[4(1−L)] begrenzt.</p>
<div class="live" id="opt"><b>Rechenbeispiel für die engeren Winkel</b><div class="controls"><label>Übrige Phase in mrad <output id="rr"></output><input id="phase" type="range" min="0" max="20" value="5" step=".1"></label><label>Zusätzlicher Stellfehler in Grad <output id="jj"></output><input id="stell" type="range" min="0" max=".1" value=".01" step=".001"></label></div><div class="readouts" aria-live="polite"><span>Grenze <b id="gesamt"></b></span><span>Reserve <b id="rest"></b></span></div><small>Alle anderen Annahmen der rechten Spalte bleiben fest. Eine negative Reserve bedeutet eine fehlende Garantie.</small></div>
<h2>Die bisherigen 3 mrad werden genau einmal ersetzt</h2><p>Im bisherigen Pilotmodell beträgt die gesamte Phasengrenze 16,487 mrad. Nach Abzug der 3 mrad für den separat betrachteten Übertrag verbleiben 13,487 mrad. Der enge Fall erlaubt rechnerisch nur noch 5,964 mrad. Das neue Rechenziel von 5 mrad müsste unabhängig belegt werden. Schon der bisherige Driftanteil allein beträgt 5,060 mrad.</p>'''+
equation('Phasenbeitrag in Prozentpunkten = 100 · sin(Restphase in rad / 2)')+
box('Die Reserve ist kleiner als 0,049 Prozentpunkte','Präparation, feste Mischplatte, Versetzer, räumliche Überlagerung und Polarisationswürfel sind hier idealisiert. Jede weitere Fehlerquelle beansprucht die Reserve. Eine enge Gesamtgarantie ist damit weiterhin offen.')+
'''<p class="cap">Die beiden letzten Spalten setzen die Achtfachanalyse voraus. Eine Pilotregelung, die Teile des Stapelfehlers bereits korrigiert, benötigt einen eigenen Nachweis der Differenz zwischen Pilot und Signal.</p>''')
page('Diagnose 1','Wechseln die beiden Ausgänge die Richtung?','Mit nur einem offenen Weg soll bei X90 jeweils ein anderer Ausgang bevorzugt sein. Die erste Probe vergleicht zwei gleich lange Zeitfenster je Paar.',
'''<p>Jedes Paar enthält H und V in unabhängig ausgeloster Reihenfolge. Nach dem Einschwingen beträgt die Signalzeit je Fenster 90 ms. Ein Gewinn an O0 bedeutet mehr Klicks bei H als bei V, an O1 mehr bei V als bei H. Doppelklicks zählen an beiden Ausgängen. Gleichstände bleiben im Protokoll und fallen nur aus dem jeweiligen Vorzeichentest.</p>'''+
equation('Beide Ports müssen für m Nichtgleichstände und w Gewinne bestehen.<br>2<sup>−m</sup> ∑<sub>k ≥ w−2</sub> binom(m,k) ≤ 0,002')+
'''<p>Die Null besagt, dass an mindestens einem Port der gerichtete Zuwachs in jedem möglichen Zeitfenster ausbleibt. Eine gemeinsame stochastische Ordnung der potenziellen Zählungen genügt. Ein Vergleich allein der Mittelwerte reicht dafür nicht aus. Ohne Nachwirkung und bei maskenunabhängigem Partnerpfad kontrolliert die zufällige Reihenfolge die Fehlerwahrscheinlichkeit.</p>'''+
table('''T₀ / T₁|Zeitfensterpaare|Nettozeit|Untergrenze der Teststärke
20 % / 10 %|100|18 s|27,35 %
20 % / 10 %|200|36 s|98,14 %
15 % / 7,5 %|200|36 s|80,73 %
10 % / 5 %|200|36 s|26,93 %''','nums')+
'''<p>Die Werte sind abgerundete Modellgrenzen mit bis zu zwei beliebig veränderten Paarergebnissen je Port. Für 200 Paare ohne Gleichstand sind mindestens 123 Gewinne je Port erforderlich. Es gibt keine Zwischenentscheidung nach 100 Paaren.</p>'''+
box('Planung unter Verlusten','Angenommen sind im Mittel 900 geeignete B− je Fenster, unabhängige Poisson-Zahlen, 1 % Restdurchlass, 3 % Fehlleitung und unterschiedliche Hintergrundraten. T₀ und T₁ sind zusätzliche Durchlässe relativ zum QGC-02-Szenario. Das Umschalten, die Piloten und Kontrollläufe kommen zeitlich hinzu.')+
'''<p class="cap">Die Sensitivitätsreserve betrifft einzelne Paare. Systematische Änderungen durch die Blende erfordern eigene Gegenproben. Exakte Binomialschwellen und Planung in <code>q03_test</code>.</p>''')
def witness():
    import math
    s='<path d="M61 18V181H276" fill="none" stroke="#0e344d" stroke-width="1.6"/>'
    for u in (0,.5,1):
        x=61+u*156
        y=181-u*156
        label=str(u).replace('.',',')
        s+=f'<path d="M61 {y}H249M{x} 181V20" stroke="#bbd0d2" stroke-dasharray="3 3"/><text text-anchor="middle" x="{x}" y="201">{label}</text><text x="48" y="{y+5}" text-anchor="end">{label}</text>'
    s+='<path d="M61 25A156 156 0 0 1 217 181H61Z" fill="#9cd8c7" fill-opacity=".68" stroke="#10786b" stroke-width="2"/><path d="M104.617 4L238 137.383" stroke="#925c43" stroke-width="2" stroke-dasharray="5 4"/><circle cx="217" cy="25" r="6" fill="#133047"/><text x="72" y="19">K / T</text><text x="258" y="200">C / T</text>'
    return fig(214,s+'''<g transform="translate(320,40)"><text font-weight="bold">Ideale Geometrie · erster Quadrant</text><circle cx="5" cy="32" r="5" fill="#133047"/><text x="20" y="37">Ziel (1, 1)</text><path d="M0 65H25" stroke="#925c43" stroke-width="2" stroke-dasharray="5 4"/><text x="34" y="70">C + K = √2 T</text><rect y="92" width="15" height="15" fill="#9cd8c7"/><text x="24" y="105">Obergrenze der Nullmodelle</text><text y="140">T ist die gewichtete Signalmasse.</text></g>''','Idealgrenze ohne Hintergrund und Stellfehler, T positiv. Die Messentscheidung verwendet die beobachtbare Klicksumme N und eine grössere Sicherheitsmarge.')
page('Diagnose 2','Was wäre mit beiden Messungen vereinbar?','Die offene Y-Messung prüft die Phasenbeziehung. Die beiden X-Messungen prüfen, wie sich der Unterschied der Wege in den Ausgangsporten zeigt.',
witness()+
'''<p><b>Klasse A</b> addiert zwei inkohärente Beiträge, die durch Öffnen des jeweils anderen Wegs unverändert bleiben. <b>Klasse B</b> lässt die Blende denselben Zustand je nach Stellung nur abschwächen. Auch Mischungen dieser Klassen werden erfasst.</p>
<p>Mit C = −D<sub>O</sub> und K = D<sub>H</sub> − D<sub>V</sub> ist der Beitrag jeder Komponente eine Projektion auf −y + u x mit |u| ≤ 1. Die beiden Analysevektoren sind orthogonal und höchstens eins lang. Daher gilt C + K ≤ √2 T. Der ideale Versuch erreicht 2 T.</p>'''+
equation('Robuste Nullgrenze für die Erwartungswerte<br>C + K ≤ 1,50 N + 0,000006')+
'''<p>N ist die mittlere Summe beider Klickindikatoren bei offenen Wegen. Voraussetzung sind vergleichbare Eingangsensembles je Maske über alle acht Stellungen sowie eine gemeinsame X-Analyse bei H und V. Die Fehlergrenzen stehen auf Seite 9.</p>'''+
box('Zwei Gegenbeispiele bleiben bestehen','Eine polarisationsselektive Blende kann die drei Sollzustände in einem einzigen Strahl erzeugen. Auch eine einstellungsabhängige Quelle kann 2 T vortäuschen. Ein positives Ergebnis allein belegt weder räumliche Trennung noch nichtklassisches Licht.'))
page('Fehlerrisiko','Wann darf die Gegenprobe entscheiden?','Eine statistische Schwelle ist nur dann aussagekräftig, wenn die optischen und elektronischen Voraussetzungen unabhängig geprüft wurden.',
table('''Begrenzte Grösse|Szenario für die gemeinsame Gegenprobe
Analyseplatten|Zusätzlicher Stellfehler j ≤ 0,05° je Platte. Verzögerungsfehler von Wa im gesamten Nutzband höchstens λ/300.
Portverstärkung|Jeweils höchstens δ = 0,5 % relative Abweichung von der gemeinsamen Referenz.
Eingangszustand|Je Zelle höchstens η = 0,001 der offenen Signalmasse in gewichteter voller Spurnorm.
Hintergrund|Abweichung der Differenz beider Klickwahrscheinlichkeiten je Maske von einer Konstanten höchstens d = 0,000002.''')+
'''<p>Für diese Diagnose genügt die Orthogonalität der Analyseachsen. Die Präzisionsrechnung auf Seite 6 verlangt zusätzlich enge Grenzen für die Sollrichtung. Mit j im Bogenmass gilt e = 8j + 2δ + 2(1+δ)η. Der nötige Faktor vor N ist höchstens</p>'''+
equation('(√2 + 3e) / [1 − sin²(π/300) − e] ≈ 1,499836 &lt; 1,50')+
'''<p>Bei η über rund 0,001018 reicht diese Herleitung für den Faktor 1,50 nicht mehr. Für Totzeit, Mehrpaare, Zuordnungsfehler, Übersprechen und driftende Plattenverzögerungen sind zusätzliche Kontrollen nötig.</p>
<h2>Entscheid nur einmal am vorab festgelegten Ende</h2>
<p>Setze Δ = I₀−I₁ und S = I₀+I₁. Pro Gelegenheit gilt u<sub>O</sub> = −wΔ−1,5S, u<sub>H</sub> = wΔ, u<sub>V</sub> = −wΔ. Jede Zelle erhält n l<sub>m</sub> geeignete B−. Mit λ = 0,4 und l = (5,4,4) sind alle folgenden Faktoren positiv.</p>'''+
equation('log E = ∑ log(1 + λ u<sub>m</sub>/l<sub>m</sub>) − 8nλ · 3d &nbsp; ≥ &nbsp; log 500')+
'''<p>Bei unabhängigen Gelegenheiten gilt unter der Null E[E] ≤ 1, da 1+x ≤ exp(x). Damit ist die Überschreitungswahrscheinlichkeit höchstens 0,002. Diese Zahl gilt für den einzelnen Test bei gültigen Voraussetzungen. Unsichere Kalibriergrenzen und weitere Entscheidungen benötigen eigene Fehleranteile.</p>
<p class="cap">Die 24 Zellen werden in vorab gemischten Teilblöcken erhoben. Ausfälle, fehlende Nenner oder unzulässige Drift sperren eine positive Entscheidung. Keine nachträgliche Wahl von λ, Masken, Laufzeit oder Auswahlregeln.</p>''')
page('Messaufwand','Wie viele Partnerereignisse braucht es?','Bei 20 % und 10 % zusätzlichem Durchlass liegt die berechnete Obergrenze für das Verfehlen des Modellziels bei 4,328 %. Eine zweite Rechnung mit 70 Dezimalstellen bestätigt den Wert.',
'''<p>Im Szenario gilt q = 121,119825/(2 · 10 000) vor den zusätzlichen Durchlässen. Für die beiden Hintergründe setzen wir bᵢ = 1−exp(−μᵢ) mit μ₀ = 0,00002 und μ₁ = 0,00004 an. Die offene Y-Komponente ist −0,95. Bei jeder Einzelmaske verbleibt 1 % im gesperrten Weg, die Fehlleitung beträgt 3 %.</p>'''+
table('''Fester Plan|Zellen|B− je Zelle|Summe B−
O · offen|8|135 000|1 080 000
H · nur H|8|108 000|864 000
V · nur V|8|108 000|864 000
Gesamt|24| |2 808 000''','nums')+
'''<p>Bei 10 000 geeigneten Partnern pro Sekunde entspricht das im Mittel 280,8 s reiner Signalzeit. Hier gelten feste Ereigniszahlen. Die 200 Zeitfensterpaare auf Seite 7 sind ein anderer Versuch. Beide haben eigene Abbruchregeln und erfordern neue Pilotbudgets.</p>
<div id="loss" class="live"><b>Wie verändert sich der feste Testplan?</b><div class="controls"><label>T₀ <output id="tt"></output><input type="range" id="t0" min=".01" max=".50" step=".001" value=".2"></label><label>T₁ / T₀ <output id="rt"></output><input type="range" id="ratio" min=".1" max="1" step=".01" value=".5"></label><label>Offener Kontrast <output id="cc"></output><input type="range" id="coh" min=".5" max="1" step=".01" value=".95"></label></div><div class="readouts" aria-live="polite"><span>W je Million <b id="wout"></b></span><span>Teststärke mindestens <b id="power"></b></span></div><small id="note"></small><button id="reset" type="button">Ausgangswerte wiederherstellen</button></div>
<h2>Drei Grenzen für denselben Plan</h2>'''+
table('''T₀ bei T₁ = T₀/2|Bedeutung beim Überschreiten
5,5534 %|Der erwartete lineare Überschuss W wird positiv.
7,7420 %|Der Erwartungswert von log E wird positiv.
19,8062 %|Die verwendete Verfehlungsschranke liegt unter 5 %.''')+
'''<p>Für die Leistungsrechnung verwenden wir die vier gemeinsamen Klickmuster und eine exponentielle Schranke mit Exponent 0,70. Für n = 26 479 liegt die Schranke bei 5,00085 %, für n = 26 480 bei 4,99946 %. Wir runden auf 27 000 auf. Gleiche Zellenzahlen von je 117 000 ergeben bei gleichem Gesamtumfang und λ = 0,09 eine schwächere Schranke von 4,816 %.</p>'''+
box('Der Verlust kann die Messzeit dominieren','Bei Durchlässen von 10 % und 5 % findet das Planungsraster mit neu festgelegtem λ = 0,20 einen Bedarf von 17 368 000 geeigneten B−. Das wäre ein neuer, vorher zu registrierender Versuch.'))
page('Entscheid','Was vor dem ersten Lauf fehlt','Den 3-nm-Entwurf als Ausgangspunkt beibehalten und zuerst den tatsächlichen Übertrag messen. Schmalere Filter können die Dispersion reduzieren und zugleich die Statistik verschlechtern.',
table('''Filter je Arm|Relative Paarmasse|B− im neu gerechneten Plan|Netto bei 10 000/s
3 nm|100,00 %|2 808 000|280,8 s
2 nm|93,25 %|3 224 000|322,4 s
1 nm|73,09 %|5 512 000|551,2 s
0,5 nm|44,11 %|29 640 000|2 964,0 s''','nums')+
'''<p class="cap">Sensitivitätsbeispiel bei τ = 0,05 ps und β = 0,005 ps². Wir skalieren T₀ und T₁ mit der relativen Paarmasse und den offenen Kontrast mit Re Γ. Partnerstrom und Hintergründe bleiben fest. Reale Filter ändern möglicherweise alle drei Grössen. Die Tabelle ist keine Prognose der Laborlaufzeit.</p>'''+
table('''Reihenfolge|Vor der nächsten Entscheidung
1 · Mechanik|Zeichnungsrevision und Hebelstellung prüfen. BD2 benötigt bei y = 4 mm für alle drei Orte rund 13,081 mm freie Breite. 10 mm reichen im 3w-Modell nicht.
2 · Ortsprobe|Bei unabhängiger Freigabe beide Zentren, die drei Austrittsorte, Polarisation und Leistung je Maske erfassen. Polarisationsselektive Blende ausschliessen.
3 · Übertrag|Beide Quadraturen, Wiederholbarkeit, Verzögerung über das Spektrum und den Pilotversatz bei Umschaltung messen.
4 · Erfassung|Partnerauswahl, Totzeit, Mehrpaare, Rohzeitmarken, Hintergrund, Kennlinien und Replay prüfen. CHSH bleibt eigenständig.
5 · Bestätigung|Versuchsplan, Kalibriergrenzen, Zufallsfolge, Statistik und Abbruchbedingungen vorab binden. Bis dahin NOT_READY.''')+
box('Reproduktion ohne Netz und Geräte','Im entpackten Ordner mit Python 3.12 den Befehl <code>python3 -IBS verify.py</code> ausführen. Der Prüfer vergleicht SHA-256, wiederholt die Rechenläufe und erzeugt die HTML-Fassung im Speicher erneut. Die PDF-Datei ist über ihre Prüfsumme eingebunden.')+
f'''<p class="cap"><a href="{prev}">X6-QGC-02 · Stand 343258d</a> · <a href="https://arxiv.org/abs/1503.00263">Fehlerkompensation in der Polarisationsanalyse</a> · <a href="https://arxiv.org/abs/2001.07255">Spektrale Einflüsse</a>. Eigene Herleitungen in <code>Nachweis.md</code>. Alle Gegenrechnungen sind projektintern. Eine externe Replikation und die Hardwarequalifikation stehen aus.</p>''')
def document():
    css=(root/'quelle/layout.css').read_text()+'output{color:#09665f;font-weight:700}.live input{min-width:0} .controls label{min-width:0} .live .readouts span{white-space:normal} @media print{section{padding-top:12mm}.eq{margin:11px 0}}'
    return f"""<!doctype html><html lang="de-CH"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>X6-QGC-03 · Was die Wegprobe zeigen kann</title><style>{css}</style></head><body><main>{''.join(pages)}</main><script>{(root/'rechner.js').read_text()}</script></body></html>\n"""
if __name__=='__main__':sys.stdout.write(document())
